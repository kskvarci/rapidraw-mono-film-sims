#!/usr/bin/env python3
"""
Physical B&W film + silver-gelatin darkroom paper Jones-diagram sensitometry
and exact RapidRAW v1.7.0 AgX inverse curve solver.

All film and paper curves are vector-digitized directly from primary
manufacturer technical datasheets.
"""

import numpy as np
from scipy.interpolate import PchipInterpolator

# ---------------------------------------------------------------------------
# 1. Exact RapidRAW v1.7.0 AgX tone mapper (from src-tauri/src/shaders/shader.wgsl)
# ---------------------------------------------------------------------------
AGX_EPSILON = 1.0e-6
AGX_MIN_EV = -15.2
AGX_MAX_EV = 5.0
AGX_RANGE_EV = AGX_MAX_EV - AGX_MIN_EV
AGX_GAMMA = 2.4
AGX_SLOPE = 2.3843
AGX_TOE_POWER = 1.5
AGX_SHOULDER_POWER = 1.5
AGX_TOE_TRANSITION_X = 0.6060606
AGX_TOE_TRANSITION_Y = 0.43446
AGX_SHOULDER_TRANSITION_X = 0.6060606
AGX_SHOULDER_TRANSITION_Y = 0.43446
AGX_INTERCEPT = -1.0112
AGX_TOE_SCALE = -1.0359
AGX_SHOULDER_SCALE = 1.3475


def agx_sigmoid(x, power):
    return x / np.power(1.0 + np.power(np.maximum(x, 0.0), power), 1.0 / power)


def agx_scaled_sigmoid(x, scale, slope, power, tx, ty):
    # Note: in WGSL, pow(negative, 1.5) is NaN unless arg >= 0; for toe x < tx and scale < 0,
    # slope * (x - tx) / scale > 0! For shoulder x > tx and scale > 0, arg > 0!
    arg = np.maximum(slope * (x - tx) / scale, 0.0)
    return scale * agx_sigmoid(arg, power) + ty


def agx_curve_channel(x):
    x = np.asarray(x, dtype=np.float64)
    out = np.where(
        x < AGX_TOE_TRANSITION_X,
        agx_scaled_sigmoid(
            x, AGX_TOE_SCALE, AGX_SLOPE, AGX_TOE_POWER,
            AGX_TOE_TRANSITION_X, AGX_TOE_TRANSITION_Y
        ),
        agx_scaled_sigmoid(
            x, AGX_SHOULDER_SCALE, AGX_SLOPE, AGX_SHOULDER_POWER,
            AGX_SHOULDER_TRANSITION_X, AGX_SHOULDER_TRANSITION_Y
        ),
    )
    return np.clip(out, 0.0, 1.0)


def agx_tonemap_linear(L):
    """Map linear scene luminance L (0.18 = middle gray, EV 0) -> AgX display sRGB [0, 1]."""
    L = np.asarray(L, dtype=np.float64)
    x_rel = np.maximum(L / 0.18, AGX_EPSILON)
    log_enc = (np.log2(x_rel) - AGX_MIN_EV) / AGX_RANGE_EV
    mapped = np.clip(log_enc, 0.0, 1.0)
    curved = agx_curve_channel(mapped)
    return np.power(np.maximum(curved, 0.0), AGX_GAMMA)


def agx_tonemap_ev(ev):
    """Map scene stops relative to 18% middle gray (EV = log2(L / 0.18)) -> AgX sRGB [0, 1]."""
    return agx_tonemap_linear(0.18 * np.power(2.0, ev))


def linear_to_srgb(c):
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * np.power(c, 1.0 / 2.4) - 0.055)


# ---------------------------------------------------------------------------
# 2. Primary Manufacturer Datasheet Curves
# ---------------------------------------------------------------------------

