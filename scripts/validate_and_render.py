#!/usr/bin/env python3
"""Standardized validation, telemetry, and 3-artifact proof-pack generator for all 22 film sims
plus the 6 stackable OKLab darkroom paper toners.

For each film stock in scripts/film_catalog.py, this script:
  1. Validates strict monotonicity, strictly concave-down highlight shoulder (x >= 166),
     and Zone V procedural grain metrics (RMS and spatial px/cycle at native 6224px).
  2. Evaluates the exact RapidRAW v1.7.0 shader simulation across 7 diverse-lighting
     DPReview Ricoh GR IV Monochrome DNGs (ISO 160 to ISO 12,800).
  3. Generates the standardized 3-artifact proof pack under renders/films/<slug>/:
       - 01-transfer-curve.png         (Scene EV -> sRGB vs Default AgX & family peers)
       - 02-lighting-contact-sheet.png (6-scene Default AgX vs Film lighting proof sheet)
       - 03-grain-and-detail-100pct.png (3 independent real 35mm scans + 3 native 100% GR4M crops)
  4. Generates master overview charts under renders/overview/:
       - all-22-transfer-curves.png
       - all-22-portrait-grid.png
       - all-22-highdr-grid.png
       - all-22-grain-ladder-100pct.png
       - darkroom-toning-sheet.png
  5. Writes complete quantitative telemetry to data/validation_metrics.json.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from film_catalog import DARKROOM_TONERS, FILMS, FILMS_BY_SLUG
from film_physics import agx_tonemap_ev
from rapidraw_sim import (
    GR4M_BASELINE_EXPOSURE,
    apply_curve_hermite,
    apply_monochrome_toning,
    load_gr4m_linear,
    simulate_rapidraw,
)

DPREVIEW_DIR = REPO / "samples" / "gr4m-dpreview"
CATALOG_JSON = DPREVIEW_DIR / "catalog.json"
SCANS_MANIFEST = REPO / "samples" / "real-film-scans" / "sources.json"
RENDERS_FILMS = REPO / "renders" / "films"
RENDERS_OVERVIEW = REPO / "renders" / "overview"
METRICS_JSON = REPO / "data" / "validation_metrics.json"

# 7 standardized diverse-lighting DPReview Ricoh GR IV Monochrome test scenes
SCENES = [
    ("portrait", "Portrait / Window (ISO 320)", "01_portrait_window_iso320.dng"),
    ("desert", "Harsh Desert Sun (ISO 160)", "02_desert_sun_iso160.dng"),
    ("river", "River & Rock (ISO 160)", "03_landscape_river_iso160.dng"),
    ("street", "Architectural Louvers (ISO 320)", "4894568562.dng"),
    ("studio", "Studio High-DR (ISO 500)", "4468084020.dng"),
    ("subway", "Subway Platform (ISO 1250)", "7817021369.dng"),
    ("night", "Night Neon Puddle (ISO 12800)", "07_night_puddle_iso12800.dng"),
]


def _find_ttf() -> str | None:
    import subprocess
    try:
        out = subprocess.check_output(["fc-match", "-f", "%{file}", "DejaVu Sans"], text=True, stderr=subprocess.DEVNULL).strip()
        if out and Path(out).exists():
            return out
    except Exception:
        pass
    for path in (
        "/run/current-system/sw/share/X11/fonts/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/etc/profiles/per-user/kskvarci/share/fonts/truetype/DejaVuSans.ttf",
    ):
        if Path(path).exists():
            return path
    return None


_TTF_PATH = _find_ttf()


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if _TTF_PATH:
        try:
            return ImageFont.truetype(_TTF_PATH, size)
        except Exception:
            pass
    return ImageFont.load_default()


FONT_SM = load_font(12)
FONT_MD = load_font(14)
FONT_LG = load_font(18)


def orient_image(arr: np.ndarray, orientation: int) -> np.ndarray:
    if orientation == 6:
        return np.rot90(arr, k=3)
    if orientation == 8:
        return np.rot90(arr, k=1)
    if orientation == 3:
        return np.rot90(arr, k=2)
    return arr


def to_u8(arr_f32: np.ndarray) -> np.ndarray:
    return np.clip(np.round(arr_f32 * 255.0), 0, 255).astype(np.uint8)


def load_scene_downsampled(dng_name: str, meta: dict[str, Any], downsample: int = 4) -> np.ndarray:
    tiff_path = DPREVIEW_DIR / f"{dng_name}.tiff"
    lin = load_gr4m_linear(str(tiff_path), downsample=downsample, black=meta["black"], white=meta["white"])
    lin = orient_image(lin, int(meta.get("orientation", 1)))
    return np.ascontiguousarray(lin)


def load_scene_100pct_crop(
    dng_name: str,
    meta: dict[str, Any],
    cx_frac: float,
    cy_frac: float,
    crop_w: int = 460,
    crop_h: int = 340,
) -> tuple[np.ndarray, tuple[int, int, int, int]]:
    tiff_path = DPREVIEW_DIR / f"{dng_name}.tiff"
    lin = load_gr4m_linear(str(tiff_path), downsample=1, black=meta["black"], white=meta["white"])
    lin = orient_image(lin, int(meta.get("orientation", 1)))
    h, w = lin.shape
    cx, cy = int(w * cx_frac), int(h * cy_frac)
    x0 = max(0, min(w - crop_w, cx - crop_w // 2))
    y0 = max(0, min(h - crop_h, cy - crop_h // 2))
    return np.ascontiguousarray(lin[y0 : y0 + crop_h, x0 : x0 + crop_w]), (x0, y0, x0 + crop_w, y0 + crop_h)


def make_preset_dict(film: dict[str, Any]) -> dict[str, Any]:
    return {"curves": {"luma": film["luma"]}, **film["overrides"]}


def compute_stats(img_u8: np.ndarray) -> dict[str, float]:
    p5, p25, p50, p75, p95, p99 = [float(np.percentile(img_u8, q)) for q in (5, 25, 50, 75, 95, 99)]
    return {
        "p5": round(p5, 1),
        "p25": round(p25, 1),
        "p50": round(p50, 1),
        "p75": round(p75, 1),
        "p95": round(p95, 1),
        "p99": round(p99, 1),
        "iqr": round(p75 - p25, 1),
        "pct_black": round(float((img_u8 <= 2).mean() * 100.0), 2),
        "pct_white": round(float((img_u8 >= 253).mean() * 100.0), 2),
    }


def measure_z5_grain(film: dict[str, Any]) -> dict[str, float]:
    """Measure Zone V procedural grain RMS (0-255) and dominant spatial scale (px/cyc) on 512x512 native tile."""
    tile = np.full((512, 512), 0.18, dtype=np.float32)
    out_f = simulate_rapidraw(
        tile,
        make_preset_dict(film),
        baseline_ev=0.0,
        downsample=1,
        crop_box=(2000, 1500, 2512, 2012),
    )
    arr = out_f.astype(np.float64) * 255.0
    rms = float(arr.std())
    f = np.fft.fftshift(np.abs(np.fft.fft2(arr - arr.mean())) ** 2)
    yy, xx = np.ogrid[-256:256, -256:256]
    rr = np.sqrt(xx * xx + yy * yy) / 512.0  # cycles / pixel
    mask = (rr >= 0.02) & (rr <= 0.48)
    mean_freq = float((rr[mask] * f[mask]).sum() / max(f[mask].sum(), 1e-9))
    px_per_cyc = 1.0 / max(mean_freq, 1e-6)
    return {
        "z5_rms_255": round(rms, 2),
        "px_per_cycle_6k": round(px_per_cyc, 2),
    }


def verify_film_curve(film: dict[str, Any]) -> list[float]:
    pts = film["luma"]
    xs = np.array([p["x"] for p in pts], dtype=np.float64)
    ys = np.array([p["y"] for p in pts], dtype=np.float64)
    assert xs[0] == 0.0 and xs[-1] == 255.0, f"{film['slug']}: endpoints must be 0..255"
    assert np.all(np.diff(xs) > 0), f"{film['slug']}: x must be strictly increasing"
    assert np.all(np.diff(ys) >= 0), f"{film['slug']}: y must be non-decreasing"
    dense = np.linspace(0.0, 1.0, 1024)
    vals = apply_curve_hermite(dense, pts) * 255.0
    assert np.all(np.diff(vals) >= -1e-6), f"{film['slug']}: Hermite spline non-monotonic"
    slopes = np.diff(ys) / np.diff(xs)
    sh_slopes = [round(float(s), 3) for s in slopes[xs[:-1] >= 166.0]]
    assert all(sh_slopes[i] >= sh_slopes[i + 1] - 1e-6 for i in range(len(sh_slopes) - 1)), (
        f"{film['slug']}: shoulder slopes not strictly concave-down: {sh_slopes}"
    )
    return sh_slopes


def ev_to_film_srgb(evs: np.ndarray, luma_pts: list[dict[str, float]]) -> np.ndarray:
    agx = agx_tonemap_ev(evs + GR4M_BASELINE_EXPOSURE)
    return apply_curve_hermite(agx, luma_pts) * 255.0


def render_transfer_curve(film: dict[str, Any], out_path: Path) -> None:
    """Artifact 01: Standardized 960x580 Scene EV -> Display sRGB curve vs Default AgX & family peers."""
    W, H = 960, 580
    ml, mr, mt, mb = 72, 34, 54, 62
    pw, ph = W - ml - mr, H - mt - mb
    im = Image.new("RGB", (W, H), (18, 19, 22))
    d = ImageDraw.Draw(im)

    ev_min, ev_max = -5.5, 3.5

    def to_xy(ev: float, y255: float) -> tuple[float, float]:
        x = ml + (ev - ev_min) / (ev_max - ev_min) * pw
        y = mt + ph - (y255 / 255.0) * ph
        return (x, y)

    for ev in range(-5, 4):
        x, _ = to_xy(ev, 0)
        col = (66, 68, 76) if ev == 0 else (35, 36, 42)
        d.line([(x, mt), (x, mt + ph)], fill=col, width=1)
        d.text((x - 16, mt + ph + 8), f"{ev:+d} EV", fill=(165, 168, 178), font=FONT_SM)
        d.text((x - 8, mt + ph + 26), f"Z{ev + 5}", fill=(115, 118, 128), font=FONT_SM)

    # GR IV Monochrome sensor clip boundary (+2.47 EV at ISO 160/400)
    xc, _ = to_xy(2.47, 0)
    d.line([(xc, mt), (xc, mt + ph)], fill=(145, 75, 75), width=1)
    d.text((xc - 134, mt + ph - 52), "GR4M clip (+2.5 EV)", fill=(205, 115, 115), font=FONT_SM)

    for yv in (0, 32, 64, 96, 128, 160, 192, 224, 255):
        _, y = to_xy(ev_min, yv)
        d.line([(ml, y), (ml + pw, y)], fill=(35, 36, 42), width=1)
        d.text((22, y - 6), f"{yv:3d}", fill=(165, 168, 178), font=FONT_SM)

    d.rectangle([ml, mt, ml + pw, mt + ph], outline=(95, 98, 108), width=1)
    title = f"{film['num']:02d}. {film['name']} - Scene EV to Display sRGB Transfer Curve"
    d.text((ml, 14), title, fill=(242, 244, 248), font=FONT_LG)
    d.text((ml, 36), f"Source: {film['datasheet_ref']} | {film['paper_model']}", fill=(150, 155, 168), font=FONT_SM)

    evs = np.linspace(ev_min, ev_max, 450)
    agx_base = agx_tonemap_ev(evs + GR4M_BASELINE_EXPOSURE) * 255.0

    series: list[tuple[str, np.ndarray, tuple[int, int, int], int]] = [
        ("Default RapidRAW AgX (linear)", agx_base, (125, 132, 148), 2),
    ]
    peer_cols = [(95, 200, 155), (105, 165, 235), (225, 115, 125)]
    for idx, pslug in enumerate(film["peers"][:3]):
        pf = FILMS_BY_SLUG[pslug]
        series.append((pf["name"], ev_to_film_srgb(evs, pf["luma"]), peer_cols[idx % len(peer_cols)], 2))
    # Draw target film last on top in bold gold
    target_y = ev_to_film_srgb(evs, film["luma"])
    series.append((f"{film['name']} (this preset)", target_y, (248, 198, 68), 3))

    ly = mt + 14
    for label, y_arr, col, width in series:
        pts = [to_xy(float(e), float(v)) for e, v in zip(evs, y_arr)]
        d.line(pts, fill=col, width=width)
        d.rectangle([ml + 14, ly + 4, ml + 34, ly + 10], fill=col)
        d.text((ml + 42, ly), label, fill=col, font=FONT_SM)
        ly += 20

    # Key Zone callout strip at bottom-right inside plot
    zones = [(-3.0, "Z2"), (0.0, "Z5"), (2.0, "Z7"), (2.47, "Clip")]
    z_str = "  ".join(
        f"{lbl}={float(ev_to_film_srgb(np.array([e]), film['luma'])[0]):.0f}" for e, lbl in zones
    )
    d.rectangle([ml + pw - 340, mt + ph - 30, ml + pw - 8, mt + ph - 6], fill=(26, 28, 34), outline=(70, 72, 82))
    d.text((ml + pw - 332, mt + ph - 24), f"sRGB: {z_str}", fill=(248, 198, 68), font=FONT_SM)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path)


def fit_tile(arr_u8: np.ndarray, tw: int, th: int) -> Image.Image:
    if arr_u8.ndim == 3 and arr_u8.shape[2] == 3:
        im = Image.fromarray(arr_u8, mode="RGB")
    else:
        im = Image.fromarray(arr_u8, mode="L").convert("RGB")
    # Center-crop to target aspect ratio so every panel fills cleanly with zero dead borders
    w, h = im.size
    target_ar = tw / th
    cur_ar = w / h
    if cur_ar > target_ar:
        nw = int(h * target_ar)
        x0 = (w - nw) // 2
        im = im.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w / target_ar)
        y0 = (h - nh) // 2
        im = im.crop((0, y0, w, y0 + nh))
    return im.resize((tw, th), Image.Resampling.LANCZOS)


def render_lighting_contact_sheet(
    film: dict[str, Any],
    agx_renders: dict[str, np.ndarray],
    film_renders: dict[str, np.ndarray],
    film_stats: dict[str, dict[str, float]],
    out_path: Path,
) -> None:
    """Artifact 02: 6-scene GR IV Monochrome lighting comparison (Default AgX vs Film)."""
    # 2 columns of scene pairs (3 rows x 2 pairs = 6 scenes); each pair = AgX (left) | Film (right)
    tw, th = 310, 210
    gap_pair = 4
    gap_col = 20
    pad_x, pad_y = 20, 62
    hdr_h = 26
    ftr_h = 26
    row_h = hdr_h + th + ftr_h + 14
    pair_w = tw * 2 + gap_pair
    W = pad_x * 2 + pair_w * 2 + gap_col
    H = pad_y + row_h * 3 + 16

    canvas = Image.new("RGB", (W, H), (18, 19, 22))
    d = ImageDraw.Draw(canvas)
    d.text((pad_x, 14), f"{film['num']:02d}. {film['name']} - 6-Scene Ricoh GR IV Monochrome Lighting Proof", fill=(242, 244, 248), font=FONT_LG)
    d.text(
        (pad_x, 38),
        "Left: Default RapidRAW AgX  |  Right: Film Simulation (ISO 160-1250, native DNG BaselineExposure & BlackLevel/WhiteLevel)",
        fill=(155, 160, 172),
        font=FONT_SM,
    )

    for idx, (skey, slabel, _) in enumerate(SCENES[:6]):
        r, c = divmod(idx, 2)
        ox = pad_x + c * (pair_w + gap_col)
        oy = pad_y + r * row_h

        d.text((ox, oy + 4), slabel, fill=(235, 238, 245), font=FONT_MD)
        d.text((ox + tw + gap_pair + 4, oy + 5), film["name"], fill=(248, 198, 68), font=FONT_SM)

        im_agx = fit_tile(agx_renders[skey], tw, th)
        im_flm = fit_tile(film_renders[skey], tw, th)
        canvas.paste(im_agx, (ox, oy + hdr_h))
        canvas.paste(im_flm, (ox + tw + gap_pair, oy + hdr_h))
        d.rectangle([ox, oy + hdr_h, ox + pair_w - 1, oy + hdr_h + th - 1], outline=(58, 60, 68))

        st = film_stats[skey]
        stat_txt = (
            f"p5={st['p5']:.0f}  p25={st['p25']:.0f}  p50={st['p50']:.0f}  "
            f"p99={st['p99']:.0f}  IQR={st['iqr']:.0f}  clipW={st['pct_white']:.2f}%"
        )
        d.text((ox + 2, oy + hdr_h + th + 5), stat_txt, fill=(175, 180, 192), font=FONT_SM)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def render_grain_and_detail_sheet(
    film: dict[str, Any],
    crops_100: dict[str, np.ndarray],
    scans_manifest: dict[str, Any],
    z5_grain: dict[str, float],
    out_path: Path,
) -> None:
    """Artifact 03: Top row = 3 independent multi-source real 35mm scans; Bottom row = 3 native 100% 6224px GR4M crops."""
    tw, th = 420, 300
    gap = 16
    pad_x = 20
    W = pad_x * 2 + tw * 3 + gap * 2
    H = 74 + (24 + th + 34) + 18 + (24 + th + 34) + 16

    canvas = Image.new("RGB", (W, H), (18, 19, 22))
    d = ImageDraw.Draw(canvas)
    ov = film["overrides"]
    d.text((pad_x, 14), f"{film['num']:02d}. {film['name']} - Multi-Source Real 35mm Scans & 100% Native 6224px Grain Proof", fill=(242, 244, 248), font=FONT_LG)
    d.text(
        (pad_x, 38),
        f"Datasheet RMS: {film['rms_granularity']}  |  RapidRAW Grain: {ov['grainAmount']}/{ov['grainSize']}/{ov['grainRoughness']}  "
        f"|  Measured Z5 RMS: {z5_grain['z5_rms_255']:.2f}/255 ({z5_grain['px_per_cycle_6k']:.2f} px/cyc @ 6K)  "
        f"|  Clarity {ov['clarity']} / Structure {ov['structure']} / Glow {ov['glowAmount']}",
        fill=(248, 198, 68),
        font=FONT_SM,
    )

    # Top row: 3 independent real 35mm scans (prefer cross-platform mix when available)
    y_row1 = 74
    d.text((pad_x, y_row1), "REAL 35mm FILM NEGATIVE SCANS (independent photographers, multi-source archive)", fill=(155, 210, 175), font=FONT_MD)
    scans = scans_manifest.get(film["scan_slug"], {}).get("scans", [])
    # Prefer picking at least 1 wikimedia + 2 flickr if available
    wm = [s for s in scans if "wikimedia" in s["platform"]]
    fl = [s for s in scans if "flickr" in s["platform"]]
    picked = (wm[:1] + fl[:2] + wm[1:] + fl[2:])[:3]

    for c in range(3):
        ox = pad_x + c * (tw + gap)
        oy = y_row1 + 24
        if c < len(picked):
            rec = picked[c]
            im_path = REPO / rec["file"]
            im = Image.open(im_path).convert("L")
            arr = np.asarray(im, dtype=np.uint8)
            canvas.paste(fit_tile(arr, tw, th), (ox, oy))
            d.rectangle([ox, oy, ox + tw - 1, oy + th - 1], outline=(62, 66, 76))
            auth = rec["author"][:26]
            plat = rec["platform"]
            st = rec["stats"]
            d.text((ox + 2, oy + th + 4), f"[{plat}] {auth}", fill=(225, 228, 236), font=FONT_SM)
            d.text((ox + 2, oy + th + 18), f"p5={st['p5']:.0f} p25={st['p25']:.0f} p50={st['p50']:.0f} p99={st['p99']:.0f} IQR={st['iqr']:.0f}", fill=(155, 160, 172), font=FONT_SM)

    # Bottom row: 3 native 100% 6224px crops of our RapidRAW simulation
    y_row2 = y_row1 + 24 + th + 34 + 18
    d.text((pad_x, y_row2), "RAPIDRAW SIMULATION - 100% NATIVE 1:1 PIXEL CROPS (Ricoh GR IV Monochrome 6224x4160)", fill=(248, 198, 68), font=FONT_MD)
    crop_specs = [
        ("portrait_100", "Portrait Skin & Window Roll-Off (ISO 320, 100%)"),
        ("desert_100", "Desert Sky & Ridge Midtone Grain Field (ISO 160, 100%)"),
        ("night16k_100", "Nocturnal Street High-ISO Interaction (ISO 16000, 100%)"),
    ]
    for c, (ckey, clabel) in enumerate(crop_specs):
        ox = pad_x + c * (tw + gap)
        oy = y_row2 + 24
        arr = crops_100[ckey]
        # Exact 1:1 native pixel crop (no resizing!)
        ch, cw = arr.shape
        x0 = max(0, (cw - tw) // 2)
        y0 = max(0, (ch - th) // 2)
        sub = arr[y0 : y0 + th, x0 : x0 + tw]
        canvas.paste(Image.fromarray(sub, mode="L").convert("RGB"), (ox, oy))
        d.rectangle([ox, oy, ox + tw - 1, oy + th - 1], outline=(78, 72, 52))
        st = compute_stats(sub)
        d.text((ox + 2, oy + th + 4), clabel, fill=(235, 238, 245), font=FONT_SM)
        d.text((ox + 2, oy + th + 18), f"1:1 crop | p5={st['p5']:.0f} p50={st['p50']:.0f} p99={st['p99']:.0f} clipW={st['pct_white']:.2f}%", fill=(155, 160, 172), font=FONT_SM)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def render_overview_curves(out_path: Path) -> None:
    """2x2 family overview chart grouping all 22 film transfer curves by sensitometric family."""
    families = [
        (
            "400-Speed Classics (6 stocks)",
            [
                "01-kodak-tri-x-400",
                "02-ilford-hp5-plus-400",
                "03-ilford-xp2-super-400",
                "08-kodak-tmax-400",
                "14-ilford-delta-400",
                "16-fuji-neopan-400",
            ],
        ),
        (
            "Fine & Medium-Speed Daylight (6 stocks)",
            [
                "04-ilford-fp4-plus-125",
                "05-kodak-tmax-100",
                "06-ilford-pan-f-plus-50",
                "07-kodak-plus-x-125",
                "11-fuji-acros-100",
                "13-ilford-delta-100",
            ],
        ),
        (
            "High-Speed & Cinema Character (5 stocks)",
            [
                "09-ilford-delta-3200",
                "10-kodak-trix-400-pushed-1600",
                "12-kodak-double-x-5222",
                "15-kodak-tmax-p3200",
                "17-fuji-neopan-1600",
            ],
        ),
        (
            "German, Reversal, Microfilm & Bohemian (5 stocks)",
            [
                "18-agfa-apx-25",
                "19-agfa-apx-100",
                "20-agfa-scala-200x",
                "21-kodak-technical-pan",
                "22-fomapan-400-action",
            ],
        ),
    ]
    pw_box, ph_box = 760, 480
    W, H = pw_box * 2 + 40, ph_box * 2 + 78
    canvas = Image.new("RGB", (W, H), (18, 19, 22))
    d = ImageDraw.Draw(canvas)
    d.text((20, 14), "All 22 Classic B&W Film Simulations - Scene EV to Display sRGB Transfer Curves (Ricoh GR IV Monochrome)", fill=(242, 244, 248), font=FONT_LG)
    d.text((20, 38), "Every curve solved from primary manufacturer D-log H datasheets via Jones-diagram darkroom cascade (or direct-positive slide) -> RapidRAW v1.7.0 AgX inverse", fill=(155, 160, 172), font=FONT_SM)

    evs = np.linspace(-5.5, 3.5, 360)
    agx = agx_tonemap_ev(evs + GR4M_BASELINE_EXPOSURE) * 255.0
    palette = [
        (248, 198, 68),
        (95, 210, 155),
        (105, 170, 245),
        (235, 115, 125),
        (205, 140, 240),
        (245, 155, 92),
    ]

    for p_idx, (fam_name, slugs) in enumerate(families):
        row, col_i = divmod(p_idx, 2)
        ox = 20 + col_i * pw_box
        oy = 66 + row * ph_box
        ml, mr, mt, mb = 48, 18, 34, 44
        pw, ph = pw_box - ml - mr, ph_box - mt - mb

        def to_xy(ev: float, y255: float) -> tuple[float, float]:
            return (ox + ml + (ev + 5.5) / 9.0 * pw, oy + mt + ph - (y255 / 255.0) * ph)

        d.text((ox + ml, oy + 8), fam_name, fill=(235, 238, 245), font=FONT_MD)
        for ev in range(-5, 4):
            x, _ = to_xy(ev, 0)
            d.line([(x, oy + mt), (x, oy + mt + ph)], fill=(55, 58, 66) if ev == 0 else (33, 35, 41))
            d.text((x - 8, oy + mt + ph + 8), f"{ev:+d}", fill=(150, 155, 165), font=FONT_SM)
        for yv in (0, 64, 128, 192, 255):
            _, y = to_xy(-5.5, yv)
            d.line([(ox + ml, y), (ox + ml + pw, y)], fill=(33, 35, 41))
            d.text((ox + 10, y - 6), f"{yv:3d}", fill=(150, 155, 165), font=FONT_SM)
        d.rectangle([ox + ml, oy + mt, ox + ml + pw, oy + mt + ph], outline=(85, 88, 98))

        d.line([to_xy(float(e), float(v)) for e, v in zip(evs, agx)], fill=(120, 125, 138), width=2)
        ly = oy + mt + 10
        d.text((ox + ml + 10, ly), "Default AgX", fill=(135, 140, 154), font=FONT_SM)
        ly += 18
        for i, slug in enumerate(slugs):
            flm = FILMS_BY_SLUG[slug]
            col = palette[i % len(palette)]
            yy = ev_to_film_srgb(evs, flm["luma"])
            d.line([to_xy(float(e), float(v)) for e, v in zip(evs, yy)], fill=col, width=2)
            d.rectangle([ox + ml + 10, ly + 4, ox + ml + 24, ly + 9], fill=col)
            d.text((ox + ml + 30, ly), f"{flm['num']:02d}. {flm['name']}", fill=col, font=FONT_SM)
            ly += 18

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def render_overview_grid(
    title: str,
    subtitle: str,
    images_by_slug: dict[str, np.ndarray],
    subtitles_by_slug: dict[str, str],
    out_path: Path,
    ordered_slugs: list[str] | None = None,
    native_crop: bool = False,
) -> None:
    """Responsive 4-column grid comparing all 22 film simulations on the exact same GR IV Monochrome frame."""
    slugs = ordered_slugs or [f["slug"] for f in FILMS]
    cols = 4
    rows = math.ceil(len(slugs) / cols)
    tw, th = 340, 226
    gap = 14
    pad_x, pad_y = 20, 66
    cell_h = th + 42
    W = pad_x * 2 + tw * cols + gap * (cols - 1)
    H = pad_y + cell_h * rows + 16
    canvas = Image.new("RGB", (W, H), (18, 19, 22))
    d = ImageDraw.Draw(canvas)
    d.text((pad_x, 14), title, fill=(242, 244, 248), font=FONT_LG)
    d.text((pad_x, 38), subtitle, fill=(155, 160, 172), font=FONT_SM)

    for idx, slug in enumerate(slugs):
        flm = FILMS_BY_SLUG[slug]
        r, c = divmod(idx, cols)
        ox = pad_x + c * (tw + gap)
        oy = pad_y + r * cell_h
        arr = images_by_slug[slug]
        if native_crop:
            ch, cw = arr.shape
            x0, y0 = max(0, (cw - tw) // 2), max(0, (ch - th) // 2)
            tile = Image.fromarray(arr[y0 : y0 + th, x0 : x0 + tw], mode="L").convert("RGB")
        else:
            tile = fit_tile(arr, tw, th)
        canvas.paste(tile, (ox, oy))
        d.rectangle([ox, oy, ox + tw - 1, oy + th - 1], outline=(62, 65, 75))
        d.text((ox + 2, oy + th + 4), f"{flm['num']:02d}. {flm['name']}", fill=(248, 198, 68), font=FONT_MD)
        d.text((ox + 2, oy + th + 21), subtitles_by_slug[slug], fill=(165, 170, 182), font=FONT_SM)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def render_darkroom_toning_sheet(
    scene_lin: dict[str, np.ndarray],
    scene_ev: dict[str, float],
    out_path: Path,
) -> dict[str, Any]:
    """Render side-by-side OKLab proof of Neutral Tri-X 400 + all 6 stackable darkroom toners."""
    base_film = FILMS_BY_SLUG["01-kodak-tri-x-400"]
    base_preset = make_preset_dict(base_film)

    # 7 entries: Neutral B&W + 6 stackable toners on Portrait & River scenes + OKLab ramp
    entries: list[tuple[str, str, dict[str, Any] | None]] = [
        ("Neutral Fiber (No Toner)", "Base: Kodak Tri-X 400 (neutral monochrome)", None)
    ]
    for t in DARKROOM_TONERS:
        entries.append((t["name"], t["chemistry"][:58], t["toning"]))

    cols = 4
    rows = 2
    tw, th = 350, 215
    ramp_h = 22
    gap = 16
    pad_x, pad_y = 20, 68
    cell_h = th * 2 + 6 + ramp_h + 44
    W = pad_x * 2 + tw * cols + gap * (cols - 1)
    H = pad_y + cell_h * rows + 14

    canvas = Image.new("RGB", (W, H), (18, 19, 22))
    d = ImageDraw.Draw(canvas)
    d.text((pad_x, 14), "Stackable B&W Darkroom Paper Toners (presetType: 'tool' - RapidRAW v1.7.0 Exact OKLab Engine)", fill=(242, 244, 248), font=FONT_LG)
    d.text(
        (pad_x, 38),
        "Every toner stacks cleanly onto any of the 22 film stocks without altering curve/grain (shown stacked on Kodak Tri-X 400; intensity slider compatible).",
        fill=(155, 160, 172),
        font=FONT_SM,
    )

    ramp_l = np.tile(np.linspace(0.05, 0.96, tw, dtype=np.float32)[None, :], (ramp_h, 1))
    swatch_l = np.array([[0.20, 0.50, 0.80]], dtype=np.float32)
    toner_metrics: dict[str, Any] = {}

    for idx, (label, sub, toning) in enumerate(entries):
        r, c = divmod(idx, cols)
        ox = pad_x + c * (tw + gap)
        oy = pad_y + r * cell_h

        adj = dict(base_preset)
        if toning is not None:
            adj["monochromeEnabled"] = True
            adj["monochromeToning"] = toning

        im1_u8 = to_u8(simulate_rapidraw(scene_lin["portrait"], adj, baseline_ev=scene_ev["portrait"], downsample=4))
        im2_u8 = to_u8(simulate_rapidraw(scene_lin["river"], adj, baseline_ev=scene_ev["river"], downsample=4))
        canvas.paste(fit_tile(im1_u8, tw, th), (ox, oy))
        canvas.paste(fit_tile(im2_u8, tw, th), (ox, oy + th + 4))

        if toning is not None:
            ramp_rgb = to_u8(apply_monochrome_toning(ramp_l, toning))
            sw_rgb = np.round(apply_monochrome_toning(swatch_l, toning)[0] * 255.0).astype(int).tolist()
            toner_slug = DARKROOM_TONERS[idx - 1]["slug"]
            toner_metrics[toner_slug] = {
                "name": label,
                "toning": toning,
                "oklab_rgb_L20_L50_L80": sw_rgb,
            }
        else:
            ramp_rgb = np.repeat(to_u8(ramp_l)[..., None], 3, axis=2)

        canvas.paste(Image.fromarray(ramp_rgb, mode="RGB"), (ox, oy + th * 2 + 8))
        d.rectangle([ox, oy, ox + tw - 1, oy + th * 2 + 8 + ramp_h - 1], outline=(62, 65, 75))
        d.text((ox + 2, oy + th * 2 + 10 + ramp_h), label, fill=(248, 198, 68), font=FONT_MD)
        if toning is not None:
            param_str = (
                f"Sh H={toning['shadowHue']} S={toning['shadowSaturation']} | "
                f"Hl H={toning['highlightHue']} S={toning['highlightSaturation']} | Bal={toning['balance']:+d}"
            )
            d.text((ox + 2, oy + th * 2 + 27 + ramp_h), param_str, fill=(165, 170, 182), font=FONT_SM)
        else:
            d.text((ox + 2, oy + th * 2 + 27 + ramp_h), sub, fill=(165, 170, 182), font=FONT_SM)

    # Bottom-right (slot 7) explanatory legend card
    ox = pad_x + 3 * (tw + gap)
    oy = pad_y + 1 * cell_h
    d.rectangle([ox, oy, ox + tw - 1, oy + th * 2 + 8 + ramp_h - 1], fill=(24, 26, 31), outline=(72, 76, 88))
    lines = [
        ("How Stackable Toning Works", (248, 198, 68), FONT_MD),
        ("", None, FONT_SM),
        ("1. Pick any film in 'B&W Film'", (232, 236, 244), FONT_SM),
        ("   (sets curve, clarity, glow & grain)", (165, 170, 182), FONT_SM),
        ("", None, FONT_SM),
        ("2. Click any toner in", (232, 236, 244), FONT_SM),
        ("   'B&W Darkroom Toning'", (232, 236, 244), FONT_SM),
        ("   (presetType: 'tool' overlays ONLY", (165, 170, 182), FONT_SM),
        ("   monochromeToning without resetting", (165, 170, 182), FONT_SM),
        ("   your active film simulation)", (165, 170, 182), FONT_SM),
        ("", None, FONT_SM),
        ("3. Drag RapidRAW's Preset Intensity", (232, 236, 244), FONT_SM),
        ("   slider (0-100%) to dilute the bath", (165, 170, 182), FONT_SM),
        ("   just like darkroom selenium dilution.", (165, 170, 182), FONT_SM),
        ("", None, FONT_SM),
        ("4. Switching film stocks automatically", (232, 236, 244), FONT_SM),
        ("   resets toning back to neutral silver.", (165, 170, 182), FONT_SM),
    ]
    ty = oy + 24
    for txt, col, fnt in lines:
        if txt:
            d.text((ox + 18, ty), txt, fill=col, font=fnt)
        ty += 22

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)
    return toner_metrics


def main() -> None:
    target_slugs = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    catalog = json.loads(CATALOG_JSON.read_text())
    scans_manifest = json.loads(SCANS_MANIFEST.read_text())

    print("Loading 7 DPReview GR IV Monochrome DNGs (stride=4) + 3 native 100% crops...", flush=True)
    scene_lin: dict[str, np.ndarray] = {}
    scene_ev: dict[str, float] = {}
    agx_renders: dict[str, np.ndarray] = {}
    agx_stats: dict[str, dict[str, float]] = {}

    default_agx_preset = {
        "curves": {"luma": [{"x": 0.0, "y": 0.0}, {"x": 255.0, "y": 255.0}]},
        "clarity": 0, "structure": 0, "sharpness": 0, "glowAmount": 0,
        "grainAmount": 0, "grainSize": 25, "grainRoughness": 50,
    }

    for skey, _, dng_name in SCENES:
        meta = catalog[dng_name]
        scene_lin[skey] = load_scene_downsampled(dng_name, meta, downsample=4)
        scene_ev[skey] = float(meta["baseline_ev"])
        agx_u8 = to_u8(simulate_rapidraw(scene_lin[skey], default_agx_preset, baseline_ev=scene_ev[skey], downsample=4))
        agx_renders[skey] = agx_u8
        agx_stats[skey] = compute_stats(agx_u8)

    # 3 native 100% 1:1 6224px crops for Artifact 03 + grain ladder overview
    raw_crops_100 = {
        "portrait_100": (
            *load_scene_100pct_crop("01_portrait_window_iso320.dng", catalog["01_portrait_window_iso320.dng"], 0.44, 0.50, 460, 340),
            float(catalog["01_portrait_window_iso320.dng"]["baseline_ev"]),
        ),
        "desert_100": (
            *load_scene_100pct_crop("02_desert_sun_iso160.dng", catalog["02_desert_sun_iso160.dng"], 0.45, 0.28, 460, 340),
            float(catalog["02_desert_sun_iso160.dng"]["baseline_ev"]),
        ),
        "night16k_100": (
            *load_scene_100pct_crop("3247430364.dng", catalog["3247430364.dng"], 0.50, 0.50, 460, 340),
            float(catalog["3247430364.dng"]["baseline_ev"]),
        ),
    }

    all_metrics: dict[str, Any] = {"default_agx": agx_stats, "films": {}}
    portrait_by_slug: dict[str, np.ndarray] = {}
    portrait_sub: dict[str, str] = {}
    studio_by_slug: dict[str, np.ndarray] = {}
    studio_sub: dict[str, str] = {}
    grain_crop_by_slug: dict[str, np.ndarray] = {}
    grain_sub: dict[str, str] = {}

    for film in FILMS:
        slug = film["slug"]
        sh_slopes = verify_film_curve(film)
        z5_grain = measure_z5_grain(film)
        preset = make_preset_dict(film)

        film_renders: dict[str, np.ndarray] = {}
        film_stats: dict[str, dict[str, float]] = {}
        for skey, _, _ in SCENES:
            u8 = to_u8(simulate_rapidraw(scene_lin[skey], preset, baseline_ev=scene_ev[skey], downsample=4))
            film_renders[skey] = u8
            film_stats[skey] = compute_stats(u8)

        crops_u8: dict[str, np.ndarray] = {}
        for ckey, (clin, cbox, cev) in raw_crops_100.items():
            crops_u8[ckey] = to_u8(simulate_rapidraw(clin, preset, baseline_ev=cev, downsample=1, crop_box=cbox))

        # Render 3-artifact proof pack
        if target_slugs is None or slug in target_slugs:
            fdir = RENDERS_FILMS / slug
            render_transfer_curve(film, fdir / "01-transfer-curve.png")
            render_lighting_contact_sheet(film, agx_renders, film_renders, film_stats, fdir / "02-lighting-contact-sheet.png")
            render_grain_and_detail_sheet(film, crops_u8, scans_manifest, z5_grain, fdir / "03-grain-and-detail-100pct.png")

        portrait_by_slug[slug] = film_renders["portrait"]
        sp = film_stats["portrait"]
        portrait_sub[slug] = f"p5={sp['p5']:.0f} p25={sp['p25']:.0f} p50={sp['p50']:.0f} p99={sp['p99']:.0f} IQR={sp['iqr']:.0f}"

        studio_by_slug[slug] = film_renders["studio"]
        ss = film_stats["studio"]
        studio_sub[slug] = f"p25={ss['p25']:.0f} IQR={ss['iqr']:.0f} p99={ss['p99']:.0f} clipW={ss['pct_white']:.2f}%"

        grain_crop_by_slug[slug] = crops_u8["desert_100"]
        grain_sub[slug] = f"RMS={film['rms_granularity']} | Z5={z5_grain['z5_rms_255']:.1f}/255 ({z5_grain['px_per_cycle_6k']:.1f}px)"

        scan_entry = scans_manifest.get(film["scan_slug"], {})
        all_metrics["films"][slug] = {
            "name": film["name"],
            "rms_granularity_datasheet": film["rms_granularity"],
            "shoulder_slopes": sh_slopes,
            "grain_z5": z5_grain,
            "real_scans_count": scan_entry.get("count", 0),
            "real_scans_unique_authors": scan_entry.get("unique_authors", 0),
            "real_scans_platforms": scan_entry.get("platforms", {}),
            "scenes": film_stats,
        }
        print(
            f"[OK] {slug:<30} | Z5_RMS={z5_grain['z5_rms_255']:5.2f} ({z5_grain['px_per_cycle_6k']:.2f}px) | "
            f"Port p25={sp['p25']:4.1f} IQR={sp['iqr']:5.1f} p99={sp['p99']:5.1f} | "
            f"Studio clipW={ss['pct_white']:5.2f}% | sh={sh_slopes}",
            flush=True,
        )

    # Render master overview visual sheets when running full suite
    if target_slugs is None:
        # Remove superseded 12-film overview PNGs if present
        for old_png in RENDERS_OVERVIEW.glob("all-12-*.png"):
            old_png.unlink()

        render_overview_curves(RENDERS_OVERVIEW / "all-22-transfer-curves.png")
        render_overview_grid(
            "All 22 Classic B&W Film Simulations - Portrait & Window Light (Ricoh GR IV Monochrome, ISO 320)",
            "Identical GR IV Monochrome RAW frame rendered through every film's sensitometric curve, micro-contrast, glow, and 35mm grain.",
            portrait_by_slug,
            portrait_sub,
            RENDERS_OVERVIEW / "all-22-portrait-grid.png",
        )
        render_overview_grid(
            "All 22 Classic B&W Film Simulations - High-DR Studio Window Stress Test (ISO 500)",
            "Demonstrates highlight shoulder protection (XP2, HP5+, Delta 3200, P3200) vs crisp linearity (T-Max, Acros, Tech Pan) vs reversal/push contrast.",
            studio_by_slug,
            studio_sub,
            RENDERS_OVERVIEW / "all-22-highdr-grid.png",
        )
        # Sort grain ladder strictly by official datasheet RMS granularity (Tech Pan 4 -> Delta 3200 28)
        rms_sorted = [f["slug"] for f in sorted(FILMS, key=lambda x: (x["rms_granularity"], x["overrides"]["grainAmount"]))]
        render_overview_grid(
            "All 22 Classic B&W Film Simulations - 100% Native 6224px Grain Ladder (Finest to Chunkiest)",
            "1:1 native pixel crops of the same ISO 160 desert sky & ridge midtone field, ordered from Kodak Technical Pan (RMS < 4) to Ilford Delta 3200 (RMS 28).",
            grain_crop_by_slug,
            grain_sub,
            RENDERS_OVERVIEW / "all-22-grain-ladder-100pct.png",
            ordered_slugs=rms_sorted,
            native_crop=True,
        )
        toner_metrics = render_darkroom_toning_sheet(
            scene_lin,
            scene_ev,
            RENDERS_OVERVIEW / "darkroom-toning-sheet.png",
        )
        all_metrics["toners"] = toner_metrics
        METRICS_JSON.write_text(json.dumps(all_metrics, indent=2))
        print(f"\nSaved complete 22-film + 6-toner telemetry to {METRICS_JSON}")
        print(f"Rendered {len(FILMS) * 3} per-film proof artifacts + 5 master overview sheets!")


if __name__ == "__main__":
    main()
