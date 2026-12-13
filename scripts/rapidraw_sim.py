#!/usr/bin/env python3
"""
Faithful Python/NumPy implementation of RapidRAW v1.7.2's GPU shader pipeline
(src-tauri/src/shaders/shader.wgsl + render/agx.rs + uniforms.rs + raw_processing.rs)
for monochrome LinearRaw DNGs (specifically Ricoh GR IV Monochrome).
"""

import json
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, uniform_filter

from film_physics import agx_tonemap_linear, linear_to_srgb

# Exact RapidRAW v1.7.0 scaling constants (from uniforms.rs)
SCALES = {
    "exposure": 0.8,
    "brightness": 0.8,
    "contrast": 100.0,
    "highlights": 120.0,
    "shadows": 120.0,
    "whites": 40.0,
    "blacks": 40.0,
    "sharpness": 50.0,
    "sharpnessThreshold": 100.0,
    "clarity": 125.0,
    "dehaze": 100.0,
    "structure": 125.0,
    "grainAmount": 250.0,
    "grainSize": 60.0,
    "grainRoughness": 100.0,
    "glowAmount": 100.0,
    "halationAmount": 100.0,
    "vignetteAmount": 100.0,
    "vignetteMidpoint": 100.0,
    "vignetteRoundness": 100.0,
    "vignetteFeather": 100.0,
    "monochromeToningSaturation": 800.0,
}


def _hsv_hue_to_linear_srgb(hue_deg: float) -> np.ndarray:
    """Exact RapidRAW hue_to_linear_srgb() from src-tauri/src/render/color_space.rs."""
    h = (float(hue_deg) % 360.0) / 60.0
    c = 1.0
    x = 1.0 - abs((h % 2.0) - 1.0)
    if h < 1.0:
        r, g, b = c, x, 0.0
    elif h < 2.0:
        r, g, b = x, c, 0.0
    elif h < 3.0:
        r, g, b = 0.0, c, x
    elif h < 4.0:
        r, g, b = 0.0, x, c
    elif h < 5.0:
        r, g, b = x, 0.0, c
    else:
        r, g, b = c, 0.0, x

    def srgb_dec(v: float) -> float:
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    return np.array([srgb_dec(r), srgb_dec(g), srgb_dec(b)], dtype=np.float64)


def _oklab_hue_direction(hue_deg: float) -> tuple[float, float]:
    """Exact RapidRAW oklab_hue_direction() from src-tauri/src/render/color_space.rs."""
    r, g, b = _hsv_hue_to_linear_srgb(hue_deg)
    l = math.copysign(abs(0.41222147 * r + 0.53633255 * g + 0.051445995 * b) ** (1.0 / 3.0), 1.0)
    m = math.copysign(abs(0.2119035 * r + 0.6806995 * g + 0.10739696 * b) ** (1.0 / 3.0), 1.0)
    s = math.copysign(abs(0.08830246 * r + 0.28171885 * g + 0.6299787 * b) ** (1.0 / 3.0), 1.0)
    a = 1.9779985 * l - 2.4285922 * m + 0.4505937 * s
    b_val = 0.025904037 * l + 0.78277177 * m - 0.80867577 * s
    norm = math.hypot(a, b_val)
    if norm < 1e-9:
        return (0.0, 0.0)
    return (a / norm, b_val / norm)