# Kodak F-4017 (rev 2-16 / 2021), Kodak Professional Tri-X 400 (400TX), 35mm,
# D-76 developer (20 C, ~8 min, diffuse visual density).
# Verified identical across PyMuPDF vector digitisation (guillermo-rebolledo/dye)
# and PoLUT (TomPoczos/PoLUT).
TRIX_400_LOG_E = np.array([
    -3.4498, -3.2627, -3.0646, -2.8888, -2.7239, -2.5423,
    -2.3673, -2.2339, -2.0621, -1.8993, -1.6995, -1.5253,
    -1.3717, -1.2016, -1.0145, -0.8439, -0.6896, -0.4994,
    -0.2716, -0.0215,  0.1795,  0.3489,
])
TRIX_400_DENSITY = np.array([
     0.3141,  0.3248,  0.3413,  0.3689,  0.4113,  0.4796,
     0.5633,  0.6329,  0.7245,  0.8136,  0.9255,  1.0260,
     1.1209,  1.2268,  1.3433,  1.4487,  1.5426,  1.6557,
     1.7859,  1.9207,  2.0219,  2.1023,
])
# Kodak F-4017 base+fog ~ 0.297; continue smooth shoulder gently past +0.35 logE
# (Tri-X 400 saturates near D_max ~ 2.35–2.45 in D-76).
TRIX_400_EXT_LOG_E = np.concatenate([[-4.5, -3.9], TRIX_400_LOG_E, [0.65, 1.00, 1.40, 1.90]])
TRIX_400_EXT_D = np.concatenate([[0.297, 0.302], TRIX_400_DENSITY, [2.215, 2.310, 2.380, 2.420]])

# Kodak Polymax Fine Art Fiber-Base Silver Gelatin Paper (1998 Kodak datasheet)
POLYMAX_G2_LOG_H = np.array([
    0.3074, 0.4312, 0.5849, 0.7001, 0.7844, 0.8399, 0.9242, 1.0310,
    1.1291, 1.2722, 1.3789, 1.4888, 1.6094, 1.7215, 1.7951, 1.8677,
    1.9242, 1.9851, 2.0416, 2.1270, 2.2124, 2.3116, 2.4226, 2.5944,
])
POLYMAX_G2_D = np.array([
    0.0352, 0.0363, 0.0405, 0.0480, 0.0640, 0.0907, 0.1579, 0.2742,
    0.4203, 0.6656, 0.8555, 1.0646, 1.2833, 1.5628, 1.7580, 1.9415,
    2.0705, 2.1697, 2.2241, 2.2711, 2.2935, 2.3009, 2.3020, 2.3052,
])

POLYMAX_G3_LOG_H = np.array([
    0.4079, 0.5741, 0.7100, 0.7725, 0.8286, 0.8675, 0.9009, 0.9505,
    1.0098, 1.0659, 1.1587, 1.2978, 1.4359, 1.5330, 1.6279, 1.7164,
    1.8156, 1.8706, 1.9094, 1.9429, 2.0033, 2.0993, 2.2018, 2.3560, 2.6926,
])
POLYMAX_G3_D = np.array([
    0.0371, 0.0382, 0.0414, 0.0479, 0.0543, 0.0651, 0.0792, 0.1094,
    0.1644, 0.2335, 0.3716, 0.6123, 0.8831, 1.1238, 1.4065, 1.6914,
    1.9763, 2.0983, 2.1598, 2.1986, 2.2483, 2.2968, 2.3152, 2.3163, 2.3184,
])

# ---------------------------------------------------------------------------
# Ilford HP5 Plus 400 (Official HARMAN/Ilford Nov 2018 Technical Data Sheet, p.5)
# Developed in ILFORD ILFOTEC HC (1+31), 6.5 min, 20C, intermittent agitation.
# Directly sub-pixel digitized from the embedded datasheet plot (0.5 grid).
# Base + fog = 0.176; H_m (D_min + 0.10 = 0.276) at logE = 1.073.
# Re-anchored to Kodak-style absolute logE where H_m = -2.773 so film speeds align.
# ---------------------------------------------------------------------------
_HP5_RAW_LOG_E = np.array([
    0.0443, 0.1560, 0.2677, 0.3794, 0.5469, 0.6586, 0.7703, 0.8819,
    0.9378, 1.0494, 1.1611, 1.2728, 1.3845, 1.5520, 1.6637, 1.7754,
    1.8870, 2.0546, 2.1662, 2.2779, 2.3896, 2.5571, 2.6688, 2.7805,
    2.8922, 3.0597, 3.1714, 3.2830, 3.3947, 3.5622, 3.6739, 3.7856,
    3.8973, 4.0648, 4.1206,
])
HP5_400_D = np.array([
    0.1771, 0.1772, 0.1761, 0.1770, 0.1810, 0.1901, 0.2040, 0.2260,
    0.2394, 0.2682, 0.3049, 0.3485, 0.4002, 0.4905, 0.5588, 0.6319,
    0.7096, 0.8209, 0.8933, 0.9777, 1.0428, 1.1488, 1.2213, 1.2912,
    1.3614, 1.4722, 1.5375, 1.6070, 1.6769, 1.7814, 1.8514, 1.9281,
    1.9980, 2.1037, 2.1280,
])
HP5_400_LOG_E = _HP5_RAW_LOG_E - 1.073 - 2.773
HP5_400_EXT_LOG_E = np.concatenate([[-4.50, -4.00], HP5_400_LOG_E, [0.55, 0.95]])
HP5_400_EXT_D = np.concatenate([[0.176, 0.176], HP5_400_D, [2.25, 2.40]])

