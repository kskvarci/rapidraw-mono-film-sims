#!/usr/bin/env python3
"""
6-Axis Classical B&W Film & Darkroom Print Benchmark Harness for RapidRAW v1.7.2+

Measures every film preset and darkroom toner through the real installed RapidRAW
headless Vulkan GPU pipeline (with `"baselineExposure": true` matching the live GUI)
across the 6 measurable non-spectral B&W criteria:

  1. Sensitometry & Zone System (ISO 6 / Jones Cascade):
     Closed-loop GPU step wedge (-5.0 EV .. +2.47 EV) vs. digitized datasheet
     Jones-cascade target; Zone II/III/V/VII/VIII anchors, midtone slope, clip %.
  2. Grain Magnitude & Multi-Zone Envelope (ANSI/I3A IT2.40):
     Uniform grain RMS sigma(L) across Zones II..VIII with the preset's curve active.
  3. Grain Structure / Clumpiness (Wiener Noise Power Spectrum - NPS):
     2D-FFT radial PSD centroid (px/cycle @ 6K), ClumpLo/Hi ratio, and radial PSD
     distance against high-resolution (3.7K-5.6K) real 35mm film scans.
  4. Acutance, MTF50 & Adjacency Halo (ISO 6328 / Slanted-Edge ESF):
     5-degree slanted edge MTF50, MTF20, and edge overshoot/undershoot (Mackie halo),
     capturing RapidRAW's grain_softness vs. guided-filter clarity/structure balance.
  5. Halation / Specular Highlight Bloom:
     Radial bloom profile around a +2.5 EV specular disc on a -4 EV dark field.
  6. Print Tone & Split-Toning Trajectory (OKLab):
     Measured OKLab (L*, a*, b*, C*, hue) across L = 15%..85% for darkroom toners
     and neutrality check for film styles.

Also renders scale-matched 1:1 visual inspection sheets (Lanczos full-frame +
native 6K crops + frame-scale-matched high-res real 35mm scan crops).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import uniform_filter

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import build_presets  # noqa: E402
import film_catalog  # noqa: E402
import film_physics  # noqa: E402

DPREVIEW_DIR = REPO / "samples" / "gr4m-dpreview"
DIGITIZED_JSON = REPO / "data" / "datasheets" / "digitized_curves.json"
HIGHRES_SCANS = {
    "01-kodak-tri-x-400": [
        REPO / "samples/real-film-scans/trix/trix_garage_4695px.png",
    ],
    "02-ilford-hp5-plus-400": [
        REPO / "samples/real-film-scans/hp5/hp5_station_5633px.png",
        REPO / "samples/real-film-scans/hp5/hp5_wilhelmshaven_3750px.png",
    ],
    "03-ilford-xp2-super-400": [
        REPO / "samples/real-film-scans/xp2/xp2_factory_5444px.jpg",
        REPO / "samples/real-film-scans/xp2/xp2_library_5444px.jpg",
    ],
}

# Map film slug -> digitized_curves.json key (films 01-03 live in film_physics.py)
DIGITIZED_KEY_MAP = {
    "04-ilford-fp4-plus-125": "04_ilford_fp4_plus_125",
    "05-kodak-tmax-100": "05_kodak_tmax100_d76_7p5m",
    "06-ilford-pan-f-plus-50": "06_ilford_panf_plus_50",
    "07-kodak-plus-x-125": "07_kodak_plusx125_d76_5p5m",
    "08-kodak-tmax-400": "08_kodak_tmax400_d76_8m",
    "09-ilford-delta-3200": "09_ilford_delta3200_ddx_9m",
    "10-kodak-trix-400-pushed-1600": "10_kodak_trix400_push1600_d76_12m",
    "11-fuji-acros-100": "11_fuji_acros100_ii_d76_7m",
    "12-kodak-double-x-5222": "12_kodak_doublex5222_d96_6p5m",
    "13-ilford-delta-100": "13_ilford_delta100_id11_8p5m",
    "14-ilford-delta-400": "14_ilford_delta400_id11_8m",
    "15-kodak-tmax-p3200": "15_kodak_tmax_p3200_tmaxdev_10m",
    "16-fuji-neopan-400": "16_fuji_neopan400_d76_8p75m",
    "17-fuji-neopan-1600": "17_fuji_neopan1600_d76_5p25m",
    "18-agfa-apx-25": "18_agfa_apx25_refinal_6m",
    "19-agfa-apx-100": "19_agfa_apx100_refinal_6m",
    "20-agfa-scala-200x": "20_agfa_scala200x_std",
    "21-kodak-technical-pan": "21_kodak_techpan_technidol_9m",
    "22-fomapan-400-action": "22_foma_fomapan400_microphen_9m",
}

BENCH_SCENES = [
    ("portrait", "Portrait Window (ISO 320)", "01_portrait_window_iso320.dng"),
    ("desert", "Desert Sun (ISO 160)", "02_desert_sun_iso160.dng"),
    ("street", "Arch Louvers (ISO 320)", "4894568562.dng"),
    ("studio", "Studio High-DR (ISO 500)", "4468084020.dng"),
    ("night", "Night Neon (ISO 12800)", "07_night_puddle_iso12800.dng"),
]

# ---------------------------------------------------------------------------
# Color & RapidRAW v1.7.2 Darktable AgX Helpers
# ---------------------------------------------------------------------------


def srgb_encode(x: np.ndarray | float) -> np.ndarray:
    x = np.clip(np.asarray(x, dtype=np.float64), 0.0, 1.0)
    return np.where(x <= 0.0031308, 12.92 * x, 1.055 * np.power(x, 1.0 / 2.4) - 0.055)


def srgb_decode(x: np.ndarray | float) -> np.ndarray:
    x = np.clip(np.asarray(x, dtype=np.float64), 0.0, 1.0)
    return np.where(x <= 0.04045, x / 12.92, np.power((x + 0.055) / 1.055, 2.4))


def agx_v172_linear_to_srgb(v: np.ndarray | float) -> np.ndarray:
    """Exact RapidRAW v1.7.1+/v1.7.2 Darktable AgX tone mapper (src-tauri/src/render/agx.rs)."""
    BLACK_EV = -10.0
    WHITE_EV = 3.4
    HDR_WHITE_EV = 6.5
    MIDDLE_GREY = 0.18
    EXPOSURE_BIAS_EV = 0.3
    CONTRAST = 3.0
    TOE_POWER = 1.5
    SHOULDER_POWER = 3.3
    GAMMA = 2.2
    EPS = 1e-6

    range_ev = WHITE_EV - BLACK_EV
    pivot_x = -BLACK_EV / range_ev
    pivot_y = MIDDLE_GREY ** (1.0 / GAMMA)
    slope = CONTRAST * range_ev / (HDR_WHITE_EV - BLACK_EV)
    scene_grey = MIDDLE_GREY * (2.0 ** (-EXPOSURE_BIAS_EV))

    def sigmoid_scale(run: float, rise: float, sl: float, pw: float) -> float:
        return (rise ** (-pw) - (sl * run) ** (-pw)) ** (-1.0 / pw)

    toe_scale = -sigmoid_scale(pivot_x, pivot_y, slope, TOE_POWER)
    shoulder_scale = sigmoid_scale(1.0 - pivot_x, 1.0 - pivot_y, slope, SHOULDER_POWER)

    v = np.asarray(v, dtype=np.float64)
    exp_v = np.log2(np.maximum(v / scene_grey, EPS))
    x = np.clip((exp_v - BLACK_EV) / range_ev, 0.0, 1.0)

    is_toe = x < pivot_x
    scale = np.where(is_toe, toe_scale, shoulder_scale)
    power = np.where(is_toe, TOE_POWER, SHOULDER_POWER)
    u = slope * (x - pivot_x) / scale
    sig = u / np.power(1.0 + np.power(np.maximum(u, 0.0), power), 1.0 / power)
    curved = np.clip(scale * sig + pivot_y, 0.0, 1.0)
    return srgb_encode(np.power(curved, GAMMA))


def srgb_to_oklab(rgb_u8: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Convert sRGB [0..255] array (..., 3) -> OKLab (L, a, b)."""
    lin = srgb_decode(rgb_u8.astype(np.float64) / 255.0)
    r, g, b = lin[..., 0], lin[..., 1], lin[..., 2]
    l_ = np.cbrt(np.maximum(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b, 0.0))
    m_ = np.cbrt(np.maximum(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b, 0.0))
    s_ = np.cbrt(np.maximum(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b, 0.0))
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    b_ = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return L, a, b_