def apply_monochrome_toning(srgb_gray: np.ndarray, toning: dict) -> np.ndarray:
    """Exact RapidRAW v1.7.0 OKLab apply_monochrome_toning() from shader.wgsl + uniforms.rs.

    Takes 2D sRGB grayscale array in [0, 1] and returns (H, W, 3) sRGB float32 array in [0, 1].
    """
    sh_sat = float(np.clip(toning.get("shadowSaturation", 0.0), 0.0, 100.0))
    hl_sat = float(np.clip(toning.get("highlightSaturation", 0.0), 0.0, 100.0))
    if sh_sat <= 1e-6 and hl_sat <= 1e-6:
        return np.stack([srgb_gray, srgb_gray, srgb_gray], axis=-1).astype(np.float32)

    sh_dir = _oklab_hue_direction(float(toning.get("shadowHue", 220.0)))
    hl_dir = _oklab_hue_direction(float(toning.get("highlightHue", 40.0)))
    scale = SCALES["monochromeToningSaturation"]
    sh_a, sh_b = sh_dir[0] * (sh_sat / scale), sh_dir[1] * (sh_sat / scale)
    hl_a, hl_b = hl_dir[0] * (hl_sat / scale), hl_dir[1] * (hl_sat / scale)
    balance = float(np.clip(toning.get("balance", 0.0), -100.0, 100.0)) / 100.0

    # srgb_to_linear on gray
    g = np.clip(srgb_gray.astype(np.float64), 0.0, 1.0)
    lin = np.where(g <= 0.04045, g / 12.92, np.power((g + 0.055) / 1.055, 2.4))
    L = np.cbrt(np.maximum(lin, 0.0))

    hl_w = smoothstep(0.2, 0.8, L + 0.4 * balance)
    envelope = smoothstep(0.0, 0.3, L) * (1.0 - 0.6 * smoothstep(0.8, 1.0, L))
    a = (sh_a * (1.0 - hl_w) + hl_a * hl_w) * envelope
    b = (sh_b * (1.0 - hl_w) + hl_b * hl_w) * envelope

    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b

    l3 = l_ * l_ * l_
    m3 = m_ * m_ * m_
    s3 = s_ * s_ * s_

    # Standard Bjorn Ottosson OKLab LMS -> linear sRGB matrix (matches RapidRAW WORKING_TO_SRGB * OKLAB_LMS_TO_WORKING)
    r_lin = np.clip(+4.0767416621 * l3 - 3.3077115913 * m3 + 0.2309699292 * s3, 0.0, 1.0)
    g_lin = np.clip(-1.2684380046 * l3 + 2.6097574011 * m3 - 0.3413193965 * s3, 0.0, 1.0)
    b_lin = np.clip(-0.0041960863 * l3 - 0.7034186147 * m3 + 1.7076147010 * s3, 0.0, 1.0)

    rgb = np.stack([linear_to_srgb(r_lin), linear_to_srgb(g_lin), linear_to_srgb(b_lin)], axis=-1)
    return np.clip(rgb, 0.0, 1.0).astype(np.float32)

# GR IV Monochrome DNG metadata (measured via exiftool / unprocessed_raw)
GR4M_BLACK = 128.0
GR4M_WHITE = 16255.0
GR4M_MARGIN_TOP = 34
GR4M_MARGIN_LEFT = 26
GR4M_ACTIVE_H = 4160
GR4M_ACTIVE_W = 6224
GR4M_BASELINE_EXPOSURE = -0.5114593506


