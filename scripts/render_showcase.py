#!/usr/bin/env python3
"""Generate 4 large-format, editorial storefront showcase plates for the top-level README.

All photographs and 1:1 native 6K crops are exported directly through RapidRAW v1.7.2's
real headless Vulkan GPU pipeline (`rapidraw export --adjustments ...` with GUI-matched
`baselineExposure: true`), then composed into clean 2-column gallery plates sized for
crisp, immediate readability inside GitHub's ~900px README column (1920px Retina-ready):

  1. renders/showcase/01-hero-four-voices.png     - 2x2 portrait across 4 distinct film families
  2. renders/showcase/02-before-after-stories.png - 2 stacked Default AgX vs Film diptychs
  3. renders/showcase/03-grain-100pct.png         - 2x2 200% native 6K pixel loupe (zero blur)
  4. renders/showcase/04-darkroom-toning.png      - 2x2 stackable toning prints + 6-toner ramp bar
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from build_presets import build_preset, build_toner_preset
from film_catalog import DARKROOM_TONERS, FILMS_BY_SLUG
from rapidraw_sim import apply_monochrome_toning
from validate_and_render import DPREVIEW_DIR, RapidRawGpuRunner

SHOWCASE_DIR = REPO / "renders" / "showcase"
SHOWCASE_DIR.mkdir(parents=True, exist_ok=True)

# Gallery darkroom palette (looks crisp on both GitHub Light & Dark themes)
BG = (14, 15, 18)
CARD_BG = (21, 23, 28)
CARD_BORDER = (40, 44, 54)
IMG_BORDER = (52, 57, 68)
ACCENT = (224, 188, 114)
TEXT_PRI = (244, 246, 249)
TEXT_SEC = (158, 165, 178)
TEXT_MUTED = (114, 121, 134)
DIVIDER = (36, 40, 49)


def _resolve_font(spec: str, fallback: str) -> str:
    try:
        out = subprocess.check_output(
            ["fc-match", "-f", "%{file}", spec],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        if out and Path(out).exists():
            return out
    except Exception:
        pass
    return fallback


FONT_REG_PATH = _resolve_font("Liberation Sans:style=Regular", "")
FONT_BOLD_PATH = _resolve_font("Liberation Sans:style=Bold", FONT_REG_PATH)
FONT_MONO_PATH = _resolve_font("Liberation Mono:style=Regular", FONT_REG_PATH)


def font(path: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if path and Path(path).exists():
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


F_KICKER = font(FONT_BOLD_PATH, 16)
F_TITLE = font(FONT_BOLD_PATH, 38)
F_SUB = font(FONT_REG_PATH, 20)
F_CARD_TAG = font(FONT_BOLD_PATH, 14)
F_CARD_TITLE = font(FONT_BOLD_PATH, 25)
F_CARD_SUB = font(FONT_REG_PATH, 18)
F_MONO_SM = font(FONT_MONO_PATH, 15)
F_MONO_XS = font(FONT_MONO_PATH, 13)
F_SECTION = font(FONT_BOLD_PATH, 15)
F_SWATCH = font(FONT_BOLD_PATH, 15)
F_SWATCH_SUB = font(FONT_REG_PATH, 13)


def tracked_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    fnt: ImageFont.ImageFont,
    fill: tuple[int, int, int],
    tracking: int = 2,
) -> None:
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, fill=fill, font=fnt)
        bbox = draw.textbbox((0, 0), ch, font=fnt)
        x += (bbox[2] - bbox[0]) + tracking


def draw_header(
    draw: ImageDraw.ImageDraw,
    width: int,
    margin: int,
    kicker: str,
    title: str,
    subtitle: str,
    right_badge: str,
) -> int:
    # Subtle top gold hairline accent
    draw.rectangle([margin, 36, margin + 48, 39], fill=ACCENT)
    tracked_text(draw, (margin + 62, 29), kicker.upper(), F_KICKER, ACCENT, tracking=2)

    # Subtle right-aligned engine badge
    rb_box = draw.textbbox((0, 0), right_badge, font=F_MONO_XS)
    rb_w = rb_box[2] - rb_box[0]
    draw.text((width - margin - rb_w, 30), right_badge, fill=TEXT_MUTED, font=F_MONO_XS)

    draw.text((margin, 58), title, fill=TEXT_PRI, font=F_TITLE)
    draw.text((margin, 108), subtitle, fill=TEXT_SEC, font=F_SUB)
    draw.line([(margin, 148), (width - margin, 148)], fill=DIVIDER, width=1)
    return 172


def export_single_dng(
    gpu: RapidRawGpuRunner,
    dng_name: str,
    adjustments: dict[str, Any],
    tag: str,
    keep_rgb: bool = False,
) -> Image.Image:
    """Export one real 14-bit DNG at native 6192x4128 through RapidRAW v1.7.2 GPU."""
    dng_path = DPREVIEW_DIR / dng_name
    gpu_adj = {**adjustments, "baselineExposure": True}
    out_dir = gpu._run_export(dng_path, gpu_adj, tag)
    tif_path = out_dir / f"{dng_path.stem}_edited.tiff"
    with Image.open(tif_path) as im:
        out = im.convert("RGB") if keep_rgb else im.convert("L").convert("RGB")
        out.load()
    shutil.rmtree(out_dir, ignore_errors=True)
    return out


def fit_cover(im: Image.Image, target_w: int, target_h: int) -> Image.Image:
    src_ratio = im.width / im.height
    dst_ratio = target_w / target_h
    if src_ratio > dst_ratio:
        new_w = int(round(im.height * dst_ratio))
        left = (im.width - new_w) // 2
        im = im.crop((left, 0, left + new_w, im.height))
    elif src_ratio < dst_ratio:
        new_h = int(round(im.width / dst_ratio))
        top = (im.height - new_h) // 2
        im = im.crop((0, top, im.width, top + new_h))
    return im.resize((target_w, target_h), Image.Resampling.LANCZOS)


def draw_photo_card(
    canvas: Image.Image,
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    card_w: int,
    img_h: int,
    photo: Image.Image,
    tag: str,
    title: str,
    subtitle: str,
    pill: str,
    accent_tag: bool = True,
) -> int:
    pad = 14
    footer_h = 84
    card_h = pad + img_h + footer_h
    img_w = card_w - 2 * pad

    draw.rounded_rectangle(
        [x, y, x + card_w, y + card_h],
        radius=10,
        fill=CARD_BG,
        outline=CARD_BORDER,
        width=1,
    )

    if photo.size != (img_w, img_h):
        photo = fit_cover(photo, img_w, img_h)
    canvas.paste(photo, (x + pad, y + pad))
    draw.rectangle(
        [x + pad, y + pad, x + pad + img_w - 1, y + pad + img_h - 1],
        outline=IMG_BORDER,
        width=1,
    )

    ty = y + pad + img_h + 13
    tx = x + pad + 4
    tag_color = ACCENT if accent_tag else TEXT_MUTED
    tracked_text(draw, (tx, ty), tag.upper(), F_CARD_TAG, tag_color, tracking=1)

    if pill:
        pbox = draw.textbbox((0, 0), pill, font=F_MONO_XS)
        pw = pbox[2] - pbox[0]
        ph = pbox[3] - pbox[1]
        px1 = x + card_w - pad - 4
        px0 = px1 - pw - 16
        py0 = ty - 3
        py1 = py0 + ph + 10
        draw.rounded_rectangle(
            [px0, py0, px1, py1],
            radius=4,
            fill=(28, 31, 38),
            outline=(56, 61, 74),
            width=1,
        )
        draw.text((px0 + 8, py0 + 4), pill, fill=TEXT_SEC, font=F_MONO_XS)

    draw.text((tx, ty + 20), title, fill=TEXT_PRI, font=F_CARD_TITLE)
    draw.text((tx, ty + 50), subtitle, fill=TEXT_SEC, font=F_CARD_SUB)
    return card_h


def render_01_hero_four_voices(gpu: RapidRawGpuRunner) -> Path:
    """2x2 large-format portrait showcase across 4 signature B&W darkroom voices."""
    W = 1920
    margin = 48
    gutter = 28
    card_w = (W - 2 * margin - gutter) // 2  # 898
    img_w = card_w - 28  # 870
    img_h = 580  # exact 3:2 aspect ratio
    card_h = 14 + img_h + 84  # 678
    H = 172 + 2 * card_h + gutter + 44

    canvas = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(canvas)
    top_y = draw_header(
        draw,
        W,
        margin,
        "27 B&W Film Simulations  ·  RapidRAW v1.7.2",
        "One RAW Frame. Four Darkroom Voices.",
        "Identical 14-bit Ricoh GR IV Monochrome DNG (ISO 320) — pure one-click film presets, zero manual sliders.",
        "GPU RENDER · RAPIDRAW 1.7.2",
    )

    specs = [
        (
            "02-ilford-hp5-plus-400",
            "Folder 1 · Wide Latitude & Smooth",
            "Ilford HP5 Plus 400",
            "Open shadows, forgiving highlight roll-off, classic documentary grace",
            "GRADE 2.1",
        ),
        (
            "11-fuji-acros-100",
            "Folder 2 · Modern Clean & Fine Grain",
            "Fujifilm Neopan Acros 100 II",
            "Ultra-fine T-grain micro-detail, silky Japanese architectural tones",
            "RMS 7 · CLEAN",
        ),
        (
            "01-kodak-tri-x-400",
            "Folder 3 · Classic Punch & Street",
            "Kodak Tri-X 400",
            "Deep silver-gelatin blacks, punchy midtone snap, iconic cubic bite",
            "GRADE 2.45",
        ),
        (
            "24-fuji-neopan-400-shinjuku-hard",
            "Folder 5 · Japanese Hard Print",
            "Fuji Neopan 400 (Shinjuku Hard)",
            "Ink-black street drama & glowing highlights — without muddy pushed grain",
            "GRADE 4.5",
        ),
    ]

    for idx, (slug, tag, title, sub, pill) in enumerate(specs):
        film = FILMS_BY_SLUG[slug]
        adj = build_preset(film)["adjustments"]
        im = export_single_dng(gpu, "01_portrait_window_iso320.dng", adj, f"hero_{slug}")
        row, col = divmod(idx, 2)
        cx = margin + col * (card_w + gutter)
        cy = top_y + row * (card_h + gutter)
        draw_photo_card(canvas, draw, cx, cy, card_w, img_h, im, tag, title, sub, pill)

    out = SHOWCASE_DIR / "01-hero-four-voices.png"
    canvas.save(out, optimize=True)
    return out


def render_02_before_after_stories(gpu: RapidRawGpuRunner) -> Path:
    """Two stacked full-width Default AgX vs One-Click Film Preset diptychs."""
    W = 1920
    margin = 48
    gutter = 24
    card_w = (W - 2 * margin - gutter) // 2  # 900
    img_w = card_w - 28  # 872
    img_h = 581  # exact 3:2
    card_h = 14 + img_h + 84  # 679
    row_gap = 34
    H = 172 + 2 * card_h + row_gap + 44

    canvas = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(canvas)
    top_y = draw_header(
        draw,
        W,
        margin,
        "Before & After  ·  Zero Local Edits",
        "From Flat Digital RAW to Silver-Gelatin Print",
        "Left: Default RapidRAW AgX baseline  ·  Right: One-click film preset with exposure untouched.",
        "DIRECT VULKAN GPU EXPORT",
    )

    default_adj = {"toneMapper": "agx", "monochromeEnabled": True}
    rows = [
        (
            "7817021369.dng",
            "Subway Platform · ISO 1250",
            "24-fuji-neopan-400-shinjuku-hard",
            "Folder 5 · Japanese Hard Print",
            "Fuji Neopan 400 (Shinjuku Hard)",
            "Obsidian shadow anchor, electric rail highlights, tight subtle grain",
            "ONE-CLICK PRESET",
        ),
        (
            "02_desert_sun_iso160.dng",
            "Harsh Desert Sun · ISO 160",
            "23-fuji-neopan-ss-100-seagull",
            "Folder 5 · Showa Documentary Print",
            "Fuji Neopan SS 100 (Seagull G-4)",
            "Lacquer-deep blacks, luminous sky separation, razor GR lens acutance",
            "ONE-CLICK PRESET",
        ),
    ]

    for r_idx, (dng, scene_label, slug, tag, title, sub, pill) in enumerate(rows):
        base_im = export_single_dng(gpu, dng, default_adj, f"ba_base_{r_idx}")
        film = FILMS_BY_SLUG[slug]
        film_im = export_single_dng(gpu, dng, build_preset(film)["adjustments"], f"ba_film_{slug}")

        cy = top_y + r_idx * (card_h + row_gap)
        draw_photo_card(
            canvas,
            draw,
            margin,
            cy,
            card_w,
            img_h,
            base_im,
            f"Before  ·  {scene_label}",
            "Default RapidRAW AgX",
            "Unprocessed digital monochrome baseline (no film curve or grain)",
            "BASELINE RAW",
            accent_tag=False,
        )
        draw_photo_card(
            canvas,
            draw,
            margin + card_w + gutter,
            cy,
            card_w,
            img_h,
            film_im,
            f"After  ·  {tag}",
            title,
            sub,
            pill,
            accent_tag=True,
        )

    out = SHOWCASE_DIR / "02-before-after-stories.png"
    canvas.save(out, optimize=True)
    return out


def render_03_grain_100pct(gpu: RapidRawGpuRunner) -> Path:
    """2x2 crisp 200% native 6K pixel loupe showing 4 iconic silver grain architectures."""
    W = 1920
    margin = 48
    gutter = 28
    card_w = (W - 2 * margin - gutter) // 2  # 898
    img_w = card_w - 28  # 870
    img_h = 520
    card_h = 14 + img_h + 84  # 618
    H = 172 + 2 * card_h + gutter + 44

    # Crop exact native 435x260 pixels -> exact 2x NEAREST to 870x520 (zero blur!)
    # Centered on the portrait window frame + luminous backlit sky/skin boundary OR wild horse silhouette + sky.
    # Let's check desert wild horses (02_desert_sun_iso160.dng, 6192x4128):
    # First inspect the horse head silhouette region cleanly using the Tech Pan export!
    canvas = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(canvas)
    top_y = draw_header(
        draw,
        W,
        margin,
        "Emulsion Granularity  ·  Native 6192 × 4128 Sensor",
        "True 35mm Silver Grain — 200% Pixel Loupe",
        "Exact 435 × 260 native pixel slice (2× nearest-neighbor, zero smoothing) — calibrated to Kodak & Ilford RMS datasheets.",
        "RMS 4 → RMS 28",
    )

    specs = [
        (
            "21-kodak-technical-pan",
            "Virtually Grainless · Micro-Emulsion",
            "Kodak Technical Pan 2415",
            "320 lp/mm porcelain-smooth continuous tones — razor lens detail",
            "RMS 4",
        ),
        (
            "11-fuji-acros-100",
            "Ultra-Fine Modern · Tabular T-Grain",
            "Fujifilm Neopan Acros 100 II",
            "Tight, silky Sigma grain structure — modern Japanese precision",
            "RMS 7",
        ),
        (
            "01-kodak-tri-x-400",
            "Classic 35mm · Cubic Silver Halide",
            "Kodak Tri-X 400",
            "Crisp, organic midtone bite — unmistakable photojournalism texture",
            "RMS 17",
        ),
        (
            "09-ilford-delta-3200",
            "High-Speed · Nocturnal Silver Storm",
            "Ilford Delta 3200",
            "Bold, sculptural high-ISO popcorn grain with smoky shadow floor",
            "RMS 28",
        ),
    ]

    # Export all 4 full-res 6192x4128 frames on 02_desert_sun_iso160.dng
    full_ims: list[Image.Image] = []
    for slug, _, _, _, _ in specs:
        film = FILMS_BY_SLUG[slug]
        im = export_single_dng(gpu, "02_desert_sun_iso160.dng", build_preset(film)["adjustments"], f"grain_{slug}")
        full_ims.append(im)

    # Locate the rearing horse's head & neck silhouette against open sky in full_ims[0]
    # Ignore the lens-vignette outer 18% margin so we lock onto the horse head (x ~ 20..36%, y ~ 30..58%)
    arr = np.asarray(full_ims[0].convert("L"), dtype=np.float32)
    h, w = arr.shape  # 4128 x 6192
    y_min, y_max = int(h * 0.28), int(h * 0.60)
    x_min, x_max = int(w * 0.18), int(w * 0.36)
    sub = arr[y_min:y_max, x_min:x_max]
    dark_ys, dark_xs = np.where(sub < 38)
    crop_w, crop_h = 435, 260
    if len(dark_ys) > 0:
        top_idx = int(np.argmin(dark_ys))
        tip_y = y_min + int(dark_ys[top_idx])
        tip_x = x_min + int(dark_xs[top_idx])
        # Put the horse head in the lower-left third and leave ~65% open smooth Zone V sky to top/right
        x0 = max(0, min(w - crop_w, tip_x - 155))
        y0 = max(0, min(h - crop_h, tip_y - 110))
    else:
        x0, y0 = 1520, 1420
    print(f"  [Grain Loupe] Native 6K crop box on 02_desert_sun_iso160.dng: ({x0}, {y0}) -> ({x0 + crop_w}, {y0 + crop_h})")

    for idx, ((slug, tag, title, sub_txt, pill), full_im) in enumerate(zip(specs, full_ims)):
        crop = full_im.crop((x0, y0, x0 + crop_w, y0 + crop_h))
        loupe = crop.resize((img_w, img_h), Image.Resampling.NEAREST)
        row, col = divmod(idx, 2)
        cx = margin + col * (card_w + gutter)
        cy = top_y + row * (card_h + gutter)
        draw_photo_card(canvas, draw, cx, cy, card_w, img_h, loupe, tag, title, sub_txt, pill)

    out = SHOWCASE_DIR / "03-grain-100pct.png"
    canvas.save(out, optimize=True)
    return out


def render_04_darkroom_toning(gpu: RapidRawGpuRunner) -> Path:
    """2x2 large fine-art toned landscape prints + compact 6-toner OKLab gradient swatch bar."""
    W = 1920
    margin = 48
    gutter = 28
    card_w = (W - 2 * margin - gutter) // 2  # 898
    img_w = card_w - 28  # 870
    img_h = 580  # exact 3:2
    card_h = 14 + img_h + 84  # 678
    swatch_panel_h = 144
    H = 172 + 2 * card_h + gutter + 32 + swatch_panel_h + 44

    canvas = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(canvas)
    top_y = draw_header(
        draw,
        W,
        margin,
        "Folder 6  ·  Stackable OKLab Paper Toners  ·  Non-Destructive Overlay",
        "Layer Authentic Darkroom Paper Toning Over Any Film",
        "Zero impact on your active film curve or grain — dial chemical dilution 0–100% with RapidRAW's Preset Intensity slider.",
        "6 STACKABLE TONERS",
    )

    base_film = FILMS_BY_SLUG["01-kodak-tri-x-400"]
    base_adj = build_preset(base_film)["adjustments"]
    toners_by_slug = {t["slug"]: t for t in DARKROOM_TONERS}

    specs = [
        (
            None,
            "Base Print · Kodak Tri-X 400",
            "Neutral Silver Gelatin",
            "Un-toned archival fiber baseline — pure neutral silver blacks & whites",
            "NO TONER",
            False,
        ),
        (
            "t01-selenium-fiber",
            "T01 · Archival Gallery Standard",
            "Selenium Fiber",
            "Deep plum-black Dmax deepening with whisper-warm baryta highlights",
            "STACKABLE TOOL",
            True,
        ),
        (
            "t02-warmtone-chlorobromide",
            "T02 · Exhibition Fiber Paper",
            "Warmtone Chlorobromide",
            "Creamy ivory paper base & rich chocolate-umber shadows",
            "STACKABLE TOOL",
            True,
        ),
        (
            "t04-split-selenium-warmtone",
            "T04 · Dual-Bath Split Tone",
            "Split-Tone Selenium + Warm Fiber",
            "Cool eggplant-plum shadows gliding into creamy warm highlights",
            "STACKABLE TOOL",
            True,
        ),
    ]

    for idx, (tslug, tag, title, sub_txt, pill, accent) in enumerate(specs):
        adj = dict(base_adj)
        if tslug is not None:
            adj.update(build_toner_preset(toners_by_slug[tslug])["adjustments"])
        im = export_single_dng(
            gpu,
            "03_landscape_river_iso160.dng",
            adj,
            f"tone_{tslug or 'neutral'}",
            keep_rgb=True,
        )
        row, col = divmod(idx, 2)
        cx = margin + col * (card_w + gutter)
        cy = top_y + row * (card_h + gutter)
        draw_photo_card(canvas, draw, cx, cy, card_w, img_h, im, tag, title, sub_txt, pill, accent_tag=accent)

    # Bottom bar: All 6 Stackable Toners Included (real OKLab tonal gradients)
    bar_y = top_y + 2 * card_h + gutter + 32
    bar_w = W - 2 * margin
    draw.rounded_rectangle(
        [margin, bar_y, margin + bar_w, bar_y + swatch_panel_h],
        radius=10,
        fill=CARD_BG,
        outline=CARD_BORDER,
        width=1,
    )
    tracked_text(
        draw,
        (margin + 22, bar_y + 18),
        "ALL 6 STACKABLE DARKROOM TONERS INCLUDED  ·  OKLAB SHADOW-TO-HIGHLIGHT RAMPS",
        F_SECTION,
        ACCENT,
        tracking=1,
    )

    sw_gap = 18
    sw_pad_x = 22
    sw_w = (bar_w - 2 * sw_pad_x - 5 * sw_gap) // 6
    sw_h = 44
    sw_y = bar_y + 48

    short_labels = [
        ("T01 · Selenium Fiber", "Plum-black archival"),
        ("T02 · Warmtone Fiber", "Creamy chlorobromide"),
        ("T03 · Archival Sepia", "Restrained sulfide"),
        ("T04 · Split-Tone", "Cool lows · warm highs"),
        ("T05 · Gold Chloride", "Cool slate blue-black"),
        ("T06 · Cyanotype", "Prussian blue rag"),
    ]

    ramp_1d = np.linspace(0.03, 0.97, sw_w, dtype=np.float32)
    ramp_2d = np.broadcast_to(ramp_1d[None, :], (sw_h, sw_w)).copy()

    for idx, (t, (lbl, desc)) in enumerate(zip(DARKROOM_TONERS, short_labels)):
        sx = margin + sw_pad_x + idx * (sw_w + sw_gap)
        tinted = apply_monochrome_toning(ramp_2d, t["toning"])
        sw_im = Image.fromarray(np.clip(tinted * 255.0 + 0.5, 0, 255).astype(np.uint8), mode="RGB")
        canvas.paste(sw_im, (sx, sw_y))
        draw.rectangle([sx, sw_y, sx + sw_w - 1, sw_y + sw_h - 1], outline=IMG_BORDER, width=1)
        draw.text((sx, sw_y + sw_h + 10), lbl, fill=TEXT_PRI, font=F_SWATCH)
        draw.text((sx, sw_y + sw_h + 30), desc, fill=TEXT_SEC, font=F_SWATCH_SUB)

    out = SHOWCASE_DIR / "04-darkroom-toning.png"
    canvas.save(out, optimize=True)
    return out


def main() -> None:
    binary = shutil.which("rapidraw")
    if not binary:
        raise SystemExit("ERROR: `rapidraw` binary not found in PATH.")

    gpu = RapidRawGpuRunner(binary)
    try:
        print("Rendering 4 editorial storefront showcase plates via RapidRAW v1.7.2 GPU...", flush=True)
        for fn in (
            render_01_hero_four_voices,
            render_02_before_after_stories,
            render_03_grain_100pct,
            render_04_darkroom_toning,
        ):
            out = fn(gpu)
            sz_mb = out.stat().st_size / (1024 * 1024)
            print(f"  [OK] {out.relative_to(REPO)} ({sz_mb:.2f} MB)", flush=True)
    finally:
        gpu.close()


if __name__ == "__main__":
    main()