def fast_u8_stats(gray: np.ndarray) -> dict[str, float]:
    """O(N) histogram percentiles and clip stats on uint8 array."""
    hist = np.bincount(gray.ravel(), minlength=256)
    n = float(gray.size)
    cdf = np.cumsum(hist) / n
    qs = [float(np.searchsorted(cdf, q)) for q in (0.05, 0.25, 0.50, 0.75, 0.95, 0.99)]
    return {
        "p5": qs[0],
        "p25": qs[1],
        "p50": qs[2],
        "p75": qs[3],
        "p95": qs[4],
        "p99": qs[5],
        "iqr": qs[3] - qs[1],
        "pct_black": round(100.0 * float(hist[:3].sum()) / n, 2),
        "pct_white": round(100.0 * float(hist[253:].sum()) / n, 2),
    }


# ---------------------------------------------------------------------------
# Jones-Cascade Theoretical Target Curve per Film
# ---------------------------------------------------------------------------


def load_jones_targets(ev_grid: np.ndarray) -> dict[str, np.ndarray]:
    """Compute theoretical Jones-cascade target sRGB [0..255] for every catalog stock."""
    dc = json.loads(DIGITIZED_JSON.read_text()) if DIGITIZED_JSON.exists() else {}
    return {
        slug: film_physics.compute_film_target_curve(slug, ev_grid, dc)
        for slug in film_physics.FILM_CALIBRATION_SPECS
    }


# ---------------------------------------------------------------------------
# 6-Axis Optical Calibration Plate Generator (6192 x 4128)
# ---------------------------------------------------------------------------

STEP_EVS = np.array([
    -5.0, -4.5, -4.0, -3.5, -3.0, -2.5, -2.0, -1.5,
    -1.0, -0.5,  0.0,  0.5,  1.0,  1.5,  2.0,  2.47,
], dtype=np.float64)

ZONE_GRAIN_SPECS = [
    ("Z2", -3.0),
    ("Z3", -2.0),
    ("Z4", -1.0),
    ("Z5",  0.0),
    ("Z6",  1.0),
    ("Z7",  1.8),
    ("Z8",  2.35),
]

RADIAL_FREQ_EDGES = np.linspace(0.015, 0.45, 21)  # 20 radial frequency bins (cyc / 6K px)


def build_calibration_plate(out_path: Path) -> dict[str, Any]:
    """Build a 6192x4128 8-bit sRGB PNG optical calibration plate.

    Since RapidRAW decodes PNG with srgb_to_linear and then applies Darktable AgX
    (when toneMapper='agx'), encoding exact srgb_encode(0.18 * 2^EV) drives the exact
    same linear luminance range [-5.0 .. +2.47 EV] through GPU AgX + curve + clarity
    + glow + grain in a single 6192x4128 pass!
    """
    W, H = 6192, 4128
    plate = np.full((H, W), 118, dtype=np.uint8)  # Zone V background
    meta: dict[str, Any] = {"step_boxes": [], "zone_boxes": []}

    # 1) Top strip (y=0..700): 16-step sensitometric wedge (-5.0 EV .. +2.47 EV)
    sw = W // len(STEP_EVS)
    for i, ev in enumerate(STEP_EVS):
        lin = min(0.18 * (2.0 ** ev), 1.0)
        code = int(np.clip(np.round(float(srgb_encode(lin)) * 255.0), 0, 255))
        x0, x1 = i * sw, (i + 1) * sw if i < len(STEP_EVS) - 1 else W
        plate[0:700, x0:x1] = code
        meta["step_boxes"].append({"ev": float(ev), "in_code": code, "box": [x0 + 40, 80, x1 - 40, 620]})

    # 2) Middle band (y=800..2800): 7 large uniform Zone grain patches (Z2..Z8)
    zw = W // len(ZONE_GRAIN_SPECS)
    for i, (zname, ev) in enumerate(ZONE_GRAIN_SPECS):
        lin = min(0.18 * (2.0 ** ev), 1.0)
        code = int(np.clip(np.round(float(srgb_encode(lin)) * 255.0), 0, 255))
        x0, x1 = i * zw, (i + 1) * zw if i < len(ZONE_GRAIN_SPECS) - 1 else W
        plate[800:2800, x0:x1] = code
        meta["zone_boxes"].append({"zone": zname, "ev": float(ev), "in_code": code, "box": [x0 + 80, 920, x1 - 80, 2680]})

    # 3) Bottom-left (y=2920..4020, x=200..2400): Slanted-edge MTF target (5 deg tilt)
    #    Low side = -1.5 EV (~74 sRGB), High side = +1.5 EV (~188 sRGB), smooth 0.6px AA
    ex0, ey0, ex1, ey1 = 200, 2920, 2400, 4020
    eh, ew = ey1 - ey0, ex1 - ex0
    yy, xx = np.mgrid[0:eh, 0:ew].astype(np.float64)
    theta = math.radians(5.0)
    cx, cy = ew * 0.5, eh * 0.5
    dist = (xx - cx) * math.cos(theta) + (yy - cy) * math.sin(theta)
    lo_c = float(srgb_encode(0.18 * (2.0 ** -1.5))) * 255.0
    hi_c = float(srgb_encode(0.18 * (2.0 ** 1.5))) * 255.0
    # Sharp optical edge with 0.85px transition (realistic lens PSF) so MTF@0.25 cy/px resolves grain_softness vs clarity cleanly
    t = 0.5 * (1.0 + np.tanh(dist / 0.85))
    edge_patch = np.clip(np.round(lo_c + (hi_c - lo_c) * t), 0, 255).astype(np.uint8)
    plate[ey0:ey1, ex0:ex1] = edge_patch
    meta["edge_box"] = [ex0, ey0, ex1, ey1]
    meta["edge_angle_deg"] = 5.0

    # 4) Bottom-right (y=2920..4020, x=2800..5992): Specular Halation target
    #    Dark -4 EV background (~24 sRGB) with bright 255 circular disc (r=45px) at center
    hx0, hy0, hx1, hy1 = 2800, 2920, 5992, 4020
    hh, hw = hy1 - hy0, hx1 - hx0
    hyy, hxx = np.mgrid[0:hh, 0:hw].astype(np.float64)
    hcx, hcy = hw * 0.5, hh * 0.5
    hr = np.sqrt((hxx - hcx) ** 2 + (hyy - hcy) ** 2)
    bg_c = int(round(float(srgb_encode(0.18 * (2.0 ** -4.0))) * 255.0))
    hal_patch = np.full((hh, hw), bg_c, dtype=np.uint8)
    hal_patch[hr <= 45.0] = 255
    plate[hy0:hy1, hx0:hx1] = hal_patch
    meta["halation_box"] = [hx0, hy0, hx1, hy1]
    meta["halation_center"] = [int(hcx), int(hcy)]
    meta["halation_radius"] = 45.0

    rgb = np.repeat(plate[..., None], 3, axis=2)
    Image.fromarray(rgb, mode="RGB").save(out_path)
    return meta