# ---------------------------------------------------------------------------
# Ilford XP2 Super 400 (Official HARMAN/Ilford Nov 2018 Technical Data Sheet, p.3)
# Standard C-41 chromogenic dye-cloud process.
# Directly sub-pixel digitized from the embedded lossless datasheet plot.
# Base + fog = 0.267; H_m (D_min + 0.10 = 0.367) at logE = 1.222.
# Signature steep lower-mid slope + huge smooth chromogenic highlight shoulder!
# ---------------------------------------------------------------------------
_XP2_RAW_LOG_E = np.array([
    0.1837, 0.3490, 0.5694, 0.6796, 0.7898, 0.9000, 0.9551, 1.0653,
    1.1755, 1.2306, 1.3408, 1.4510, 1.5612, 1.6714, 1.7816, 1.8918,
    2.0571, 2.1673, 2.2776, 2.3878, 2.6082, 2.7184, 2.8286, 2.9388,
    3.1041, 3.2143, 3.3245, 3.4347, 3.6000, 3.7102, 3.8204, 3.9306,
    4.0959, 4.2061, 4.3163, 4.4265,
])
XP2_400_D = np.array([
    0.2669, 0.2669, 0.2668, 0.2719, 0.2761, 0.2880, 0.2949, 0.3163,
    0.3495, 0.3689, 0.4147, 0.4789, 0.5328, 0.6288, 0.7143, 0.7997,
    0.9227, 1.0024, 1.0799, 1.1545, 1.2928, 1.3587, 1.4175, 1.4743,
    1.5256, 1.5846, 1.6251, 1.6655, 1.7216, 1.7546, 1.7859, 1.8128,
    1.8470, 1.8643, 1.8774, 1.8866,
])
XP2_400_LOG_E = _XP2_RAW_LOG_E - 1.222 - 2.773
XP2_400_EXT_LOG_E = np.concatenate([[-4.50, -4.00], XP2_400_LOG_E, [0.75, 1.15]])
XP2_400_EXT_D = np.concatenate([[0.267, 0.267], XP2_400_D, [1.915, 1.945]])


def jones_cascade(
    ev_grid,
    film_log_e,
    film_d,
    paper_log_h,
    paper_d,
    iso_mid_offset_decades=1.007,
    callier_gamma=1.08,
    enlarger_flare=0.008,
    camera_flare=0.003,
    target_mid_srgb=0.455,
    print_viewing_flare=0.003,
):
    """
    Simulate the physical Jones-diagram cascade:
      Scene EV -> Camera Lens Flare -> Film Negative Density (with Callier specular factor)
      -> Enlarger Lens Flare -> Silver-Gelatin Print Paper Density -> Viewing Reflectance -> sRGB.

    Parameters:
      iso_mid_offset_decades: ISO 6:1993 puts 18% middle gray ~1.007 log10 units
                              (+3.345 stops) above the H_m speed point (D_min + 0.10).
      callier_gamma: Effective printing density multiplier on net metallic silver
                     (1.00 = diffusion/chromogenic, ~1.08–1.18 = semi-condenser/condenser on Tri-X).
      enlarger_flare: Optical flare in the enlarger lens (softens deep print shadows slightly).
      camera_flare: Typical 28mm multi-coated lens veiling glare (~0.3%, ~1/300).
      target_mid_srgb: Desired print midtone (Zone V) sRGB value (0.455 ~ 18% reflectance).
      print_viewing_flare: Surface specular reflection on fiber glossy print (~0.3%).
    """
    f_film = PchipInterpolator(film_log_e, film_d, extrapolate=True)
    f_paper = PchipInterpolator(paper_log_h, paper_d, extrapolate=True)

    d_min_film = float(film_d[0])
    # Find exact ISO speed point H_m where D = D_min + 0.10
    probe_e = np.linspace(film_log_e[0], film_log_e[-1], 4000)
    probe_d = f_film(probe_e)
    idx_hm = np.argmin(np.abs(probe_d - (d_min_film + 0.10)))
    log_e_hm = float(probe_e[idx_hm])
    log_e_mid = log_e_hm + iso_mid_offset_decades

    # Scene exposure in linear light with small camera veiling glare
    scene_rel = np.power(2.0, ev_grid)  # 1.0 at EV 0 (18% gray)
    cam_exp = scene_rel + camera_flare
    log_e = log_e_mid + np.log10(cam_exp)

    # Negative diffuse density + Callier specular scattering on net metallic silver
    d_neg_diff = np.clip(f_film(log_e), d_min_film, float(film_d[-1]))
    d_neg_eff = d_min_film + (d_neg_diff - d_min_film) * callier_gamma

    # Negative transmittance + enlarger optical flare
    t_neg = np.power(10.0, -d_neg_eff) + enlarger_flare

    # Calibrate enlarger exposure time so EV 0 prints to target_mid_srgb
    d_paper_min = float(paper_d[0])
    d_paper_max = float(paper_d[-1])

    def eval_print_srgb(log_h_enlarger):
        log_h_paper = log_h_enlarger + np.log10(t_neg)
        d_print = np.clip(f_paper(log_h_paper), d_paper_min, d_paper_max)
        # Normalize reflectance to paper white (D_min) + subtle viewing glare
        r_raw = np.power(10.0, -(d_print - d_paper_min))
        r_view = (r_raw + print_viewing_flare) / (1.0 + print_viewing_flare)
        return linear_to_srgb(r_view), d_print

    # Binary search enlarger exposure for exact mid-gray match at EV = 0
    lo, hi = 1.0, 4.0
    ev0_idx = int(np.argmin(np.abs(ev_grid)))
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        srgb_try, _ = eval_print_srgb(mid)
        # Higher enlarger exposure -> darker print
        if srgb_try[ev0_idx] > target_mid_srgb:
            lo = mid
        else:
            hi = mid
    srgb_out, d_print_out = eval_print_srgb(0.5 * (lo + hi))
    return srgb_out, d_neg_diff, d_print_out, log_e_hm, log_e_mid