def load_gr4m_linear(raw14_tiff_path, downsample=1, black=GR4M_BLACK, white=GR4M_WHITE):
    """Load unprocessed 14-bit GR IV Monochrome TIFF into exact RapidRAW linear float32 [0, 1]."""
    raw = np.asarray(Image.open(raw14_tiff_path), dtype=np.float32)
    active = raw[
        GR4M_MARGIN_TOP : GR4M_MARGIN_TOP + GR4M_ACTIVE_H,
        GR4M_MARGIN_LEFT : GR4M_MARGIN_LEFT + GR4M_ACTIVE_W,
    ]
    lin = np.clip((active - float(black)) / (float(white) - float(black)), 0.0, 1.0)
    if downsample > 1:
        h = (lin.shape[0] // downsample) * downsample
        w = (lin.shape[1] // downsample) * downsample
        lin = lin[:h, :w].reshape(h // downsample, downsample, w // downsample, downsample).mean(axis=(1, 3))
    return lin


def smoothstep(edge0, edge1, x):
    t = np.clip((x - edge0) / (edge1 - edge0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def apply_curve_hermite(val, points):
    """Exact Fritsch-Carlson monotonic cubic Hermite spline from shader.wgsl."""
    if not points or len(points) < 2:
        return val
    pts = sorted([(float(p["x"]), float(p["y"])) for p in points], key=lambda t: t[0])
    n = len(pts)
    xs = np.array([p[0] for p in pts], dtype=np.float64)
    ys = np.array([p[1] for p in pts], dtype=np.float64)

    # Compute slopes exactly as in shader.wgsl apply_curve
    deltas = (ys[1:] - ys[:-1]) / np.maximum(0.001, xs[1:] - xs[:-1])
    m = np.zeros(n, dtype=np.float64)
    m[0] = deltas[0]
    m[-1] = deltas[-1]
    for i in range(1, n - 1):
        if deltas[i - 1] * deltas[i] <= 0.0:
            m[i] = 0.0
        else:
            m[i] = 0.5 * (deltas[i - 1] + deltas[i])

    # Fritsch-Carlson monotonicity clamp per interval
    m1 = m[:-1].copy()
    m2 = m[1:].copy()
    for i in range(n - 1):
        if deltas[i] != 0.0:
            alpha = m1[i] / deltas[i]
            beta = m2[i] / deltas[i]
            r2 = alpha * alpha + beta * beta
            if r2 > 9.0:
                tau = 3.0 / math.sqrt(r2)
                m1[i] *= tau
                m2[i] *= tau

    x = np.asarray(val, dtype=np.float64) * 255.0
    out = np.empty_like(x)
    out[x <= xs[0]] = ys[0] / 255.0
    out[x >= xs[-1]] = ys[-1] / 255.0

    mid_mask = (x > xs[0]) & (x < xs[-1])
    xm = x[mid_mask]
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
    out[mid_mask] = np.clip(res / 255.0, 0.0, 1.0)
    return out.astype(np.float32)


def apply_filmic_brightness(luma, brightness_adj):
    if abs(brightness_adj) < 1e-6:
        return luma
    k = 2.0 ** (-brightness_adj * 1.2)
    luma_abs = np.abs(luma)
    shaped = np.where(
        luma_abs <= 1.0,
        luma_abs / np.maximum(luma_abs + (1.0 - luma_abs) * k, 1e-7),
        1.0 + (luma_abs - 1.0) * k,
    )
    return np.sign(luma) * shaped


def apply_contrast_wgsl(lin, con, key_log2):
    if abs(con) < 1e-6:
        return lin
    safe = np.maximum(lin, 0.0)
    g = 2.2
    perc = np.clip(np.power(safe, 1.0 / g), 0.0, 1.0)
    strength = 2.0 ** (con * 1.25)
    end = strength ** (-0.75)
    scale = min(1.0, 3.0 / math.sqrt(strength * strength + end * end))
    pivot = float(np.clip((2.0 ** key_log2) ** (1.0 / g), 0.15, 0.6))

    def half(t, mid_s, end_s):
        return t * (end_s + t * ((3.0 - 2.0 * end_s - mid_s) + t * (end_s + mid_s - 2.0)))

    low = pivot * half(perc / pivot, strength * scale, end * scale)
    high = 1.0 - (1.0 - pivot) * half((1.0 - perc) / (1.0 - pivot), strength * scale, end * scale)
    curved = np.where(perc < pivot, low, high)
    adj = np.power(np.maximum(curved, 0.0), g)
    mix_f = smoothstep(1.0, 1.01, safe)
    return adj * (1.0 - mix_f) + lin * mix_f


def grain_hash_vec(cx, cy, seed):
    """Vectorized exact integer hash matching shader.wgsl grain_hash."""
    vx = cx.astype(np.uint32)
    vy = cy.astype(np.uint32)
    vz = np.full_like(vx, np.uint32(seed))
    vw = np.full_like(vx, np.uint32(0x9E3779B9))
    M = np.uint32(1664525)
    A = np.uint32(1013904223)
    with np.errstate(over="ignore"):
        vx = vx * M + A
        vy = vy * M + A
        vz = vz * M + A
        vw = vw * M + A
        vx = vx + vy * vw
        vy = vy + vz * vx
        vz = vz + vx * vy
        vw = vw + vy * vz
        vx ^= vx >> np.uint32(16)
        vy ^= vy >> np.uint32(16)
        vz ^= vz >> np.uint32(16)
        vw ^= vw >> np.uint32(16)
        vx = vx + vy * vw
        vy = vy + vz * vx
        vz = vz + vx * vy
        vw = vw + vy * vz
    return (
        (vx >> np.uint32(8)).astype(np.float32) / 16777216.0,
        (vy >> np.uint32(8)).astype(np.float32) / 16777216.0,
        (vz >> np.uint32(8)).astype(np.float32) / 16777216.0,
        (vw >> np.uint32(8)).astype(np.float32) / 16777216.0,
    )


def grain_layer_2d(px, py, cell, seed):
    LAYER_STD = 0.4018
    size = max(float(cell), 1.0)
    qx = px / size
    qy = py / size
    bx = np.floor(qx).astype(np.int32)
    by = np.floor(qy).astype(np.int32)
    acc = np.zeros_like(px, dtype=np.float32)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            nx = bx + dx
            ny = by + dy
            hx, hy, hz, hw = grain_hash_vec(nx, ny, seed)
            ox = qx - nx - hx
            oy = qy - ny - hy
            rad = 0.75 + 0.25 * hz
            falloff = np.maximum(1.0 - (ox * ox + oy * oy) / (rad * rad), 0.0)
            acc += (hw * 2.0 - 1.0) * (falloff * falloff)
    return acc * min(float(cell), 1.0) / LAYER_STD


def grain_clumps_2d(px, py, cell, seed):
    size = max(float(cell), 1.0)
    qx = px / size
    qy = py / size
    ix = np.floor(qx).astype(np.int32)
    iy = np.floor(qy).astype(np.int32)
    fx = qx - ix
    fy = qy - iy
    fx = fx * fx * (3.0 - 2.0 * fx)
    fy = fy * fy * (3.0 - 2.0 * fy)
    a = grain_hash_vec(ix, iy, seed)[0]
    b = grain_hash_vec(ix + 1, iy, seed)[0]
    c = grain_hash_vec(ix, iy + 1, seed)[0]
    d = grain_hash_vec(ix + 1, iy + 1, seed)[0]
    m = (a * (1.0 - fx) + b * fx) * (1.0 - fy) + (c * (1.0 - fx) + d * fx) * fy
    return (m * 2.0 - 1.0) * min(float(cell), 1.0)


def film_grain_wgsl(h, w, grain_size_u, scale, roughness, x_offset=0, y_offset=0, full_w=None, full_h=None):
    """Exact shader.wgsl film_grain() evaluation."""
    fw = full_w if full_w is not None else w
    fh = full_h if full_h is not None else h
    yy, xx = np.mgrid[y_offset : y_offset + h, x_offset : x_offset + w].astype(np.float32)
    px = xx + 0.5 - fw * 0.5
    py = yy + 0.5 - fh * 0.5

    def octave(cell, seed):
        fine = grain_layer_2d(px, py, cell, seed * 3)
        coarse = grain_layer_2d(px, py, cell * 2.3, seed * 3 + 1)
        clumps = grain_clumps_2d(px, py, cell * 4.0, seed * 3 + 2)
        layered = (fine + 0.7 * roughness * coarse) * (1.0 + 0.9 * roughness * clumps)
        r2 = roughness * roughness
        return layered / math.sqrt((1.0 + 0.49 * r2) * (1.0 + 0.149 * r2))

    level = math.log2(grain_size_u)
    base = math.floor(level)
    t = level - base
    seed = int(base) + 64
    a = octave((2.0 ** base) * scale, seed)
    b = octave((2.0 ** (base + 1.0)) * scale, seed + 1)
    return (a * (1.0 - t) + b * t) / math.sqrt((1.0 - t) ** 2 + t ** 2)


def simulate_rapidraw(
    lin_img,
    adj,
    baseline_ev=GR4M_BASELINE_EXPOSURE,
    downsample=1,
    crop_box=None,
):
    """
    Simulate RapidRAW v1.7.0 rendering of a monochrome linear raw image.
    `downsample` scales spatial kernel radii so preview renders match full-res visual scale.
    `crop_box` = (x0, y0, x1, y1) in native full-res coordinates for 100% pixel inspection.
    """
    img = lin_img.astype(np.float32).copy()
    h, w = img.shape
    full_w = GR4M_ACTIVE_W
    full_h = GR4M_ACTIVE_H

    # Spatial scale factor matching RapidRAW's min(full_w, full_h) / 1080.0
    # When downsampled by `downsample`, divide spatial radii by `downsample`.
    native_scale = min(full_w, full_h) / 1080.0  # 3.8519 for GR IV Monochrome
    eff_scale = native_scale / downsample

    # 1. Sharpening & grain_softness (exact uniforms.rs math)
    grain_amount = float(adj.get("grainAmount", 0.0)) / SCALES["grainAmount"]
    grain_size_slider = float(adj.get("grainSize", 25.0))
    grain_size_u = 0.243 * (2.0 ** (grain_size_slider / SCALES["grainSize"]))
    grain_roughness = float(adj.get("grainRoughness", 50.0)) / SCALES["grainRoughness"]
    sharpness = float(adj.get("sharpness", 0.0)) / SCALES["sharpness"]
    sharp_thresh = float(adj.get("sharpnessThreshold", 15.0)) / SCALES["sharpnessThreshold"]

    blur_sigma = max(0.85 * (eff_scale / 3.85), 0.6)
    blurred = gaussian_filter(img, sigma=blur_sigma)

    if abs(sharpness) > 1e-5:
        detail = img - blurred
        mag = np.abs(detail)
        gate = smoothstep(sharp_thresh * 0.02, sharp_thresh * 0.06 + 1e-4, mag)
        img = np.maximum(img + detail * (sharpness * 0.85) * gate, 0.0)

    # Automatic grain_softness from shader.wgsl:
    # min(grain_amount * 3.75, 1.0) * min(grain_size_u, 1.0) * 0.75
    if grain_amount > 0.0:
        grain_softness = min(grain_amount * 3.75, 1.0) * min(grain_size_u, 1.0) * 0.75
        img = img * (1.0 - grain_softness) + blurred * grain_softness

    # 2. Local contrast: clarity (fine+mid) and structure (mid+broad) in log2 domain
    clarity = float(adj.get("clarity", 0.0)) / SCALES["clarity"]
    structure = float(adj.get("structure", 0.0)) / SCALES["structure"]
    if abs(clarity) > 1e-5 or abs(structure) > 1e-5:
        gf_luma = np.maximum(img, 1e-5)
        log_i = np.log2(gf_luma)
        # Fine detail ~ radius 8px native, broad ~ radius 40px native
        fine_base = gaussian_filter(log_i, sigma=max(6.0 / downsample, 1.0))
        broad_base = gaussian_filter(log_i, sigma=max(32.0 / downsample, 3.0))
        detail_fine = log_i - fine_base
        detail_broad = fine_base - broad_base

        def shape_d(d, sig):
            x = d / sig
            return d / (1.0 + x * x)

        bf = shape_d(detail_fine, 0.65)
        bb = shape_d(detail_broad, 1.0)
        lc_gate = smoothstep(0.002, 0.02, gf_luma)

        c_term = (0.75 * bf + 0.35 * bb) * lc_gate * clarity if clarity > 0 else detail_fine * 0.6 * clarity
        s_term = (0.45 * bf + 0.90 * bb) * lc_gate * structure if structure > 0 else (detail_fine + detail_broad) * 0.55 * structure
        lc_log = np.clip(c_term + s_term, -1.2, 1.2)
        img = img * np.exp2(lc_log)

    # 3. Linear exposure + DNG baseline exposure
    use_baseline = adj.get("baselineExposure", True)
    t_exp = float(adj.get("exposure", 0.0)) / SCALES["exposure"] + (baseline_ev if use_baseline else 0.0)
    if abs(t_exp) > 1e-6:
        img = img * (2.0 ** t_exp)

    # 4. Glow / bloom (monochrome-neutralized when monochromeEnabled: true)
    glow = float(adj.get("glowAmount", 0.0)) / SCALES["glowAmount"]
    if glow > 1e-5:
        bright = np.maximum(img - 0.55, 0.0)
        bloom = gaussian_filter(bright, sigma=max(28.0 / downsample, 3.0))
        img = img + bloom * glow * 0.42

    # 5. Tonal adjustments (highlights, shadows, contrast, whites, blacks)
    hl = float(adj.get("highlights", 0.0)) / SCALES["highlights"]
    sh = float(adj.get("shadows", 0.0)) / SCALES["shadows"]
    if abs(hl) > 1e-5 or abs(sh) > 1e-5:
        safe = np.maximum(img, 1e-5)
        log_l = np.log2(safe)
        # Approximate RapidRAW's log-domain soft ramp highlight/shadow shift
        if abs(hl) > 1e-5:
            u = np.maximum(log_l - (-1.5), 0.0)
            depth = u * u / (u + 1.2)
            shift = hl * 1.4 * (1.0 - np.exp(-0.85 * depth / 1.4))
            img = img * np.exp2(shift)
        if abs(sh) > 1e-5:
            safe2 = np.maximum(img, 1e-5)
            log_l2 = np.log2(safe2)
            u = np.maximum((-1.5) - log_l2, 0.0)
            depth = u * u / (u + 1.2)
            shift = sh * 1.4 * (1.0 - np.exp(-0.75 * depth / 1.4))
            img = img * np.exp2(shift)

    con = float(adj.get("contrast", 0.0)) / SCALES["contrast"]
    if abs(con) > 1e-5:
        key_log2 = float(np.median(np.log2(np.maximum(img, 1e-4))))
        img = apply_contrast_wgsl(img, con, key_log2)

    wh = float(adj.get("whites", 0.0)) / SCALES["whites"]
    bl = float(adj.get("blacks", 0.0)) / SCALES["blacks"]
    if abs(wh) > 1e-5 or abs(bl) > 1e-5:
        safe = np.maximum(img, 1e-5)
        log_l = np.log2(safe)
        if abs(wh) > 1e-5:
            u = np.maximum(log_l - (-0.8), 0.0)
            depth = u * u / (u + 1.0)
            img = img * np.exp2(wh * 0.65 * (1.0 - np.exp(-depth)))
        if abs(bl) > 1e-5:
            u = np.maximum((-2.5) - log_l, 0.0)
            depth = u * u / (u + 1.0)
            img = img * np.exp2(bl * 0.70 * (1.0 - np.exp(-depth)))
            if bl > 0:
                img = img + bl * 0.004 * 0.04 / (0.04 + np.maximum(img, 0.0))

    # 6. Vignette (subtle optical lens/enlarger falloff if set)
    v_amt = float(adj.get("vignetteAmount", 0.0)) / SCALES["vignetteAmount"]
    if abs(v_amt) > 1e-5:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        cx = float(adj.get("vignetteCenterX", 0.5))
        cy = float(adj.get("vignetteCenterY", 0.5))
        v_mid = float(adj.get("vignetteMidpoint", 50.0)) / SCALES["vignetteMidpoint"]
        v_round = 1.0 - float(adj.get("vignetteRoundness", 0.0)) / SCALES["vignetteRoundness"]
        v_feather = float(adj.get("vignetteFeather", 50.0)) / SCALES["vignetteFeather"] * 0.5
        ux = (xx / w - cx) * 2.0
        uy = (yy / h - cy) * 2.0
        aspect = h / w
        rx = np.sign(ux) * np.power(np.abs(ux), v_round)
        ry = np.sign(uy) * np.power(np.abs(uy), v_round)
        d = np.sqrt(rx * rx + (ry * aspect) ** 2) * 0.5
        vmask = smoothstep(v_mid - v_feather, v_mid + v_feather, d)
        if v_amt < 0:
            img = img * (1.0 + v_amt * vmask)
        else:
            img = img * (1.0 - v_amt * vmask) + 1.0 * (v_amt * vmask)

    # 7. Display transform (AgX or Basic)
    tm = adj.get("toneMapper", "agx")
    if tm == "agx":
        srgb = agx_tonemap_linear(img).astype(np.float32)
    else:
        s = linear_to_srgb(img)
        s = np.power(s, 1.0 / 1.1)
        cc = s * s * (3.0 - 2.0 * s)
        srgb = (s * 0.25 + cc * 0.75).astype(np.float32)

    # 8. Filmic brightness
    bright_adj = float(adj.get("brightness", 0.0)) / SCALES["brightness"]
    srgb = apply_filmic_brightness(srgb, bright_adj)

    # 9. Luma point curve (exact Fritsch-Carlson Hermite from shader.wgsl)
    curves = adj.get("curves", {})
    if curves and "luma" in curves:
        srgb = apply_curve_hermite(srgb, curves["luma"])

    # 10. Exact RapidRAW film_grain() (logit-normal luma modulation)
    if grain_amount > 0.0:
        x0 = crop_box[0] if crop_box else 0
        y0 = crop_box[1] if crop_box else 0
        g = film_grain_wgsl(
            h, w, grain_size_u, eff_scale, grain_roughness,
            x_offset=x0, y_offset=y0,
            full_w=full_w // downsample if not crop_box else full_w,
            full_h=full_h // downsample if not crop_box else full_h,
        )
        luma = np.clip(srgb, 0.0005, 0.9995)
        grained = luma / (luma + (1.0 - luma) * np.exp(-g * grain_amount))
        srgb = np.clip(srgb + (grained - luma), 0.0, 1.0)

    # 11. Exact RapidRAW OKLab monochromeToning (runs at end of shader.wgsl when active)
    toning = adj.get("monochromeToning")
    if adj.get("monochromeEnabled", False) and toning:
        sh_s = float(toning.get("shadowSaturation", 0.0))
        hl_s = float(toning.get("highlightSaturation", 0.0))
        if sh_s > 1e-5 or hl_s > 1e-5:
            return apply_monochrome_toning(np.clip(srgb, 0.0, 1.0), toning)

    return np.clip(srgb, 0.0, 1.0)


def save_png(arr, path):
    u8 = np.clip(np.round(arr * 255.0), 0, 255).astype(np.uint8)
    if u8.ndim == 3:
        Image.fromarray(u8, mode="RGB").save(path)
    else:
        Image.fromarray(u8, mode="L").save(path)


def make_comparison_sheet(panels, out_path, cols=2):
    """panels: list of (label, float_array_0_1)."""
    imgs = []
    for label, arr in panels:
        u8 = np.clip(np.round(arr * 255.0), 0, 255).astype(np.uint8)
        im = Image.fromarray(u8, mode="RGB") if u8.ndim == 3 else Image.fromarray(u8, mode="L").convert("RGB")
        draw = ImageDraw.Draw(im)
        # Label bar at top-left
        bar_h = max(28, im.height // 28)
        draw.rectangle([0, 0, min(im.width, 520), bar_h], fill=(12, 12, 12))
        draw.text((10, 6), label, fill=(240, 240, 240))
        imgs.append(im)

    rows = math.ceil(len(imgs) / cols)
    w, h = imgs[0].size
    pad = 8
    sheet = Image.new("RGB", (cols * w + (cols + 1) * pad, rows * h + (rows + 1) * pad), (24, 24, 24))
    for i, im in enumerate(imgs):
        r, c = divmod(i, cols)
        sheet.paste(im, (pad + c * (w + pad), pad + r * (h + pad)))
    sheet.save(out_path)


if __name__ == "__main__":
    # Quick diagnostic: verify default RapidRAW AgX output on R0000321 & R0000322
    for name in ["R0000321", "R0000322"]:
        lin = load_gr4m_linear(f"/tmp/{name}_raw14.tiff", downsample=4)
        out_agx = simulate_rapidraw(lin, {"toneMapper": "agx", "baselineExposure": True}, downsample=4)
        out_nobase = simulate_rapidraw(lin, {"toneMapper": "agx", "baselineExposure": False}, downsample=4)
        print(
            f"{name} AgX(baseline=True):  min={out_agx.min()*255:.1f} p5={np.percentile(out_agx,5)*255:.1f} "
            f"p50={np.percentile(out_agx,50)*255:.1f} p95={np.percentile(out_agx,95)*255:.1f} max={out_agx.max()*255:.1f}"
        )
        print(
            f"{name} AgX(baseline=False): min={out_nobase.min()*255:.1f} p5={np.percentile(out_nobase,5)*255:.1f} "
            f"p50={np.percentile(out_nobase,50)*255:.1f} p95={np.percentile(out_nobase,95)*255:.1f} max={out_nobase.max()*255:.1f}"
        )