# ---------------------------------------------------------------------------
# Axis Measurements from GPU Output
# ---------------------------------------------------------------------------


def compute_radial_nps(patch_f32: np.ndarray, scale_to_6k: float = 1.0) -> dict[str, Any]:
    """Compute 2D-FFT radial Wiener NPS, spectral centroid, and ClumpLo/Hi from flat patch(es)."""
    # Extract non-overlapping 256x256 tiles (or single tile if small)
    h, w = patch_f32.shape
    tile = 256 if min(h, w) >= 256 else min(h, w)
    win = np.outer(np.hanning(tile), np.hanning(tile))
    win_norm = float(np.sum(win ** 2))
    psd = np.zeros((tile, tile), dtype=np.float64)
    count = 0
    for y in range(0, h - tile + 1, tile):
        for x in range(0, w - tile + 1, tile):
            sub = patch_f32[y:y + tile, x:x + tile]
            sub = sub - float(np.mean(sub))
            F = np.fft.fftshift(np.fft.fft2(sub * win))
            psd += (np.abs(F) ** 2) / win_norm
            count += 1
    if count == 0:
        return {"px_per_cycle_6k": 0.0, "clump_lo_hi": 0.0, "radial_psd": [0.0] * 20}
    psd /= count

    cy, cx = tile // 2, tile // 2
    yy, xx = np.ogrid[:tile, :tile]
    f_native = np.sqrt((yy - cy) ** 2 + (xx - cx) ** 2) / tile  # cycles / native pixel
    f_6k = f_native / scale_to_6k

    valid = (f_native > 2.0 / tile) & (f_native <= 0.45)
    total_e = float(np.sum(psd[valid]))
    if total_e <= 1e-12:
        return {"px_per_cycle_6k": 0.0, "clump_lo_hi": 0.0, "radial_psd": [0.0] * 20}

    f_cent_native = float(np.sum(f_native[valid] * psd[valid]) / total_e)
    px_per_cycle_6k = (1.0 / max(f_cent_native, 1e-6)) * scale_to_6k

    lo_m = (f_6k >= 0.03) & (f_6k < 0.12)
    hi_m = (f_6k >= 0.12) & (f_6k < 0.30)
    lo_e = float(np.mean(psd[lo_m])) if np.any(lo_m) else 0.0
    hi_e = float(np.mean(psd[hi_m])) if np.any(hi_m) else 1e-9
    clump_lo_hi = lo_e / max(hi_e, 1e-9)

    bins = []
    for i in range(len(RADIAL_FREQ_EDGES) - 1):
        m = (f_6k >= RADIAL_FREQ_EDGES[i]) & (f_6k < RADIAL_FREQ_EDGES[i + 1])
        bins.append(float(np.mean(psd[m])) if np.any(m) else 0.0)
    b_arr = np.asarray(bins, dtype=np.float64)
    b_sum = float(np.sum(b_arr))
    b_norm = (b_arr / b_sum).tolist() if b_sum > 1e-12 else [0.0] * 20

    return {
        "px_per_cycle_6k": round(px_per_cycle_6k, 3),
        "clump_lo_hi": round(clump_lo_hi, 3),
        "radial_psd_norm": [round(v, 5) for v in b_norm],
    }