if __name__ == "__main__":
    evs = np.linspace(-8.0, 4.5, 501)
    agx_srgb = agx_tonemap_ev(evs)

    # 1) Tri-X 400 on Polymax Grade 2 (diffusion enlarger, Callier=1.00)
    trix_g2_diff, d_neg, _, log_hm, log_mid = jones_cascade(
        evs, TRIX_400_EXT_LOG_E, TRIX_400_EXT_D,
        POLYMAX_G2_LOG_H, POLYMAX_G2_D,
        callier_gamma=1.00, enlarger_flare=0.008, target_mid_srgb=0.455,
    )
    # 2) Tri-X 400 on Polymax Grade 2 (classic 35mm condenser enlarger, Callier=1.12)
    trix_g2_cond, _, _, _, _ = jones_cascade(
        evs, TRIX_400_EXT_LOG_E, TRIX_400_EXT_D,
        POLYMAX_G2_LOG_H, POLYMAX_G2_D,
        callier_gamma=1.12, enlarger_flare=0.006, target_mid_srgb=0.455,
    )
    # 3) Tri-X 400 on Polymax Grade 3 (diffusion/editorial print, Callier=1.05)
    trix_g3, _, _, _, _ = jones_cascade(
        evs, TRIX_400_EXT_LOG_E, TRIX_400_EXT_D,
        POLYMAX_G3_LOG_H, POLYMAX_G3_D,
        callier_gamma=1.05, enlarger_flare=0.006, target_mid_srgb=0.455,
    )

    print(f"Tri-X 400 ISO speed point H_m = {log_hm:.3f} logE (D = {0.297+0.10:.3f})")
    print(f"Tri-X 400 Zone V middle gray  = {log_mid:.3f} logE")
    print()
    print(f"{'EV':>6} {'Zone':>5} | {'D_neg':>6} | {'AgX':>6} | {'TriX G2d':>8} {'TriX G2c':>8} {'TriX G3':>8} | {'d(G2c-AgX)':>10}")
    print("-" * 74)
    sample_evs = [-6.0, -5.0, -4.0, -3.5, -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]
    for e in sample_evs:
        i = int(np.argmin(np.abs(evs - e)))
        zone = f"Z{int(round(5 + e))}" if -5 <= e <= 5 and abs(e - round(e)) < 0.01 else ""
        a = agx_srgb[i] * 255
        g2d = trix_g2_diff[i] * 255
        g2c = trix_g2_cond[i] * 255
        g3 = trix_g3[i] * 255
        print(f"{e:6.1f} {zone:>5} | {d_neg[i]:6.3f} | {a:6.1f} | {g2d:8.1f} {g2c:8.1f} {g3:8.1f} | {g2c - a:+10.1f}")
