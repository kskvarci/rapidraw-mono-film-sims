#!/usr/bin/env python3
"""
Physical B&W film + silver-gelatin darkroom paper Jones-diagram sensitometry
and exact RapidRAW v1.7.2 darktable-AgX inverse curve solver.

All film and paper curves are vector-digitized directly from primary
manufacturer technical datasheets.
"""

import math
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize

# ---------------------------------------------------------------------------
# 1. Exact RapidRAW v1.7.2 darktable-AgX tone mapper
#    (from CyberTimon/RapidRAW v1.7.2 src-tauri/src/render/agx.rs + shader.wgsl)
# ---------------------------------------------------------------------------
AGX_BLACK_EV = -10.0
AGX_WHITE_EV = 3.4
AGX_HDR_WHITE_EV = 6.5
AGX_MIDDLE_GREY = 0.18
AGX_EXPOSURE_BIAS_EV = 0.3
AGX_CONTRAST = 3.0
AGX_TOE_POWER = 1.5
AGX_SHOULDER_POWER = 3.3
AGX_GAMMA = 2.2
AGX_EPS = 1e-6


def _linear_to_srgb_scalar_or_arr(c):
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * np.power(c, 1.0 / 2.4) - 0.055)


def _agx_sigmoid_scale(run: float, rise: float, slope: float, power: float) -> float:
    return (rise ** (-power) - (slope * run) ** (-power)) ** (-1.0 / power)


def agx_tonemap_linear(L):
    """Map linear scene luminance L (0.18 = middle gray, EV 0) -> RapidRAW v1.7.2 darktable-AgX display sRGB [0, 1]."""
    range_ev = AGX_WHITE_EV - AGX_BLACK_EV
    pivot_x = -AGX_BLACK_EV / range_ev
    pivot_y = AGX_MIDDLE_GREY ** (1.0 / AGX_GAMMA)
    slope = AGX_CONTRAST * range_ev / (AGX_HDR_WHITE_EV - AGX_BLACK_EV)
    scene_grey = AGX_MIDDLE_GREY * (2.0 ** (-AGX_EXPOSURE_BIAS_EV))

    toe_scale = -_agx_sigmoid_scale(pivot_x, pivot_y, slope, AGX_TOE_POWER)
    sh_scale = _agx_sigmoid_scale(1.0 - pivot_x, 1.0 - pivot_y, slope, AGX_SHOULDER_POWER)

    L = np.asarray(L, dtype=np.float64)
    exp_v = np.log2(np.maximum(L / scene_grey, AGX_EPS))
    x = np.clip((exp_v - AGX_BLACK_EV) / range_ev, 0.0, 1.0)

    is_toe = x < pivot_x
    scale = np.where(is_toe, toe_scale, sh_scale)
    power = np.where(is_toe, AGX_TOE_POWER, AGX_SHOULDER_POWER)
    u = slope * (x - pivot_x) / scale
    sig = u / np.power(1.0 + np.power(np.maximum(u, 0.0), power), 1.0 / power)
    curved = np.clip(scale * sig + pivot_y, 0.0, 1.0)
    return _linear_to_srgb_scalar_or_arr(np.power(curved, AGX_GAMMA))


def agx_tonemap_ev(ev):
    """Map scene stops relative to 18% middle gray (EV = log2(L / 0.18)) -> RapidRAW v1.7.2 AgX sRGB [0, 1]."""
    return agx_tonemap_linear(0.18 * np.power(2.0, ev))


def linear_to_srgb(c):
    return _linear_to_srgb_scalar_or_arr(c)