def measure_slanted_edge_mtf(edge_patch: np.ndarray, angle_deg: float = 5.0) -> dict[str, float]:
    """Measure ISO-style slanted-edge MTF50, MTF20, and overshoot/undershoot (Mackie halo %)."""
    # Crop interior away from borders to avoid guided-filter boundary effects
    p = edge_patch[150:-150, 400:-400].astype(np.float64)
    h, w = p.shape
    theta = math.radians(angle_deg)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    cx, cy = w * 0.5, h * 0.5
    dist = (xx - cx) * math.cos(theta) + (yy - cy) * math.sin(theta)

    # 4x oversampled ESF on [-24, +24] px around the edge
    step = 0.25
    edges = np.arange(-24.0, 24.0 + step, step)
    centers = 0.5 * (edges[:-1] + edges[1:])
    idx = np.floor((dist - edges[0]) / step).astype(np.int64)
    valid = (idx >= 0) & (idx < len(centers))
    sums = np.bincount(idx[valid], weights=p[valid], minlength=len(centers))
    cnts = np.bincount(idx[valid], minlength=len(centers))
    esf = sums / np.maximum(cnts, 1)

    lo_level = float(np.median(esf[:32]))
    hi_level = float(np.median(esf[-32:]))
    span = max(hi_level - lo_level, 1.0)

    overshoot_pct = max(0.0, (float(np.max(esf)) - hi_level) / span * 100.0)
    undershoot_pct = max(0.0, (lo_level - float(np.min(esf))) / span * 100.0)

    # LSF = finite difference of ESF, Hann-windowed around peak to suppress grain in flat tails
    lsf = np.diff(esf)
    peak_i = int(np.argmax(lsf))
    # Zero out far tails > 6 px (24 bins) away from edge so grain doesn't pollute MTF
    win = np.zeros_like(lsf)
    half_w = 24  # +-6 px
    i0, i1 = max(0, peak_i - half_w), min(len(lsf), peak_i + half_w)
    win[i0:i1] = np.hanning(i1 - i0)
    lsf_w = lsf * win
    mtf_raw = np.abs(np.fft.rfft(lsf_w, n=512))
    mtf = mtf_raw / max(float(mtf_raw[0]), 1e-9)
    # Frequency axis in cycles per native pixel (sampling rate = 4 samples/px -> Nyquist = 2.0)
    freqs = np.fft.rfftfreq(512, d=step)

    def find_mtf_freq(thresh: float) -> float:
        for j in range(1, len(mtf)):
            if mtf[j] <= thresh:
                f0, f1 = freqs[j - 1], freqs[j]
                m0, m1 = mtf[j - 1], mtf[j]
                return float(f0 + (thresh - m0) / min(m1 - m0, -1e-9) * (f1 - f0))
        return 0.5

    mtf_at_0125 = float(np.interp(0.125, freqs, mtf))
    mtf_at_025 = float(np.interp(0.25, freqs, mtf))

    return {
        "mtf50_cy_px": round(min(find_mtf_freq(0.50), 0.5), 4),
        "mtf_at_0125": round(mtf_at_0125, 3),
        "mtf_at_025": round(mtf_at_025, 3),
        "overshoot_pct": round(overshoot_pct, 2),
        "undershoot_pct": round(undershoot_pct, 2),
        "edge_span_255": round(span, 1),
    }


def measure_halation_bloom(hal_patch: np.ndarray, center: list[int], radius: float) -> dict[str, float]:
    """Measure radial specular highlight bloom profile around bright disc on dark field."""
    p = hal_patch.astype(np.float64)
    h, w = p.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    rr = np.sqrt((xx - center[0]) ** 2 + (yy - center[1]) ** 2)

    # Dark floor far from disc (r in 360..460 px)
    floor_mask = (rr >= 360.0) & (rr < 460.0)
    bg_floor = float(np.median(p[floor_mask]))

    # Radial profile outside disc edge (r = 48..320 px, 4px bins)
    r_bins = np.arange(48.0, 324.0, 4.0)
    prof = []
    for r0 in r_bins:
        m = (rr >= r0) & (rr < r0 + 4.0)
        prof.append(max(0.0, float(np.mean(p[m])) - bg_floor))
    prof_arr = np.asarray(prof, dtype=np.float64)
    peak_delta = float(prof_arr[0]) if len(prof_arr) else 0.0
    bloom_energy = float(np.sum(prof_arr) * 4.0)  # integrated delta * px

    half_rad = 0.0
    if peak_delta > 0.5:
        for i, val in enumerate(prof_arr):
            if val <= peak_delta * 0.5:
                half_rad = float(r_bins[i] - radius)
                break

    return {
        "bg_floor_255": round(bg_floor, 2),
        "bloom_near_delta_255": round(peak_delta, 2),
        "bloom_half_radius_px": round(half_rad, 1),
        "bloom_energy": round(bloom_energy, 1),
    }


def analyze_plate_output(
    out_rgb: np.ndarray,
    plate_meta: dict[str, Any],
    jones_target: np.ndarray | None,
) -> dict[str, Any]:
    """Extract Axes 1-5 + neutrality check from one exported 6192x4128 calibration plate."""
    gray = out_rgb[..., 0] if out_rgb.ndim == 3 else out_rgb
    max_chroma = 0.0
    if out_rgb.ndim == 3:
        # Neutrality check (max |R-G|, |G-B|) on Zone V patch
        z5_box = plate_meta["zone_boxes"][3]["box"]
        sub_rgb = out_rgb[z5_box[1]:z5_box[3]:8, z5_box[0]:z5_box[2]:8].astype(np.float32)
        max_chroma = float(np.max(np.abs(sub_rgb[..., 0] - sub_rgb[..., 1])) + np.max(np.abs(sub_rgb[..., 1] - sub_rgb[..., 2])))

    # Axis 1: Closed-loop GPU sensitometric step wedge
    measured_srgb = []
    for sb in plate_meta["step_boxes"]:
        x0, y0, x1, y1 = sb["box"]
        measured_srgb.append(float(np.mean(gray[y0:y1, x0:x1])))
    meas_arr = np.asarray(measured_srgb, dtype=np.float64)

    # Indices in STEP_EVS: -3.0=4 (Z2), -2.0=6 (Z3), 0.0=10 (Z5), +2.0=14 (Z7), +2.47=15 (Z7.5)
    zones = {
        "Z2_m3ev": round(float(meas_arr[4]), 1),
        "Z3_m2ev": round(float(meas_arr[6]), 1),
        "Z4_m1ev": round(float(meas_arr[8]), 1),
        "Z5_0ev":  round(float(meas_arr[10]), 1),
        "Z6_p1ev": round(float(meas_arr[12]), 1),
        "Z7_p2ev": round(float(meas_arr[14]), 1),
        "Z75_p247ev": round(float(meas_arr[15]), 1),
    }
    mid_slope_srgb_per_ev = (meas_arr[12] - meas_arr[8]) / 2.0  # -1 EV .. +1 EV
    full_slope_z3_z7 = (meas_arr[14] - meas_arr[6]) / 4.0       # -2 EV .. +2 EV

    sens_err = {}
    if jones_target is not None:
        # Evaluate RMS error across -3.5 EV .. +2.0 EV (indices 3..14, core photographic range)
        diff = meas_arr[3:15] - jones_target[3:15]
        sens_err = {
            "jones_rms_255": round(float(np.sqrt(np.mean(diff ** 2))), 2),
            "jones_max_abs_255": round(float(np.max(np.abs(diff))), 2),
            "jones_z3_delta": round(float(meas_arr[6] - jones_target[6]), 1),
            "jones_z5_delta": round(float(meas_arr[10] - jones_target[10]), 1),
            "jones_z7_delta": round(float(meas_arr[14] - jones_target[14]), 1),
        }

    # Axis 2 & 3: Multi-zone grain envelope + Zone V radial Wiener NPS
    zone_rms: dict[str, float] = {}
    zone_means: dict[str, float] = {}
    nps_z5: dict[str, Any] = {}
    for zb in plate_meta["zone_boxes"]:
        x0, y0, x1, y1 = zb["box"]
        patch = gray[y0:y1, x0:x1].astype(np.float32)
        zone_means[zb["zone"]] = round(float(np.mean(patch)), 1)
        zone_rms[zb["zone"]] = round(float(np.std(patch)), 2)
        if zb["zone"] == "Z5":
            nps_z5 = compute_radial_nps(patch, scale_to_6k=1.0)

    z5_rms = max(zone_rms["Z5"], 1e-6)
    grain_ratios = {
        "z3_to_z5": round(zone_rms["Z3"] / z5_rms, 3),
        "z7_to_z5": round(zone_rms["Z7"] / z5_rms, 3),
    }

    # Axis 4: Slanted-edge MTF50 + Mackie halo
    ex0, ey0, ex1, ey1 = plate_meta["edge_box"]
    acutance = measure_slanted_edge_mtf(gray[ey0:ey1, ex0:ex1], plate_meta["edge_angle_deg"])

    # Axis 5: Halation bloom
    hx0, hy0, hx1, hy1 = plate_meta["halation_box"]
    halation = measure_halation_bloom(
        gray[hy0:hy1, hx0:hx1],
        plate_meta["halation_center"],
        plate_meta["halation_radius"],
    )

    return {
        "axis1_sensitometry": {
            "step_evs": STEP_EVS.tolist(),
            "gpu_srgb": [round(float(v), 2) for v in meas_arr],
            "zones": zones,
            "mid_slope_srgb_ev": round(float(mid_slope_srgb_per_ev), 2),
            "z3_z7_slope_srgb_ev": round(float(full_slope_z3_z7), 2),
            **sens_err,
        },
        "axis2_grain_envelope": {
            "zone_means_255": zone_means,
            "zone_rms_255": zone_rms,
            "ratios": grain_ratios,
        },
        "axis3_wiener_nps": nps_z5,
        "axis4_acutance_mtf": acutance,
        "axis5_halation": halation,
        "axis6_neutral_max_rgb_diff": round(max_chroma, 2),
    }


# ---------------------------------------------------------------------------
# High-Res Real 35mm Scan Reference Analysis
# ---------------------------------------------------------------------------


def measure_highres_scan_reference(scan_path: Path) -> dict[str, Any]:
    """Measure real 35mm high-res scan smooth-patch grain envelope and 6K-normalized radial Wiener NPS."""
    with Image.open(scan_path) as im:
        arr = np.asarray(im.convert("L"), dtype=np.float32)
    h, w = arr.shape
    scale_to_6k = 6192.0 / float(max(h, w))

    patch_sz = 128
    y0, y1 = int(h * 0.05), int(h * 0.95) - patch_sz
    x0, x1 = int(w * 0.05), int(w * 0.95) - patch_sz

    sh_v, mid_v, hi_v = [], [], []
    mid_patches = []
    for y in range(y0, y1, patch_sz):
        for x in range(x0, x1, patch_sz):
            p = arr[y:y + patch_sz, x:x + patch_sz]
            lp = uniform_filter(p, size=15)
            lp_std = float(np.std(lp[8:-8, 8:-8]))
            if lp_std > 4.0:
                continue
            hp = p[8:-8, 8:-8] - lp[8:-8, 8:-8]
            ml = float(np.mean(p[8:-8, 8:-8]))
            rms = float(np.std(hp))
            if 25 <= ml < 75:
                sh_v.append(rms)
            elif 75 <= ml < 180:
                mid_v.append(rms)
                mid_patches.append((lp_std, hp))
            elif 180 <= ml < 235:
                hi_v.append(rms)

    mid_patches.sort(key=lambda t: t[0])
    use = [hp for _, hp in mid_patches[:30]]
    nps = {"px_per_cycle_6k": 0.0, "clump_lo_hi": 0.0, "radial_psd_norm": [0.0] * 20}
    if use:
        n = use[0].shape[0]
        win = np.outer(np.hanning(n), np.hanning(n))
        win_norm = float(np.sum(win ** 2))
        psd = np.zeros((n, n), dtype=np.float64)
        for hp in use:
            F = np.fft.fftshift(np.fft.fft2((hp - float(hp.mean())) * win))
            psd += (np.abs(F) ** 2) / win_norm
        psd /= len(use)
        cy, cx = n // 2, n // 2
        yy, xx = np.ogrid[:n, :n]
        f_native = np.sqrt((yy - cy) ** 2 + (xx - cx) ** 2) / n
        f_6k = f_native / scale_to_6k
        valid = (f_native > 2.0 / n) & (f_native <= 0.45)
        f_cent = float(np.sum(f_native[valid] * psd[valid]) / max(float(np.sum(psd[valid])), 1e-12))
        lo_m = (f_6k >= 0.03) & (f_6k < 0.12)
        hi_m = (f_6k >= 0.12) & (f_6k < 0.30)
        clump = float(np.mean(psd[lo_m])) / max(float(np.mean(psd[hi_m])), 1e-9)
        bins = []
        for i in range(len(RADIAL_FREQ_EDGES) - 1):
            m = (f_6k >= RADIAL_FREQ_EDGES[i]) & (f_6k < RADIAL_FREQ_EDGES[i + 1])
            bins.append(float(np.mean(psd[m])) if np.any(m) else 0.0)
        b_arr = np.asarray(bins, dtype=np.float64)
        b_norm = (b_arr / max(float(np.sum(b_arr)), 1e-12)).tolist()
        nps = {
            "px_per_cycle_6k": round((1.0 / max(f_cent, 1e-6)) * scale_to_6k, 3),
            "clump_lo_hi": round(clump, 3),
            "radial_psd_norm": [round(v, 5) for v in b_norm],
        }

    return {
        "file": scan_path.name,
        "dims": [w, h],
        "scale_to_6k": round(scale_to_6k, 3),
        "rms_sh": round(float(np.median(sh_v)), 2) if sh_v else None,
        "rms_mid": round(float(np.median(mid_v)), 2) if mid_v else None,
        "rms_hi": round(float(np.median(hi_v)), 2) if hi_v else None,
        "nps": nps,
    }


# ---------------------------------------------------------------------------
# RapidRAW v1.7.2 Headless GPU Runner (GUI-matched baselineExposure=true)
# ---------------------------------------------------------------------------