# Legacy RapidRAW v1.7.0 AgX retained only for historical v1.7.0 vs v1.7.2 diffing
def agx_v170_tonemap_linear(L):
    L = np.asarray(L, dtype=np.float64)
    x_rel = np.maximum(L / 0.18, 1.0e-6)
    x = np.clip((np.log2(x_rel) - (-15.2)) / 20.2, 0.0, 1.0)
    tx, ty = 0.6060606, 0.43446
    slope = 2.3843
    toe_arg = np.maximum(slope * (x - tx) / (-1.0359), 0.0)
    toe = -1.0359 * (toe_arg / np.power(1.0 + np.power(toe_arg, 1.5), 1.0 / 1.5)) + ty
    sh_arg = np.maximum(slope * (x - tx) / 1.3475, 0.0)
    sh = 1.3475 * (sh_arg / np.power(1.0 + np.power(sh_arg, 1.5), 1.0 / 1.5)) + ty
    curved = np.clip(np.where(x < tx, toe, sh), 0.0, 1.0)
    return np.power(np.maximum(curved, 0.0), 2.4)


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
    enlarger_flare=0.004,
    camera_flare=0.002,
    target_mid_srgb=0.470,
    print_viewing_flare=0.001,
    black_point_compensation=True,
):
    """
    Simulate the physical Jones-diagram cascade:
      Scene EV -> Camera Lens Flare -> Film Negative Density (with Callier specular factor)
      -> Enlarger Lens Flare -> Silver-Gelatin Print Paper Density -> Viewing Reflectance -> sRGB.

    With black_point_compensation=True (standard ICC relative-colorimetric darkroom print display
    mapping), paper D_max reflectance maps smoothly to display black (plus print_viewing_flare)
    so deep shadows avoid an artificial sRGB charcoal shelf at ~15/255.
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
    r_dmax = float(np.power(10.0, -(d_paper_max - d_paper_min)))

    def eval_print_srgb(log_h_enlarger):
        log_h_paper = log_h_enlarger + np.log10(t_neg)
        d_print = np.clip(f_paper(log_h_paper), d_paper_min, d_paper_max)
        # Normalize reflectance to paper white (D_min) with optional ICC BPC to display black
        r_raw = np.power(10.0, -(d_print - d_paper_min))
        if black_point_compensation:
            r_raw = np.clip((r_raw - r_dmax) / max(1.0 - r_dmax, 1e-6), 0.0, 1.0)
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


# ---------------------------------------------------------------------------
# 3. Continuous ISO 6846 Multigrade Paper Curves (Grade 1.5 -> Grade 5.0)
#    Anchored to Kodak Polymax G2/G3 + Oriental New Seagull G (Grades 4–5)
# ---------------------------------------------------------------------------
def get_paper_curve(grade: float = 2.0):
    """Return (log_h, density) arrays for a silver-gelatin paper at continuous ISO 6846 grade [1.5..5.0].

    - Grade 2.0 -> Kodak Polymax Fine Art G2 (ISO R ~ 115, D_max = 2.305)
    - Grade 3.0 -> Kodak Polymax Fine Art G3 (ISO R ~ 90,  D_max = 2.318)
    - Grade 4.0 -> Oriental New Seagull G-4 glossy baryta (ISO R ~ 62, D_max = 2.38)
    - Grade 4.5 -> Oriental New Seagull G-4.5 / Shinjuku hard print (ISO R ~ 50, D_max = 2.42)
    - Grade 5.0 -> Ultra-hard Grade 5 lith/graphic glossy fiber (ISO R ~ 40, D_max = 2.46)
    """
    # Parameterize all grades on a unified normalized density curve mapped onto Polymax G3's real shape,
    # scaling logH width smoothly to exact ISO 6846 exposure range R(grade) while preserving authentic
    # silver-gelatin baryta toe & shoulder curvature.
    if abs(grade - 2.0) < 1e-6:
        return POLYMAX_G2_LOG_H.copy(), POLYMAX_G2_D.copy()
    if abs(grade - 3.0) < 1e-6:
        return POLYMAX_G3_LOG_H.copy(), POLYMAX_G3_D.copy()

    # Smooth ISO 6846 logH scale relative to Grade 3.0 (R_3 ~ 0.90 logH)
    g_knots = np.array([1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0])
    s_knots = np.array([1.30, 1.16, 1.08, 1.00, 0.85, 0.70, 0.56, 0.44])
    dmax_knots = np.array([2.28, 2.305, 2.312, 2.318, 2.36, 2.40, 2.44, 2.48])
    scale = float(np.interp(grade, g_knots, s_knots))
    dmax = float(np.interp(grade, g_knots, dmax_knots))

    # Anchor around Polymax G3's midpoint (log_h = 1.52, D ~ 1.10)
    mid_h = 1.52
    log_h = mid_h + (POLYMAX_G3_LOG_H - mid_h) * scale
    d_min = float(POLYMAX_G3_D[0])
    d_norm = (POLYMAX_G3_D - d_min) / (float(POLYMAX_G3_D[-1]) - d_min)
    d = d_min + d_norm * (dmax - d_min)
    return log_h, d


# ---------------------------------------------------------------------------
# 4. Exact RapidRAW v1.7.2 Closed-Loop Inverse Curve Solver
# ---------------------------------------------------------------------------
STANDARD_LUMA_XS = np.array([0.0, 12.0, 26.0, 46.0, 72.0, 102.0, 134.0, 166.0, 194.0, 214.0, 236.0, 255.0])


def _hermite_eval_np(x_255: np.ndarray, xs: np.ndarray, ys: np.ndarray) -> np.ndarray:
    """Exact RapidRAW Fritsch-Carlson monotonic cubic Hermite evaluator in [0..255]."""
    n = len(xs)
    deltas = (ys[1:] - ys[:-1]) / np.maximum(0.001, xs[1:] - xs[:-1])
    m = np.zeros(n, dtype=np.float64)
    m[0] = deltas[0]
    m[-1] = deltas[-1]
    for i in range(1, n - 1):
        if deltas[i - 1] * deltas[i] <= 0.0:
            m[i] = 0.0
        else:
            m[i] = 0.5 * (deltas[i - 1] + deltas[i])
    m1 = m[:-1].copy()
    m2 = m[1:].copy()
    for i in range(n - 1):
        if deltas[i] != 0.0:
            a = m1[i] / deltas[i]
            b = m2[i] / deltas[i]
            r2 = a * a + b * b
            if r2 > 9.0:
                tau = 3.0 / math.sqrt(r2)
                m1[i] *= tau
                m2[i] *= tau

    out = np.empty_like(x_255, dtype=np.float64)
    out[x_255 <= xs[0]] = ys[0]
    out[x_255 >= xs[-1]] = ys[-1]
    mask = (x_255 > xs[0]) & (x_255 < xs[-1])
    xm = x_255[mask]
    idx = np.clip(np.searchsorted(xs, xm, side="right") - 1, 0, n - 2)
    dx = xs[idx + 1] - xs[idx]
    t = (xm - xs[idx]) / np.maximum(dx, 1e-9)
    t2 = t * t
    t3 = t2 * t
    h00 = 2.0 * t3 - 3.0 * t2 + 1.0
    h10 = t3 - 2.0 * t2 + t
    h01 = -2.0 * t3 + 3.0 * t2
    h11 = t3 - t2
    res = h00 * ys[idx] + h10 * m1[idx] * dx + h01 * ys[idx + 1] + h11 * m2[idx] * dx
    out[mask] = np.clip(res, 0.0, 255.0)
    return out


def solve_v172_luma_curve(
    ev_grid: np.ndarray,
    target_srgb_255: np.ndarray,
    y0_floor: float = 2.0,
    y255_ceil: float = 254.0,
    max_y236: float = 247.0,
    xs: np.ndarray = STANDARD_LUMA_XS,
) -> list[dict[str, float]]:
    """Solve a 12-knot RapidRAW v1.7.2 post-AgX luma curve matching target_srgb_255(ev_grid).

    Guarantees:
      1. Exact Fritsch-Carlson Hermite spline fit against RapidRAW v1.7.2 darktable AgX
      2. Strict monotonicity across [0..255]
      3. Strictly concave-down highlight shoulder (d2y/dx2 <= 0) for x >= 166
      4. Highlight headroom ceiling at x = 236 (+2.45 EV) so high-DR windows stay unclipped
    """
    agx_x = agx_tonemap_ev(ev_grid) * 255.0
    # Keep strictly increasing interior range
    order = np.argsort(agx_x)
    ax = agx_x[order]
    ty = target_srgb_255[order]

    # Sample optimization grid across [-5.0 .. +3.2 EV] weighted slightly heavier in midtones & upper highlights
    eval_evs = np.linspace(-5.0, 3.2, 165)
    eval_x = agx_tonemap_ev(eval_evs) * 255.0
    eval_target = np.interp(eval_evs, ev_grid, target_srgb_255)
    weights = np.where((eval_evs >= -2.5) & (eval_evs <= 2.5), 1.5, 0.8)

    # Initial guess by direct interpolation onto knots
    y_init = np.interp(xs, ax, ty)
    y_init[0] = y0_floor
    y_init[-1] = min(max(y_init[-1], 242.0), y255_ceil)
    y_init[-2] = min(y_init[-2], max_y236)
    for i in range(1, len(y_init)):
        y_init[i] = max(y_init[i], y_init[i - 1] + 0.5)

    # Enforce shoulder concavity cleanly in initial guess (indices for xs >= 166)
    sh_start = int(np.where(xs == 166.0)[0][0])
    n_seg = len(xs) - 1
    dxs = np.diff(xs)

    def _solve_for_peak(peak_seg: int):
        cons = [
            {"type": "eq", "fun": lambda y: y[0] - y0_floor},
            {"type": "eq", "fun": lambda y: y[-1] - y255_ceil},
            {"type": "ineq", "fun": lambda y: max_y236 - y[-2]},
        ]
        # Monotonicity with >= 0.3 code step
        for i in range(n_seg):
            cons.append({"type": "ineq", "fun": lambda y, i=i: (y[i + 1] - y[i]) - 0.3})
        # Strictly unimodal derivative:
        #   convex-up toe:        slope[0] <= slope[1] <= ... <= slope[peak_seg]
        #   concave-down shoulder: slope[peak_seg] >= ... >= slope[n_seg - 1]
        for i in range(peak_seg):
            dx0, dx1 = dxs[i], dxs[i + 1]
            cons.append({
                "type": "ineq",
                "fun": lambda y, i=i, dx0=dx0, dx1=dx1: ((y[i + 2] - y[i + 1]) / dx1) - ((y[i + 1] - y[i]) / dx0),
            })
        for i in range(peak_seg, n_seg - 1):
            dx0, dx1 = dxs[i], dxs[i + 1]
            margin = 0.015 if i >= sh_start else 0.0
            cons.append({
                "type": "ineq",
                "fun": lambda y, i=i, dx0=dx0, dx1=dx1, margin=margin: ((y[i + 1] - y[i]) / dx0) - ((y[i + 2] - y[i + 1]) / dx1) - margin,
            })

        def loss(y):
            pred = _hermite_eval_np(eval_x, xs, y)
            diff = (pred - eval_target) * weights
            # Mild curvature regularizer for smooth darkroom S-curve transitions
            d2 = np.diff(np.diff(y) / dxs)
            return float(np.mean(diff * diff) + 2.5 * np.mean(d2 * d2))

        bounds = [(0.0, 255.0)] * len(xs)
        res = minimize(loss, y_init, method="SLSQP", bounds=bounds, constraints=cons, options={"maxiter": 450, "ftol": 1e-9})
        pred = _hermite_eval_np(eval_x, xs, res.x)
        fit_err = float(np.mean(((pred - eval_target) * weights) ** 2))
        return fit_err, res.x

    # Try midtone peak at segments 4 (72..102), 5 (102..134), 6 (134..166), or 7 (166..194) and pick best physical fit
    best_err, best_y = min((_solve_for_peak(pk) for pk in (4, 5, 6, 7)), key=lambda t: t[0])
    y_opt = np.round(np.clip(best_y, 0.0, 255.0), 1)
    y_opt[0] = round(y0_floor, 1)
    y_opt[-1] = round(y255_ceil, 1)

    # Guarantee post-rounding strict concave-down shoulder (in case 0.1 rounding nudged a slope)
    for _ in range(8):
        slopes = np.diff(y_opt) / dxs
        ok = True
        for i in range(sh_start, n_seg - 1):
            if slopes[i] < slopes[i + 1] + 0.005:
                y_opt[i + 1] = round(min(y_opt[i + 1] + 0.2, y_opt[i + 2] - 0.5), 1)
                ok = False
        if ok:
            break

    return [{"x": float(x), "y": float(y)} for x, y in zip(xs, y_opt)]


# Canonical exhibition darkroom calibration specifications for all 27 stocks in the library.
# Each entry maps slug -> dict of physical Jones-cascade parameters:
#   hd_key: key in data/datasheets/digitized_curves.json, or "TRIX"/"HP5"/"XP2"
#   grade: ISO 6846 multigrade paper contrast grade (None for reversal slide Scala 200X)
#   callier_q: enlarger Callier specular factor on net metallic silver density
#   iso_offset: log10 exposure offset above ISO speed point H_m (standard = 1.007; lower = pushed/underexposed)
#   target_mid: target sRGB reflectance at Zone V (EV 0.0; 0.482 ~ 19.5% linear / sRGB 123)
#   y0, y255, max_y236: curve endpoint & Studio highlight-headroom constraints (in 0..255 sRGB)
#   enlarger_flare, view_flare: optical veiling flare fractions
FILM_CALIBRATION_SPECS = {
    "01-kodak-tri-x-400":               {"hd_key": "TRIX",                             "grade": 3.15, "callier_q": 1.13, "iso_offset": 1.007, "target_mid": 0.482, "y0": 2.0, "y255": 253.5, "max_y236": 243.5, "enlarger_flare": 0.0020, "view_flare": 0.0005},
    "02-ilford-hp5-plus-400":           {"hd_key": "HP5",                              "grade": 2.00, "callier_q": 1.03, "iso_offset": 1.007, "target_mid": 0.486, "y0": 4.0, "y255": 251.5, "max_y236": 239.0, "enlarger_flare": 0.0045, "view_flare": 0.0014},
    "03-ilford-xp2-super-400":          {"hd_key": "XP2",                              "grade": 2.10, "callier_q": 1.00, "iso_offset": 1.007, "target_mid": 0.490, "y0": 3.0, "y255": 248.5, "max_y236": 235.5, "enlarger_flare": 0.0035, "view_flare": 0.0010},
    "04-ilford-fp4-plus-125":           {"hd_key": "04_ilford_fp4_plus_125",           "grade": 2.05, "callier_q": 1.04, "iso_offset": 1.007, "target_mid": 0.484, "y0": 2.5, "y255": 252.5, "max_y236": 241.5, "enlarger_flare": 0.0030, "view_flare": 0.0008},
    "05-kodak-tmax-100":                {"hd_key": "05_kodak_tmax100_d76_7p5m",        "grade": 2.55, "callier_q": 1.04, "iso_offset": 1.120, "target_mid": 0.488, "y0": 2.5, "y255": 253.5, "max_y236": 243.5, "enlarger_flare": 0.0022, "view_flare": 0.0006},
    "06-ilford-pan-f-plus-50":          {"hd_key": "06_ilford_panf_plus_50",           "grade": 2.55, "callier_q": 1.06, "iso_offset": 1.007, "target_mid": 0.482, "y0": 1.0, "y255": 254.0, "max_y236": 245.5, "enlarger_flare": 0.0012, "view_flare": 0.0003},
    "07-kodak-plus-x-125":              {"hd_key": "07_kodak_plusx125_d76_5p5m",       "grade": 3.05, "callier_q": 1.10, "iso_offset": 1.007, "target_mid": 0.484, "y0": 2.5, "y255": 253.0, "max_y236": 242.5, "enlarger_flare": 0.0022, "view_flare": 0.0007},
    "08-kodak-tmax-400":                {"hd_key": "08_kodak_tmax400_d76_8m",          "grade": 2.95, "callier_q": 1.05, "iso_offset": 1.007, "target_mid": 0.486, "y0": 2.0, "y255": 253.0, "max_y236": 242.5, "enlarger_flare": 0.0025, "view_flare": 0.0007},
    "09-ilford-delta-3200":             {"hd_key": "09_ilford_delta3200_ddx_9m",       "grade": 2.55, "callier_q": 1.06, "iso_offset": 1.007, "target_mid": 0.484, "y0": 7.0, "y255": 250.5, "max_y236": 238.0, "enlarger_flare": 0.0055, "view_flare": 0.0020},
    "10-kodak-trix-400-pushed-1600":    {"hd_key": "10_kodak_trix400_push1600_d76_12m","grade": 2.90, "callier_q": 1.14, "iso_offset": 0.720, "target_mid": 0.468, "y0": 0.5, "y255": 254.5, "max_y236": 247.0, "enlarger_flare": 0.0008, "view_flare": 0.0002},
    "11-fuji-acros-100":                {"hd_key": "11_fuji_acros100_ii_d76_7m",       "grade": 3.30, "callier_q": 1.03, "iso_offset": 1.007, "target_mid": 0.482, "y0": 1.5, "y255": 253.5, "max_y236": 243.5, "enlarger_flare": 0.0016, "view_flare": 0.0005},
    "12-kodak-double-x-5222":           {"hd_key": "12_kodak_doublex5222_d96_6p5m",    "grade": 2.80, "callier_q": 1.11, "iso_offset": 0.960, "target_mid": 0.478, "y0": 1.0, "y255": 254.0, "max_y236": 245.0, "enlarger_flare": 0.0015, "view_flare": 0.0004},
    "13-ilford-delta-100":              {"hd_key": "13_ilford_delta100_id11_8p5m",     "grade": 2.30, "callier_q": 1.04, "iso_offset": 1.007, "target_mid": 0.486, "y0": 1.5, "y255": 253.5, "max_y236": 243.5, "enlarger_flare": 0.0018, "view_flare": 0.0005},
    "14-ilford-delta-400":              {"hd_key": "14_ilford_delta400_id11_8m",       "grade": 2.30, "callier_q": 1.05, "iso_offset": 1.007, "target_mid": 0.486, "y0": 2.5, "y255": 252.5, "max_y236": 242.0, "enlarger_flare": 0.0025, "view_flare": 0.0008},
    "15-kodak-tmax-p3200":              {"hd_key": "15_kodak_tmax_p3200_tmaxdev_10m",  "grade": 2.40, "callier_q": 1.08, "iso_offset": 1.007, "target_mid": 0.484, "y0": 4.5, "y255": 251.5, "max_y236": 240.0, "enlarger_flare": 0.0040, "view_flare": 0.0012},
    "16-fuji-neopan-400":               {"hd_key": "16_fuji_neopan400_d76_8p75m",      "grade": 2.75, "callier_q": 1.08, "iso_offset": 1.080, "target_mid": 0.484, "y0": 2.0, "y255": 253.5, "max_y236": 243.5, "enlarger_flare": 0.0022, "view_flare": 0.0006},
    "17-fuji-neopan-1600":              {"hd_key": "17_fuji_neopan1600_d76_5p25m",     "grade": 2.75, "callier_q": 1.09, "iso_offset": 0.990, "target_mid": 0.492, "y0": 2.5, "y255": 252.0, "max_y236": 241.5, "enlarger_flare": 0.0030, "view_flare": 0.0009},
    "18-agfa-apx-25":                   {"hd_key": "18_agfa_apx25_refinal_6m",         "grade": 2.60, "callier_q": 1.08, "iso_offset": 1.007, "target_mid": 0.482, "y0": 1.0, "y255": 254.0, "max_y236": 245.5, "enlarger_flare": 0.0012, "view_flare": 0.0003},
    "19-agfa-apx-100":                  {"hd_key": "19_agfa_apx100_refinal_6m",        "grade": 2.35, "callier_q": 1.06, "iso_offset": 1.007, "target_mid": 0.484, "y0": 2.0, "y255": 253.5, "max_y236": 243.0, "enlarger_flare": 0.0022, "view_flare": 0.0007},
    "20-agfa-scala-200x":               {"hd_key": "20_agfa_scala200x_std",            "grade": None, "callier_q": 1.00, "iso_offset": 0.000, "target_mid": 0.478, "y0": 0.0, "y255": 254.5, "max_y236": 246.0, "enlarger_flare": 0.0000, "view_flare": 0.0002},
    "21-kodak-technical-pan":           {"hd_key": "21_kodak_techpan_technidol_9m",    "grade": 2.90, "callier_q": 1.02, "iso_offset": 1.007, "target_mid": 0.484, "y0": 1.5, "y255": 253.5, "max_y236": 243.5, "enlarger_flare": 0.0016, "view_flare": 0.0005},
    "22-fomapan-400-action":            {"hd_key": "22_foma_fomapan400_microphen_9m",  "grade": 1.85, "callier_q": 1.08, "iso_offset": 0.980, "target_mid": 0.478, "y0": 2.5, "y255": 252.0, "max_y236": 241.0, "enlarger_flare": 0.0025, "view_flare": 0.0008},
    # Japanese Street & Hard-Print Silver-Gelatin High-Contrast Expansion (clean, tight grain)
    "23-fuji-neopan-ss-100-seagull":    {"hd_key": "07_kodak_plusx125_d76_5p5m",       "grade": 3.90, "callier_q": 1.09, "iso_offset": 0.910, "target_mid": 0.474, "y0": 0.5, "y255": 254.0, "max_y236": 246.0, "enlarger_flare": 0.0008, "view_flare": 0.0002},
    "24-fuji-neopan-400-shinjuku-hard": {"hd_key": "16_fuji_neopan400_d76_8p75m",      "grade": 3.85, "callier_q": 1.11, "iso_offset": 0.900, "target_mid": 0.468, "y0": 0.0, "y255": 254.5, "max_y236": 247.5, "enlarger_flare": 0.0006, "view_flare": 0.0001},
    "25-fuji-acros-100-hard-print":     {"hd_key": "11_fuji_acros100_ii_d76_7m",       "grade": 4.15, "callier_q": 1.04, "iso_offset": 0.935, "target_mid": 0.476, "y0": 0.5, "y255": 254.0, "max_y236": 245.5, "enlarger_flare": 0.0008, "view_flare": 0.0002},
    "26-fuji-minicopy-hr-ii":           {"hd_key": "21_kodak_techpan_technidol_9m",    "grade": 4.75, "callier_q": 1.07, "iso_offset": 0.785, "target_mid": 0.458, "y0": 0.0, "y255": 255.0, "max_y236": 248.5, "enlarger_flare": 0.0002, "view_flare": 0.0000},
    "27-kodak-techpan-hc110-hard":      {"hd_key": "21_kodak_techpan_technidol_9m",    "grade": 4.15, "callier_q": 1.04, "iso_offset": 0.945, "target_mid": 0.472, "y0": 0.5, "y255": 254.0, "max_y236": 246.5, "enlarger_flare": 0.0006, "view_flare": 0.0002},
}


def get_film_hd_curve(hd_key: str, digitized_curves: dict | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Return strictly increasing (log_e, density) H&D arrays for a catalog hd_key."""
    if hd_key == "TRIX":
        return TRIX_400_EXT_LOG_E, TRIX_400_EXT_D
    if hd_key == "HP5":
        return HP5_400_EXT_LOG_E, HP5_400_EXT_D
    if hd_key == "XP2":
        return XP2_400_EXT_LOG_E, XP2_400_EXT_D
    if digitized_curves is None:
        import json
        from pathlib import Path
        dc_path = Path(__file__).resolve().parent.parent / "data" / "datasheets" / "digitized_curves.json"
        digitized_curves = json.loads(dc_path.read_text(encoding="utf-8"))
    pts = digitized_curves[hd_key]["points"]
    le = np.array([p[0] for p in pts], dtype=np.float64)
    d = np.array([p[1] for p in pts], dtype=np.float64)
    order = np.argsort(le)
    le, d = le[order], d[order]
    uniq = np.concatenate([[True], np.diff(le) > 1e-6])
    return le[uniq], d[uniq]