class RapidRawRunner:
    def __init__(self, binary: str = "rapidraw") -> None:
        resolved = shutil.which(binary)
        if not resolved:
            raise FileNotFoundError(f"RapidRAW binary not found: {binary}")
        self.binary = resolved
        m = re.search(r"rapidraw-([0-9]+\.[0-9]+\.[0-9]+)", str(Path(resolved).resolve()))
        self.version = f"rapidraw-{m.group(1)}" if m else "rapidraw"
        self.gpu_adapter = "unknown"
        self._tmp = Path(tempfile.mkdtemp(prefix="rr-bench6-"))

    def close(self) -> None:
        shutil.rmtree(self._tmp, ignore_errors=True)

    def run_export(self, input_path: Path, adjustments: dict[str, Any], tag: str) -> Path:
        out_dir = self._tmp / f"out_{tag}"
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        adj_file = self._tmp / f"adj_{tag}.json"
        adj_file.write_text(json.dumps(adjustments))
        proc = subprocess.run(
            [
                self.binary,
                "export",
                str(input_path),
                "--output",
                str(out_dir),
                "--format",
                "tiff",
                "--tiff-bit-depth",
                "8",
                "--adjustments",
                str(adj_file),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        if self.gpu_adapter == "unknown":
            combined = (proc.stdout or "") + "\n" + (proc.stderr or "")
            m = re.search(r"Using GPU adapter:\s*(.+)", combined)
            if m:
                self.gpu_adapter = m.group(1).strip()
        return out_dir


# ---------------------------------------------------------------------------
# Visual Comparison Sheet Builder (Lanczos full-frame + true 1:1 native crops)
# ---------------------------------------------------------------------------


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in (
        "/run/current-system/sw/share/X11/fonts/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def render_visual_comparison(
    slug: str,
    name: str,
    scene_arrays: dict[str, np.ndarray],
    metrics: dict[str, Any],
    out_path: Path,
    scan_paths: list[Path] | None = None,
) -> None:
    """Render a high-clarity visual audit plate:
      Row 1: 4 real GR4M scenes (Lanczos-resized, never aliased) with p5/p50/p95 & clip stats.
      Row 2: True 1:1 native 6K pixel crops (Portrait eye/skin, Street louvers, Night ISO 12800)
             side-by-side with frame-scale-matched real 35mm high-res scan crop (if available).
    """
    font_lg = _load_font(20)
    font_md = _load_font(14)
    font_sm = _load_font(12)

    tile_w, tile_h = 460, 308
    pad = 16
    hdr_h = 72
    row_lbl_h = 26
    cols = 4
    W = pad + cols * (tile_w + pad)
    H = hdr_h + 2 * (row_lbl_h + tile_h + 36) + pad

    canvas = Image.new("RGB", (W, H), (18, 18, 20))
    draw = ImageDraw.Draw(canvas)

    a1 = metrics["axis1_sensitometry"]
    a2 = metrics["axis2_grain_envelope"]
    a3 = metrics["axis3_wiener_nps"]
    a4 = metrics["axis4_acutance_mtf"]
    a5 = metrics["axis5_halation"]

    draw.text((pad, 12), f"{name} ({slug}) -- RapidRAW v1.7.2 GPU (BaselineExposure=True)", fill=(240, 240, 240), font=font_lg)
    sub = (
        f"Zones: Z3={a1['zones']['Z3_m2ev']} Z5={a1['zones']['Z5_0ev']} Z7={a1['zones']['Z7_p2ev']} "
        f"Slope={a1['mid_slope_srgb_ev']}/EV | "
        f"Grain Z3/Z5/Z7={a2['zone_rms_255']['Z3']}/{a2['zone_rms_255']['Z5']}/{a2['zone_rms_255']['Z7']} "
        f"Clump={a3['clump_lo_hi']} px/cyc={a3['px_per_cycle_6k']} | "
        f"MTF50={a4['mtf50_cy_px']} MTF@.25={a4['mtf_at_025']} Halo={a4['overshoot_pct']}% | Bloom={a5['bloom_energy']}"
    )
    draw.text((pad, 42), sub, fill=(170, 205, 230), font=font_sm)

    # Row 1: 4 full-frame scenes (Portrait, Desert, Street, Studio) with Lanczos
    y1 = hdr_h
    draw.text((pad, y1), "ROW 1 -- Full-Frame GR IV Monochrome DNGs (Lanczos downsample, GUI-matched BaselineExposure=True)", fill=(210, 210, 210), font=font_md)
    row1_keys = ["portrait", "desert", "street", "studio"]
    for i, sk in enumerate(row1_keys):
        x = pad + i * (tile_w + pad)
        y = y1 + row_lbl_h
        arr = scene_arrays[sk]
        im = Image.fromarray(arr, mode="L").resize((tile_w, tile_h), Image.Resampling.LANCZOS).convert("RGB")
        canvas.paste(im, (x, y))
        st = metrics.get("scenes", {}).get(sk, {})
        cap = f"{sk}: p5={st.get('p5',0):.0f} p50={st.get('p50',0):.0f} p95={st.get('p95',0):.0f} blk={st.get('pct_black',0):.1f}% wht={st.get('pct_white',0):.1f}%"
        draw.text((x, y + tile_h + 6), cap, fill=(195, 195, 195), font=font_sm)

    # Row 2: True 1:1 native 6K pixel crops (460x308 native pixels!)
    y2 = y1 + row_lbl_h + tile_h + 36
    draw.text((pad, y2), "ROW 2 -- True 1:1 Native 6K Crops (460x308 native px) + Frame-Scale-Matched Real 35mm Scan", fill=(210, 210, 210), font=font_md)

    def crop_1to1(arr: np.ndarray, cy_f: float, cx_f: float) -> Image.Image:
        hh, ww = arr.shape[:2]
        cy, cx = int(hh * cy_f), int(ww * cx_f)
        yy0 = max(0, min(hh - tile_h, cy - tile_h // 2))
        xx0 = max(0, min(ww - tile_w, cx - tile_w // 2))
        return Image.fromarray(arr[yy0:yy0 + tile_h, xx0:xx0 + tile_w], mode="L").convert("RGB")

    crops = [
        ("Portrait 1:1 (face/glasses)", crop_1to1(scene_arrays["portrait"], 0.56, 0.44)),
        ("Street 1:1 (acutance/louvers)", crop_1to1(scene_arrays["street"], 0.50, 0.50)),
        ("Studio 1:1 (man/window DR)", crop_1to1(scene_arrays["studio"], 0.44, 0.72)),
    ]
    if scan_paths:
        sp = scan_paths[0]
        with Image.open(sp) as sim:
            s_arr = np.asarray(sim.convert("L"), dtype=np.uint8)
        # Scale scan to exact 6192px long-edge match so grain size is 1:1 comparable!
        scale = 6192.0 / float(max(s_arr.shape))
        sw = int(round(s_arr.shape[1] * scale))
        sh = int(round(s_arr.shape[0] * scale))
        s_6k = np.asarray(Image.fromarray(s_arr, mode="L").resize((sw, sh), Image.Resampling.BICUBIC))
        crops.append((f"Real 35mm ({sp.name}, @6K)", crop_1to1(s_6k, 0.45, 0.50)))
    else:
        crops.append(("Night ISO 12800 1:1", crop_1to1(scene_arrays["night"], 0.50, 0.50)))

    for i, (label, cim) in enumerate(crops):
        x = pad + i * (tile_w + pad)
        y = y2 + row_lbl_h
        canvas.paste(cim, (x, y))
        draw.text((x, y + tile_h + 6), label, fill=(220, 200, 160) if "Real 35mm" in label else (195, 195, 195), font=font_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, optimize=True)


# ---------------------------------------------------------------------------
# Axis 6: Darkroom Toner OKLab Verification
# ---------------------------------------------------------------------------


def benchmark_toners(runner: RapidRawRunner) -> dict[str, Any]:
    ramp_path = runner._tmp / "toning_ramp.png"
    ramp_x = np.linspace(0, 255, 1024, dtype=np.uint8)
    ramp_rgb = np.repeat(np.tile(ramp_x[None, :], (64, 1))[..., None], 3, axis=2)
    Image.fromarray(ramp_rgb, mode="RGB").save(ramp_path)

    results: dict[str, Any] = {}
    for t in film_catalog.DARKROOM_TONERS:
        adj = {
            "toneMapper": "basic",
            "monochromeEnabled": True,
            "monochromeToning": dict(t["toning"]),
        }
        out_dir = runner.run_export(ramp_path, adj, f"toner_{t['slug']}")
        out = np.asarray(Image.open(out_dir / "toning_ramp_edited.tiff"), dtype=np.uint8)
        row = out[32, :, :]  # (1024, 3)
        L, a, b = srgb_to_oklab(row)
        samples = {}
        for pct in (15, 30, 50, 70, 85):
            idx = int(round(pct / 100.0 * 1023))
            C = float(math.hypot(a[idx], b[idx]))
            hue = float((math.degrees(math.atan2(b[idx], a[idx])) + 360.0) % 360.0)
            samples[f"L{pct}"] = {
                "rgb": [int(row[idx, 0]), int(row[idx, 1]), int(row[idx, 2])],
                "oklab_L": round(float(L[idx]), 4),
                "oklab_a": round(float(a[idx]), 4),
                "oklab_b": round(float(b[idx]), 4),
                "chroma": round(C, 4),
                "hue_deg": round(hue, 1),
            }
        results[t["slug"]] = {"name": t["name"], "trajectory": samples}
    return results


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------


def main() -> None:
    ap = argparse.ArgumentParser(description="6-Axis Classical B&W Film Benchmark on RapidRAW v1.7.2 GPU")
    ap.add_argument("--films", nargs="*", default=None, help="Film slugs (or prefixes like 01 02 10); default = all 22")
    ap.add_argument("--with-scenes", action="store_true", help="Also run 5 real GR4M DNG scenes per film (BaselineExposure=True)")
    ap.add_argument("--with-toners", action="store_true", help="Also benchmark Axis 6 OKLab trajectories for all 6 toners")
    ap.add_argument("--visual-dir", type=Path, default=None, help="Directory to write 1:1 visual audit sheets (implies --with-scenes)")
    ap.add_argument("--out-json", type=Path, default=None, help="Write complete structured telemetry JSON to path")
    args = ap.parse_args()

    if args.visual_dir is not None:
        args.with_scenes = True

    # Resolve target film list
    if args.films:
        selected = []
        for token in args.films:
            matches = [f for f in film_catalog.FILMS if f["slug"] == token or f["slug"].startswith(token)]
            for m in matches:
                if m not in selected:
                    selected.append(m)
        if not selected:
            raise SystemExit(f"No matching films for: {args.films}")
    else:
        selected = list(film_catalog.FILMS)

    t0 = time.time()
    runner = RapidRawRunner()
    try:
        plate_path = runner._tmp / "calib_plate_6192x4128.png"
        plate_meta = build_calibration_plate(plate_path)
        jones_targets = load_jones_targets(STEP_EVS)

        # Measure real 35mm high-res scan references
        real_scan_refs: dict[str, list[dict[str, Any]]] = {}
        for slug, paths in HIGHRES_SCANS.items():
            real_scan_refs[slug] = [measure_highres_scan_reference(p) for p in paths if p.exists()]

        # Stage real DNG batch if requested
        dng_dir = None
        if args.with_scenes:
            dng_dir = runner._tmp / "dng_batch"
            dng_dir.mkdir(parents=True, exist_ok=True)
            for _, _, fn in BENCH_SCENES:
                (dng_dir / fn).symlink_to((DPREVIEW_DIR / fn).resolve())

        # Baseline Neutral AgX (toneMapper=agx, baselineExposure=True)
        neutral_adj = {"toneMapper": "agx", "monochromeEnabled": True, "baselineExposure": True}
        od = runner.run_export(plate_path, neutral_adj, "neutral_plate")
        neutral_plate = np.asarray(Image.open(od / "calib_plate_6192x4128_edited.tiff"), dtype=np.uint8)
        neutral_metrics = analyze_plate_output(neutral_plate, plate_meta, None)

        default_micro_ref: dict[str, float] = {}
        if args.with_scenes and dng_dir is not None:
            od_s = runner.run_export(dng_dir, neutral_adj, "neutral_scenes")
            neutral_metrics["scenes"] = {}
            for sk, _, fn in BENCH_SCENES:
                arr = np.asarray(Image.open(od_s / f"{Path(fn).stem}_edited.tiff"), dtype=np.uint8)[..., 0]
                neutral_metrics["scenes"][sk] = fast_u8_stats(arr)
                if sk in ("portrait", "street"):
                    # Band-pass mid-frequency local contrast reference
                    sub = arr[1000:2600, 2000:3600].astype(np.float32)
                    bp = uniform_filter(sub, size=3) - uniform_filter(sub, size=25)
                    default_micro_ref[sk] = float(np.std(bp))

        print(f"Engine: {runner.version} | GPU: {runner.gpu_adapter} | BaselineExposure=True (GUI-matched)")
        print(
            "Default AgX: Z3={Z3_m2ev} Z5={Z5_0ev} Z7={Z7_p2ev} Slope={sl}/EV | MTF50={m50} Halo={hl}%".format(
                **neutral_metrics["axis1_sensitometry"]["zones"],
                sl=neutral_metrics["axis1_sensitometry"]["mid_slope_srgb_ev"],
                m50=neutral_metrics["axis4_acutance_mtf"]["mtf50_cy_px"],
                hl=neutral_metrics["axis4_acutance_mtf"]["overshoot_pct"],
            )
        )
        print()
        hdr = (
            f"{'Slug':30s} | {'Z3':>4s} {'Z5':>5s} {'Z7':>5s} {'Slp':>4s} {'JnRMS':>5s} | "
            f"{'gZ3':>4s} {'gZ5':>5s} {'gZ7':>4s} {'Clmp':>4s} {'px/c':>4s} | "
            f"{'MTF25':>5s} {'Halo':>4s} | {'Blm':>5s}"
        )
        if args.with_scenes:
            hdr += f" | {'PIQR':>4s} {'PBlk':>4s} {'SWht':>4s} {'uCon':>4s}"
        print(hdr)
        print("-" * len(hdr))

        film_results: dict[str, Any] = {}
        for f in selected:
            slug = f["slug"]
            preset = build_presets.build_preset(f)
            adj = dict(preset["adjustments"])
            # Match live RapidRAW GUI behavior on GR4M DNGs without altering preset files
            adj["baselineExposure"] = True

            od_p = runner.run_export(plate_path, adj, f"plate_{slug}")
            out_p = np.asarray(Image.open(od_p / "calib_plate_6192x4128_edited.tiff"), dtype=np.uint8)
            m = analyze_plate_output(out_p, plate_meta, jones_targets.get(slug))

            # Compare Wiener NPS against high-res real 35mm scans if available
            if slug in real_scan_refs and real_scan_refs[slug]:
                sim_psd = np.asarray(m["axis3_wiener_nps"]["radial_psd_norm"], dtype=np.float64)
                scan_cmps = []
                for ref in real_scan_refs[slug]:
                    ref_psd = np.asarray(ref["nps"]["radial_psd_norm"], dtype=np.float64)
                    l2 = float(np.sqrt(np.mean((sim_psd - ref_psd) ** 2)))
                    scan_cmps.append({
                        "scan": ref["file"],
                        "scan_mid_rms": ref["rms_mid"],
                        "sim_z5_rms": m["axis2_grain_envelope"]["zone_rms_255"]["Z5"],
                        "scan_clump": ref["nps"]["clump_lo_hi"],
                        "sim_clump": m["axis3_wiener_nps"]["clump_lo_hi"],
                        "scan_px_cyc": ref["nps"]["px_per_cycle_6k"],
                        "sim_px_cyc": m["axis3_wiener_nps"]["px_per_cycle_6k"],
                        "psd_rmse": round(l2, 5),
                    })
                m["real_scan_comparison"] = scan_cmps

            scene_arrays: dict[str, np.ndarray] = {}
            micro_gain = 1.0
            if args.with_scenes and dng_dir is not None:
                od_s = runner.run_export(dng_dir, adj, f"scenes_{slug}")
                m["scenes"] = {}
                gains = []
                for sk, _, fn in BENCH_SCENES:
                    arr = np.asarray(Image.open(od_s / f"{Path(fn).stem}_edited.tiff"), dtype=np.uint8)[..., 0]
                    scene_arrays[sk] = arr
                    m["scenes"][sk] = fast_u8_stats(arr)
                    if sk in default_micro_ref:
                        sub = arr[1000:2600, 2000:3600].astype(np.float32)
                        bp = uniform_filter(sub, size=3) - uniform_filter(sub, size=25)
                        gains.append(float(np.std(bp)) / max(default_micro_ref[sk], 1e-6))
                micro_gain = float(np.mean(gains)) if gains else 1.0
                m["axis4_acutance_mtf"]["real_scene_micro_contrast_gain"] = round(micro_gain, 3)

                if args.visual_dir is not None:
                    render_visual_comparison(
                        slug,
                        f["name"],
                        scene_arrays,
                        m,
                        args.visual_dir / f"{slug}_audit.png",
                        HIGHRES_SCANS.get(slug),
                    )

            film_results[slug] = m
            a1 = m["axis1_sensitometry"]
            a2 = m["axis2_grain_envelope"]["zone_rms_255"]
            a3 = m["axis3_wiener_nps"]
            a4 = m["axis4_acutance_mtf"]
            a5 = m["axis5_halation"]
            jn = a1.get("jones_rms_255", float("nan"))
            row = (
                f"{slug:30s} | {a1['zones']['Z3_m2ev']:4.0f} {a1['zones']['Z5_0ev']:5.1f} {a1['zones']['Z7_p2ev']:5.1f} "
                f"{a1['mid_slope_srgb_ev']:4.1f} {jn:5.1f} | "
                f"{a2['Z3']:4.1f} {a2['Z5']:5.2f} {a2['Z7']:4.1f} {a3['clump_lo_hi']:4.2f} {a3['px_per_cycle_6k']:4.2f} | "
                f"{a4['mtf_at_025']:5.3f} {a4['overshoot_pct']:4.1f} | {a5['bloom_energy']:5.0f}"
            )
            if args.with_scenes:
                ps = m["scenes"]["portrait"]
                ss = m["scenes"]["studio"]
                row += f" | {ps['iqr']:4.0f} {ps['pct_black']:4.1f} {ss['pct_white']:4.1f} {micro_gain:4.2f}"
            print(row)

        toner_results = benchmark_toners(runner) if args.with_toners else {}
        if toner_results:
            print("\n=== Axis 6: Darkroom Toners (OKLab Trajectory) ===")
            for tslug, td in toner_results.items():
                tr = td["trajectory"]
                print(
                    f"  {tslug:32s} | L30: C={tr['L30']['chroma']:.4f} h={tr['L30']['hue_deg']:5.1f}° "
                    f"| L50: C={tr['L50']['chroma']:.4f} h={tr['L50']['hue_deg']:5.1f}° "
                    f"| L70: C={tr['L70']['chroma']:.4f} h={tr['L70']['hue_deg']:5.1f}°"
                )

        if args.out_json is not None:
            payload = {
                "engine": {
                    "version": runner.version,
                    "gpu_adapter": runner.gpu_adapter,
                    "baseline_exposure_applied": True,
                },
                "default_agx": neutral_metrics,
                "real_scan_references": real_scan_refs,
                "films": film_results,
                "toners": toner_results,
            }
            args.out_json.parent.mkdir(parents=True, exist_ok=True)
            args.out_json.write_text(json.dumps(payload, indent=2))
            print(f"\nSaved telemetry -> {args.out_json}")

        print(f"\nCompleted in {time.time() - t0:.1f}s")
    finally:
        runner.close()


if __name__ == "__main__":
    main()