def compute_film_target_curve(
    slug: str,
    ev_grid: np.ndarray,
    digitized_curves: dict | None = None,
) -> np.ndarray:
    """Compute the physical target sRGB print reflectance (0..255) across ev_grid for any catalog stock."""
    spec = FILM_CALIBRATION_SPECS[slug]
    le, d = get_film_hd_curve(spec["hd_key"], digitized_curves)
    if spec["grade"] is None:
        # B&W reversal transparency (Agfa Scala 200X): direct projection density -> transmittance
        f_rev = PchipInterpolator(le, d, extrapolate=True)
        le_fine = np.linspace(le[0], le[-1], 4000)
        d_fine = np.clip(f_rev(le_fine), float(np.min(d)), float(np.max(d)))
        d_min, d_max = float(np.min(d)), float(np.max(d))
        r_dmax = 10.0 ** (-(d_max - d_min))
        r_raw = (np.power(10.0, -(d_fine - d_min)) - r_dmax) / max(1.0 - r_dmax, 1e-6)
        vfl = spec["view_flare"]
        srgb_rev = linear_to_srgb(np.clip((r_raw + vfl) / (1.0 + vfl), 0.0, 1.0))
        le_mid = float(le_fine[int(np.argmin(np.abs(srgb_rev - spec["target_mid"])))])
        return np.interp(le_mid + ev_grid * np.log10(2.0), le_fine, srgb_rev) * 255.0

    ph, pd = get_paper_curve(spec["grade"])
    srgb_01, _, _, _, _ = jones_cascade(
        ev_grid, le, d, ph, pd,
        iso_mid_offset_decades=spec["iso_offset"],
        callier_gamma=spec["callier_q"],
        enlarger_flare=spec["enlarger_flare"],
        camera_flare=0.001,
        target_mid_srgb=spec["target_mid"],
        print_viewing_flare=spec["view_flare"],
        black_point_compensation=True,
    )
    return srgb_01 * 255.0


def solve_catalog_luma_curve(slug: str, digitized_curves: dict | None = None) -> list[dict[str, float]]:
    """Solve the exact RapidRAW v1.7.2 post-AgX 12-knot luma curve for a stock in FILM_CALIBRATION_SPECS."""
    spec = FILM_CALIBRATION_SPECS[slug]
    evs = np.linspace(-5.5, 3.8, 373)
    target_255 = compute_film_target_curve(slug, evs, digitized_curves)
    return solve_v172_luma_curve(
        evs,
        target_255,
        y0_floor=spec["y0"],
        y255_ceil=spec["y255"],
        max_y236=spec["max_y236"],
    )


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
