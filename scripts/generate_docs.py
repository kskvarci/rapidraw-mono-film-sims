#!/usr/bin/env python3
"""Generates all 12 standardized scientific film dossiers, samples/MANIFEST.md, and README.md.

Reads single-source-of-truth data from:
  - scripts/film_catalog.py
  - data/validation_metrics.json
  - samples/gr4m-dpreview/catalog.json
  - samples/real-film-scans/sources.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from film_catalog import FILMS, FILMS_BY_SLUG

METRICS = json.loads((REPO / "data" / "validation_metrics.json").read_text())
SCANS = json.loads((REPO / "samples" / "real-film-scans" / "sources.json").read_text())
DPREVIEW = json.loads((REPO / "samples" / "gr4m-dpreview" / "catalog.json").read_text())

SCENE_LABELS = [
    ("portrait", "Portrait / Window (ISO 320)"),
    ("desert", "Harsh Desert Sun (ISO 160)"),
    ("river", "River & Rock (ISO 160)"),
    ("street", "Architectural Louvers (ISO 320)"),
    ("studio", "Studio High-DR (ISO 500)"),
    ("subway", "Subway Platform (ISO 1250)"),
    ("night", "Night Neon Puddle (ISO 12800)"),
]

# Hand-crafted scientific narratives per film stock (history, crystal physics, darkroom behavior, GR4M field tips)
NARRATIVES: dict[str, dict[str, str]] = {
    "01-kodak-tri-x-400": {
        "era": "1954-present (modernized 2002 as 400TX)",
        "grain_type": "Classic cubic silver halide (double-coated broad-latitude emulsion)",
        "chemistry": "Kodak D-76 (stock, 6.75 min @ 20 C, CI = 0.56)",
        "physics": (
            "Kodak Tri-X 400 (400TX) is the defining photojournalistic emulsion of the second half of the 20th century. "
            "Its classic cubic silver-halide crystals exhibit a broad grain-size distribution: large sensitive grains carry the "
            "toe speed while smaller grains fill out the upper scale. When enlarged through a classic condenser enlarger "
            "(Callier Q = 1.15), light scattering off metallic silver clumps adds selective midtone and highlight punch while "
            "dropping Zone II-III shadows decisively toward rich paper D-max. Kodak F-4017 lists an RMS granularity of 17 "
            "(diffuse, 48 um aperture) and resolving power of 50 lpmm (1.6:1) / 100 lpmm (1000:1) — producing Tri-X's unmistakable "
            "tactile, clumped 35mm grit and energetic edge acutance."
        ),
        "field_notes": (
            "- **Signature look:** Punchy midtone micro-contrast, crisp luminous Zone VIII-IX peaks, decisive deep shadows, and tactile 35mm clumped grain.\n"
            "- **Best subjects on GR IV Monochrome:** Street reportage, environmental portraits, high-contrast sunlight, architectural shadow geometry.\n"
            "- **Contrast vs family peers:** Punchier midtone IQR and deeper shadows than Ilford HP5 Plus 400; noticeably grittier and more expressive than Kodak T-Max 400; less forgiving in blown speculars than Ilford XP2 Super 400."
        ),
    },
    "02-ilford-hp5-plus-400": {
        "era": "1976 (HP5) / 1989-present (HP5 Plus)",
        "grain_type": "Classic cubic silver halide (wide-latitude twin-emulsion)",
        "chemistry": "Ilford ID-11 / Ilfotec HC (stock, G-bar = 0.62)",
        "physics": (
            "Ilford HP5 Plus 400 is the quintessential open-shadow, malleable 400-speed reportage stock. Compared with Tri-X, "
            "its official Ilford characteristic curve exhibits a gentler midtone gradient (G-bar = 0.62) and a longer, more "
            "gradual straight line extending deep into both shadow toe and highlight shoulder. Printed on Ilford Multigrade "
            "Grade 2.0 diffusion paper (Q = 1.00), HP5+ preserves generous shadow texture in Zone II-III and compresses bright "
            "speculars smoothly without hard clipping. Its grain (RMS ~16) is slightly more uniform salt-and-pepper than Tri-X's "
            "clumpier silver aggregates."
        ),
        "field_notes": (
            "- **Signature look:** Open, readable Zone II-III shadows, gentle malleable midtones, smooth highlight protection (0.00% clip even on the harsh Studio High-DR window test), and classic 400-speed grain.\n"
            "- **Best subjects on GR IV Monochrome:** Overcast documentary work, mixed window/interior light, candid portraits where shadow detail matters, or as a forgiving base for custom dodging/burning.\n"
            "- **Contrast vs family peers:** More open shadows and gentler contrast than Tri-X 400; grittier and more organic than T-Max 400; slightly livelier silver texture than XP2 Super 400."
        ),
    },
    "03-ilford-xp2-super-400": {
        "era": "1980 (XP1) / 1991 (XP2) / 1998-present (XP2 Super)",
        "grain_type": "Chromogenic C-41 dye-cloud (silver bleached out completely)",
        "chemistry": "Standard C-41 color negative process",
        "physics": (
            "Ilford XP2 Super 400 is unique among classic monochrome stocks: it is a C-41 chromogenic film in which developed "
            "silver is chemically bleached and fixed away, leaving behind an image formed exclusively by translucent organic "
            "dye clouds. Because dye clouds scatter far less light than metallic silver crystals, XP2 exhibits virtually no "
            "Callier effect (Q = 1.00), extraordinarily fine effective granularity (~8.5 RMS, nearly half that of silver 400-speed "
            "stocks), and an iconic, non-clipping highlight shoulder that actually gets finer-grained as exposure increases. "
            "Our v1-to-v2 multi-lighting audit confirmed that pairing XP2's steeper lower-midtone C-41 toe with Grade 2.0 diffusion "
            "paper yields velvety blacks without crushing Zone II-III shadows."
        ),
        "field_notes": (
            "- **Signature look:** Silky, glow-kissed highlights that refuse to clip (0.00% white clip across all 7 test scenes), smooth skin transitions, rich velvety blacks, and ultra-fine organic dye-cloud texture.\n"
            "- **Best subjects on GR IV Monochrome:** Window-lit portraits, backlit weddings/events, harsh midday sun where silver stocks clip, and minimalist tones.\n"
            "- **Contrast vs family peers:** Nearly half the grain RMS of Tri-X and HP5+ at 400 speed; smoother, more romantic highlight glow than T-Max 400."
        ),
    },
    "04-ilford-fp4-plus-125": {
        "era": "1968 (FP4) / 1990-present (FP4 Plus)",
        "grain_type": "Classic fine cubic silver halide",
        "chemistry": "Ilford ID-11 / Ilfotec HC (G-bar = 0.62, straight-line gamma = 0.77)",
        "physics": (
            "Ilford FP4 Plus 125 is the benchmark medium-speed classic cubic-grain film — prized for five decades for its "
            "harmonious balance of fine grain (RMS 10), high resolving power (50/125 lpmm), and effortless exposure latitude. "
            "Digitizing the official Ilford Nov 2018 datasheet shows a remarkably graceful, sweeping toe and a controlled "
            "straight-line gradient (gamma = 0.77) that rolls smoothly into Zone VIII-IX highlights when paired with Ilford "
            "Multigrade Grade 1.75 diffusion paper. Unlike tabular films that can look clinical, FP4+ retains warm, sculptural "
            "midtone roundness."
        ),
        "field_notes": (
            "- **Signature look:** Balanced classic medium-speed gradation, fine tight cubic grain (Z5 RMS 6.98/255), natural shadow separation, and graceful highlight roll-off.\n"
            "- **Best subjects on GR IV Monochrome:** Daylight landscapes, architecture, studio portraits, travel photography where you want classic silver character without 400-speed grit.\n"
            "- **Contrast vs family peers:** Finer and tighter than HP5+ 400; warmer and less clinical than Kodak T-Max 100; slightly calmer and more open in the shadows than Ilford Pan F Plus 50."
        ),
    },
    "05-kodak-tmax-100": {
        "era": "1986-present (100TMX)",
        "grain_type": "Kodak T-Grain (flat tabular silver-halide crystals)",
        "chemistry": "Kodak D-76 (stock, 7.5 min @ 20 C, gamma = 0.69)",
        "physics": (
            "Introduced in 1986, Kodak T-Max 100 (100TMX) revolutionized black-and-white sensitometry by replacing chunky "
            "cubic crystals with flat, light-efficient T-Grain tabular crystals. The Kodak F-4016 PDF vector curve reveals "
            "one of the straightest characteristic lines ever engineered in silver film: crisp shadow separation straight off "
            "the toe, linear midtones, and unyielding highlight separation all the way up to D > 2.5. Its MTF exceeds 105% "
            "at 15 cycles/mm (chemical adjacency edge effects) with 63/200 lpmm resolving power and ultra-fine RMS 8 granularity."
        ),
        "field_notes": (
            "- **Signature look:** Razor-sharp architectural clarity, crisp deep blacks, linear silvery midtones, luminous unmuddied highlights, and virtually invisible ultra-fine grain (Z5 RMS 4.39/255).\n"
            "- **Best subjects on GR IV Monochrome:** Fine-art landscapes, architecture, product/still life, intricate textures where the GR IV Monochrome's CFA-free 26MP sensor shines.\n"
            "- **Contrast vs family peers:** Crisper, cleaner, and more linear than FP4+ 125 and Plus-X 125; marginally coarser and slightly punchier in midtones than Fuji Acros 100 II."
        ),
    },
    "06-ilford-pan-f-plus-50": {
        "era": "1968 (Pan F) / 1992-present (Pan F Plus)",
        "grain_type": "Ultra-fine slow-speed cubic silver halide",
        "chemistry": "Ilford ID-11 / Ilfotec HC (G-bar = 0.71, straight-line gamma = 0.83)",
        "physics": (
            "Ilford Pan F Plus 50 is the iconic slow-speed fine-art silver emulsion. Its tiny, uniform cubic crystals deliver "
            "extraordinary acutance (65/160 lpmm) and RMS ~7.5 grain, but its defining visual trait is its high inherent "
            "contrast (G-bar = 0.71, straight-line gamma = 0.83 on the Ilford Dec 2018 datasheet) paired with a short, crisp toe "
            "and luminous high-contrast highlight shoulder. Pan F+ produces rich, graphic, exhibition-print tonality with dense "
            "blacks and sculpted micro-contrast — demanding careful exposure in harsh light just like the real ISO 50 film."
        ),
        "field_notes": (
            "- **Signature look:** Rich, authoritative slow-speed contrast, deep ink blacks, gleaming highlight peaks, crisp micro-acutance, and ultra-fine grain (Z5 RMS 3.89/255).\n"
            "- **Best subjects on GR IV Monochrome:** Sculptural still life, overcast landscapes needing bite, architectural geometry, bright daylight portraiture.\n"
            "- **Contrast vs family peers:** Punchiest, most graphic slow-speed stock in the collection — noticeably higher contrast than FP4+ 125, T-Max 100, and Acros 100 II."
        ),
    },
    "07-kodak-plus-x-125": {
        "era": "1938-2011 (125PX classic daylight standard)",
        "grain_type": "Classic medium-speed cubic silver halide",
        "chemistry": "Kodak D-76 (stock, 5.5 min @ 20 C, gamma = 0.65)",
        "physics": (
            "Before its discontinuation in 2011, Kodak Plus-X Pan 125 (125PX) was Tri-X's refined daylight sibling — the "
            "quintessential American editorial, fashion, and studio portrait stock from the 1960s through the 2000s. Exact "
            "PDF vector extraction from Kodak Publication F-4018 reveals a gentler, slightly longer toe than T-Max 100 "
            "(protecting Zone II-III shadows smoothly) coupled with a luminous, classic S-curve midtone lift and a creamy "
            "condenser highlight glow. Its RMS 10 granularity and 50/125 lpmm resolution sit right beside FP4+, but with "
            "Kodak's signature livelier upper-midtone sparkle."
        ),
        "field_notes": (
            "- **Signature look:** Creamy vintage editorial tonality, open flattering shadows (`p25=16`), sparkling upper-midtone skin luminescence (`p99=246`), and classic fine cubic silver grain.\n"
            "- **Best subjects on GR IV Monochrome:** Classic daylight portraits, editorial street photography, sunlit architecture, timeless 1960s-90s documentary frames.\n"
            "- **Contrast vs family peers:** More luminous highlight snap than Ilford FP4+ 125; warmer, softer shadows and richer classic grain than Kodak T-Max 100; much finer and cleaner than Tri-X 400."
        ),
    },
    "08-kodak-tmax-400": {
        "era": "1986 / redesigned 2007-present (400TMY-2)",
        "grain_type": "Second-generation Kodak T-Grain (tabular crystals)",
        "chemistry": "Kodak D-76 (stock, 8 min @ 20 C, gamma = 0.71)",
        "physics": (
            "Kodak T-Max 400 (400TMY-2, redesigned in 2007) is widely regarded as the highest-performing 400-speed silver "
            "emulsion ever manufactured. Kodak Publication F-4043 documents an astonishing RMS granularity of 10 (matching "
            "classic 125-speed films like FP4+ and Plus-X!), 200 lpmm high-contrast resolving power, and an MTF curve peaking "
            "above 120% at 15 cycles/mm from developer edge-adjacency sharpening. Its vector D-log H curve is remarkably linear "
            "from deep shadows to bright highlights, yielding open, unmuddied Zone II-III detail and crisp modern silver tonality."
        ),
        "field_notes": (
            "- **Signature look:** Modern, razor-sharp 400-speed precision — tight fine tabular grain (Z5 RMS 7.20/255, matching 125-speed cubic films), open linear shadows (`p25=17`), and clean high-acutance micro-contrast.\n"
            "- **Best subjects on GR IV Monochrome:** Contemporary street photography, fast-moving reportage, crisp low-light interiors where you want speed without coarse Tri-X clumping.\n"
            "- **Contrast vs family peers:** Dramatically finer, tighter grain and straighter shadows than Tri-X 400 and HP5+ 400; crisper silver bite than XP2 Super 400."
        ),
    },
    "09-ilford-delta-3200": {
        "era": "1998-present (EI 3200 pushed from ISO 1000 core-shell)",
        "grain_type": "Large high-speed Core-Shell tabular silver halide",
        "chemistry": "Ilford Microphen / Ilfotec DD-X 1+4 (9 min @ 20 C, gamma = 0.57, D_min = 0.32)",
        "physics": (
            "Ilford Delta 3200 Professional is actually a true ISO ~1000 Core-Shell emulsion engineered explicitly to survive "
            "aggressive development to EI 3200-6400 in low-contrast artificial and nocturnal light. Digitizing the Ilford Nov 2018 "
            "datasheet exposes its two defining physical signatures: (1) an elevated base-plus-fog density (D_min = 0.32) combined "
            "with a remarkably soft straight-line gradient (gamma = 0.57), producing lifted, smoky charcoal shadows and gentle, "
            "non-clipping highlights; and (2) huge, unmistakable popcorn silver-halide grain (RMS ~28, 32/70 lpmm resolving power) "
            "that turns shadows and midtones into impressionistic atmospheric texture."
        ),
        "field_notes": (
            "- **Signature look:** Smoky, lifted charcoal black floor (`y@0 = 11.5`), velvety non-clipping highlights (`0.00%` clip on Studio High-DR), and large, cinematic popcorn grain (Z5 RMS 17.58/255).\n"
            "- **Best subjects on GR IV Monochrome:** Late-night street scenes, concerts, dimly lit bars/subways, moody high-ISO portraits (pairs beautifully with GR4M ISO 3200-16000 frames).\n"
            "- **Contrast vs family peers:** Far softer, smokier, and more atmospheric than Tri-X Pushed +2 (EI 1600) — lifted shadows vs Tri-X Push's crushed graphic ink blacks."
        ),
    },
    "10-kodak-trix-400-pushed-1600": {
        "era": "1960s-present (classic +2 stop press/street push)",
        "grain_type": "Classic cubic silver halide (extended development clumping)",
        "chemistry": "Kodak D-76 (stock, 12 min @ 20 C, gamma = 0.82, -1.4 EV underexposure)",
        "physics": (
            "Rating Tri-X 400 at EI 1600 and pushing development two stops (modeled directly from Kodak F-4017 p. 8 vector curve "
            "#20: D-76 12 min, straight-line gamma = 0.82 with a -1.4 EV toe shift) is the defining visual language of Daido "
            "Moriyama, Garry Winogrand's night frames, and 1970s wire-service photojournalism. Because push processing cannot "
            "recover shadow photons below the film's threshold speed, Zone II-III shadows drop sharply into deep graphic black "
            "while extended development drives Zone VI-VIII highlights steeply upward and swells metallic silver clumps to ~24 RMS."
        ),
        "field_notes": (
            "- **Signature look:** High-drama, graphic 'are-bure-boke' street contrast — crushed inky shadows (`p25=3`), searing luminous highlights (`IQR=151`), pronounced silver clumping (Z5 RMS 15.72/255), and gritty edge bite.\n"
            "- **Best subjects on GR IV Monochrome:** High-energy street photography, nocturnal neon/headlights, rainy reflections, stark graphic silhouettes.\n"
            "- **Contrast vs family peers:** Dramatic opposite of Ilford Delta 3200 — instead of smoky lifted shadows, Tri-X +2 delivers ruthless graphic black-and-white punch."
        ),
    },
    "11-fuji-acros-100": {
        "era": "2000 (Acros 100) / 2019-present (Neopan 100 Acros II)",
        "grain_type": "Fujifilm Super Fine-SIGMA tabular crystals (orthopanchromatic)",
        "chemistry": "Kodak D-76 (stock, 7 min @ 20 C, gamma = 0.73, ultra-clear base D_min = 0.06)",
        "physics": (
            "Fujifilm Neopan 100 Acros II holds the crown for the finest grain of any ISO 100 black-and-white film ever "
            "commercialized: an official RMS granularity of just 7 and 60/200 lpmm resolving power, built on Fujifilm's "
            "Super Fine-SIGMA crystal architecture and an ultra-clear PET base (D_min = 0.06). Digitizing the Fujifilm 2020 "
            "datasheet reveals a clean, deeply anchored toe (silky deep blacks without muddiness), brisk modern midtone "
            "separation (gamma = 0.73), and crisp yet graceful highlight roll-off. Note: Acros's famous orthopanchromatic "
            "spectral dip in deep red cannot be replicated on a monochrome sensor without a physical cyan/green lens filter — "
            "our preset accurately captures its tonal curve, ultra-clear black anchor, and silky micro-grain."
        ),
        "field_notes": (
            "- **Signature look:** Ultra-clean, velvety fine-art precision — the finest grain in the entire 12-film catalog (Z5 RMS 3.45/255), clean deep blacks, silky highlight gradients, and jewel-like detail.\n"
            "- **Best subjects on GR IV Monochrome:** Night long exposures (Acros's legendary reciprocity hallmark), minimalist architecture, fine-art landscapes, studio portraits. Pair with a physical green/yellow-green filter on the GR IV Monochrome to echo Acros's orthopanchromatic red-channel darkening.\n"
            "- **Contrast vs family peers:** Finer grain and silkier highlight roll-off than Kodak T-Max 100; cleaner, deeper blacks and dramatically finer texture than Ilford FP4+ 125."
        ),
    },
    "12-kodak-double-x-5222": {
        "era": "1959-present (Hollywood 35mm motion-picture negative)",
        "grain_type": "Classic cinema cubic silver halide (EI 250 daylight / EI 200 tungsten)",
        "chemistry": "Kodak D-96 motion-picture developer (6.5 min @ 21 C, gamma = 0.66) -> Kodak 2302 Release Positive print",
        "physics": (
            "Kodak Eastman Double-X 5222 is living cinema history — unchanged in spirit since 1959 and used on *Raging Bull*, "
            "*Schindler's List*, *Casino Royale* (opening), *The Lighthouse*, and *Oppenheimer*. Exact PDF vector extraction "
            "from Kodak Publication H-1-5222 (p. 2 vector #24) shows a classic, long-toed cinema negative (gamma = 0.66 in D-96). "
            "Crucially, cinema negatives are NOT printed on soft portrait paper: they are contact-printed onto high-contrast "
            "**Kodak 2302 Fine Grain Release Positive** film (gamma ~2.45 equivalent) for theatrical projection! That cascade "
            "creates Double-X's unforgettable silver-screen signature: rich, velvety cinema-noir shadows, sculpted luminous "
            "midtones, organic medium-coarse 250-speed grain (RMS 14), and pronounced highlight halation/bloom (`glowAmount: 9`) "
            "echoing cinema stock hand-spooled without remjet backing."
        ),
        "field_notes": (
            "- **Signature look:** Authentic 35mm theatrical silver-screen noir — deep dramatic cinema shadows (`p25=6`), glowing backlit halation (`glowAmount=9`), sculpted midtone contrast (`IQR=140`), and classic 1960s cinema grain (Z5 RMS 9.86/255).\n"
            "- **Best subjects on GR IV Monochrome:** Atmospheric street photography, moody backlit portraits, nighttime cinema frames, dramatic indoor window light.\n"
            "- **Contrast vs family peers:** Richer shadow depth and stronger cinema highlight glow than Tri-X 400; more nuanced midtone gradation and less extreme highlight clip than Tri-X Pushed +2."
        ),
    },
}


def write_film_dossier(film: dict[str, Any]) -> None:
    slug = film["slug"]
    m = METRICS["films"][slug]
    nar = NARRATIVES[slug]
    ov = film["overrides"]
    z5 = m["grain_z5"]
    scan_block = SCANS.get(film["scan_slug"], {})
    scans = scan_block.get("scans", [])

    # 12-knot curve table
    knots_rows = "\n".join(
        f"| `{pt['x']:5.1f}` | `{pt['y']:5.1f}` | `{pt['y'] - pt['x']:+5.1f}` |"
        for pt in film["luma"]
    )

    # 7-scene validation table
    scene_rows = []
    for skey, slabel in SCENE_LABELS:
        st = m["scenes"][skey]
        agx = METRICS["default_agx"][skey]
        scene_rows.append(
            f"| {slabel} | `{st['p5']:.0f}` (`{agx['p5']:.0f}`) | `{st['p25']:.0f}` (`{agx['p25']:.0f}`) "
            f"| `{st['p50']:.0f}` (`{agx['p50']:.0f}`) | `{st['p99']:.0f}` (`{agx['p99']:.0f}`) "
            f"| `{st['iqr']:.0f}` (`{agx['iqr']:.0f}`) | `{st['pct_white']:.2f}%` |"
        )
    scene_table = "\n".join(scene_rows)

    # Multi-source real 35mm scans table
    scan_rows = []
    for i, sc in enumerate(scans, 1):
        st = sc["stats"]
        url = sc["page_url"]
        scan_rows.append(
            f"| {i} | `{sc['platform']}` | {sc['author']} | `{sc['license']}` "
            f"| `{st['p5']:.0f}` / `{st['p25']:.0f}` / `{st['p50']:.0f}` / `{st['p99']:.0f}` | `{st['iqr']:.0f}` "
            f"| [Source]({url}) |"
        )
    scans_table = "\n".join(scan_rows)

    peer_links = ", ".join(
        f"[{FILMS_BY_SLUG[p]['name']}](./{p}.md)" for p in film["peers"]
    )

    md = f"""# {film['num']:02d}. {film['name']}

**Preset file:** [`presets/{slug}.json`](../../presets/{slug}.json)
**Family:** {film['family']}  |  **Era:** {nar['era']}
**Family peers:** {peer_links}

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | {film['datasheet_ref']} |
| **Emulsion / Grain Architecture** | {nar['grain_type']} |
| **Reference Chemistry** | {nar['chemistry']} |
| **Darkroom Print Model** | {film['paper_model']} |
| **Datasheet RMS Granularity** | `{film['rms_granularity']}` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `{film['resolving_power']}` |
| **Measured Simulation Z5 Grain** | `{z5['z5_rms_255']:.2f} / 255` RMS, `{z5['px_per_cycle_6k']:.2f} px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `{ov['clarity']}` · Structure `{ov['structure']}` · Glow `{ov['glowAmount']}` |
| **RapidRAW Grain Parameters** | Amount `{ov['grainAmount']}` · Size `{ov['grainSize']}` · Roughness `{ov['grainRoughness']}` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `{m['shoulder_slopes']}` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **{m['real_scans_count']} independent scans** from **{m['real_scans_unique_authors']} unique photographers** ({', '.join(f'{k}: {v}' for k, v in m['real_scans_platforms'].items())}) |

---

## 2. Historical Context & Emulsion Physics

{nar['physics']}

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`{film['paper_model']}`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![{film['name']} Transfer Curve](../../renders/films/{slug}/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
{knots_rows}

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![{film['name']} 6-Scene Lighting Contact Sheet](../../renders/films/{slug}/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
{scene_table}

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **{m['real_scans_count']} real 35mm negative scans** shot and scanned by **{m['real_scans_unique_authors']} independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![{film['name']} Real 35mm Scans and 100% Native Crops](../../renders/films/{slug}/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
{scans_table}

---

## 6. Field Notes for Ricoh GR IV Monochrome

{nar['field_notes']}
"""
    out = REPO / "docs" / "films" / f"{slug}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md)


def write_samples_manifest() -> None:
    dng_rows = []
    for fname, meta in sorted(DPREVIEW.items()):
        dng_rows.append(
            f"| `{fname}` | `ISO {meta['iso']}` | `f/{meta['fnumber']}` | `{meta['shutter']}s` "
            f"| `{meta['ev_comp']:+.1f} EV` | `{meta['black']}` / `{meta['white']}` | `{meta['baseline_ev']:+.4f} EV` |"
        )
    dng_table = "\n".join(dng_rows)

    scan_rows = []
    total_scans = 0
    all_authors = set()
    for film in FILMS:
        block = SCANS.get(film["scan_slug"], {})
        for sc in block.get("scans", []):
            total_scans += 1
            all_authors.add(f"{sc['platform']}:{sc['author']}")
            st = sc["stats"]
            scan_rows.append(
                f"| {film['name']} | `{sc['platform']}` | {sc['author']} | `{sc['license']}` "
                f"| `{st['width']}x{st['height']}` | `{sc['sha256'][:12]}` | [Link]({sc['page_url']}) |"
            )
    scan_table = "\n".join(scan_rows)

    md = f"""# Validation Sample Corpus & Provenance Manifest

Raw DNG camera files and third-party real-film scans are excluded from git (`.gitignore`) to keep the repository lightweight and strictly respect photographer copyrights. Every file used to calibrate and validate these 12 presets is fully documented below so anyone can reproduce the corpus independently.

---

## 1. Ricoh GR IV Monochrome RAW Test Corpus ({len(DPREVIEW)} DNGs)

**Source:** [DPReview Ricoh GR IV Monochrome Sample Gallery](https://www.dpreview.com/sample-galleries/4044106697/)
**Sensor:** 25.7 MP APS-C monochrome CMOS (no Bayer CFA), 14-bit LinearRaw DNG (`6224×4160` active area).

| Local Filename | ISO | Aperture | Shutter | Exposure Comp | Black / White Level | DNG `BaselineExposure` |
|---|---:|---:|---:|---:|---:|---:|
{dng_table}

---

## 2. Multi-Source Real 35mm Film Scan Archive ({total_scans} Scans · {len(all_authors)} Unique Photographers)

Harvested via [`scripts/fetch_multisource_scans.py`](../scripts/fetch_multisource_scans.py) from Creative Commons / public-domain sources across **Flickr** and **Wikimedia Commons** with automated monochrome neutrality verification, resolution filtering (`>= 800 px`), non-product-shot screening, and a strict **maximum of 1 scan per photographer per stock**.

| Film Stock | Platform | Photographer / Attribution | License | Dimensions | SHA-256 (prefix) | Original URL |
|---|---|---|---|---|---:|---|
{scan_table}
"""
    (REPO / "samples" / "MANIFEST.md").write_text(md)


def write_readme() -> None:
    total_scans = sum(SCANS.get(f["scan_slug"], {}).get("count", 0) for f in FILMS)
    all_authors = {
        f"{sc['platform']}:{sc['author']}"
        for f in FILMS
        for sc in SCANS.get(f["scan_slug"], {}).get("scans", [])
    }

    cat_rows = []
    for f in FILMS:
        slug = f["slug"]
        m = METRICS["films"][slug]
        ov = f["overrides"]
        z5 = m["grain_z5"]
        cat_rows.append(
            f"| {f['num']:02d} | **[{f['name']}](docs/films/{slug}.md)** | {f['family']} "
            f"| `{f['rms_granularity']}` | `{z5['z5_rms_255']:.1f}/255` (`{z5['px_per_cycle_6k']:.1f}px`) "
            f"| `{ov['grainAmount']}/{ov['grainSize']}/{ov['grainRoughness']}` "
            f"| {m['real_scans_count']} scans ({m['real_scans_unique_authors']} authors) "
            f"| [`{slug}.json`](presets/{slug}.json) |"
        )
    catalog_table = "\n".join(cat_rows)

    md = f"""# RapidRAW Classic B&W Film Simulations (Ricoh GR IV Monochrome)

Scientifically derived, empirically validated **1960s–2000s classic black-and-white film simulation presets** for **[RapidRAW](https://github.com/CyberTimon/RapidRAW) (v1.7.0+)**, calibrated specifically for the **Ricoh GR IV Monochrome** (14-bit LinearRaw monochrome DNG).

Every preset in this repository is derived from **primary manufacturer technical datasheets** (Kodak, Ilford, Fujifilm), cascaded through a physical **darkroom Jones-diagram paper model**, inverted analytically against RapidRAW's **AgX tone mapper**, tested across **18 real Ricoh GR IV Monochrome DNGs (ISO 160–25,600)**, and cross-checked against **{total_scans} real 35mm film negative scans from {len(all_authors)} independent photographers**.

> **Full scientific methodology:** See [`METHODOLOGY.md`](METHODOLOGY.md).
> **Sample provenance & attribution:** See [`samples/MANIFEST.md`](samples/MANIFEST.md).

---

## Visual Overview — All 12 Classic B&W Film Stocks

### Identical Ricoh GR IV Monochrome Portrait (ISO 320)
![All 12 Classic B&W Film Simulations on Ricoh GR IV Monochrome Portrait](renders/overview/all-12-portrait-grid.png)

### Sensitometric Scene EV → Display sRGB Transfer Curves
![All 12 Transfer Curves](renders/overview/all-12-transfer-curves.png)

### 100% Native 6224px Grain Ladder (Finest to Chunkiest)
![All 12 Film Grain Ladder at 100%](renders/overview/all-12-grain-ladder-100pct.png)

### High-Dynamic-Range Studio Window Stress Test (ISO 500)
![All 12 Film Simulations High-DR Stress Test](renders/overview/all-12-highdr-grid.png)

---

## The 12-Film Catalog

Click any film name to inspect its full scientific dossier (datasheet analysis, 12-knot curve, 6-scene lighting contact sheet, multi-source real 35mm scans, and 100% native pixel crops).

| # | Film Stock & Scientific Dossier | Family | Datasheet RMS | Measured Z5 Grain | RapidRAW Grain (A/S/R) | Real 35mm Reference | Preset File |
|---:|---|---|---:|---:|---:|---|---|
{catalog_table}

---

## Installation (RapidRAW v1.7.0+)

### Option A — One-Click Import inside RapidRAW (Recommended)
1. Download [`presets/bw-film-collection-import.json`](presets/bw-film-collection-import.json) (or any individual `presets/NN-*.json` file).
2. Open **RapidRAW** → **Presets** panel → **Import Presets** → select the JSON file.
3. All 12 presets appear cleanly under the **`B&W Film`** folder.

### Option B — Automated CLI Install (Linux / macOS)
```bash
python3 scripts/build_presets.py --install
```
This validates all 12 curves, builds fresh JSONs, and safely merges the `B&W Film` folder into `~/.local/share/io.github.CyberTimon.RapidRAW/presets/presets.json` without touching your other user presets.

### Switching Behavior
Every preset is a clean **style preset** (`presetType: "style"`, `includeMasks: false`, `includeCropTransform: false`):
- **Preserves** your frame-level **Exposure**, White Balance, Crop/Transform, Masks, Lens Profile, and AI Denoise.
- **Cleanly resets** curves, tone mapper (`agx`), clarity, structure, glow, grain, and monochrome mode so switching stocks never leaves stray adjustments behind.

---

## Why Calibrate Specifically for the Ricoh GR IV Monochrome?

1. **No Bayer CFA:** Every pixel captures full visible luminance directly; there is no RGB channel mixer to emulate film spectral sensitivity (use physical yellow/orange/red/green glass filters on the lens when desired, just as with real silver film).
2. **Dynamic DNG `BaselineExposure`:** The GR IV Monochrome shifts `BaselineExposure` from `-0.506 EV` at ISO 160 to `+0.494 EV` at ISO 320 and `+0.306 EV` at ISO 12,800–25,600. RapidRAW applies this automatically before tone mapping, so calibrating in post-AgX scene-referred space guarantees consistent film contrast across the entire ISO range.
3. **Native 6224px Grain Scaling:** RapidRAW scales procedural film grain relative to `min(W, H) / 1080`. All 12 grain recipes are calibrated specifically for the GR IV Monochrome's `6224×4160` active frame so 35mm grain particle size (`3.7–5.5 px/cycle`) and RMS amplitude match real 35mm darkroom prints and Frontier scans.

---

## Reproducing the Validation & Renders

All datasheets, digitized curves, shader simulator, preset builder, and contact-sheet generators live in this repository:

```bash
# 1. Digitize primary manufacturer PDF datasheets (vector extraction + 300 DPI verification)
python3 scripts/digitize_datasheets.py

# 2. Rebuild and validate all 12 RapidRAW v1.7.0 presets
python3 scripts/build_presets.py

# 3. Run full 12-film x 7-scene validation and regenerate all 40 proof artifacts
python3 scripts/validate_and_render.py

# 4. Regenerate all 12 dossiers, samples/MANIFEST.md, and README.md
python3 scripts/generate_docs.py
```

---

## Repository Layout

```text
rapidraw-film-sims/
├── README.md                              # Project overview & catalog
├── METHODOLOGY.md                         # Full scientific & engineering methodology
├── LICENSE                                # MIT License
├── presets/
│   ├── bw-film-collection-import.json     # One-click RapidRAW folder import (all 12 stocks)
│   ├── presets.json                       # Clean RapidRAW presets.json (B&W Film folder)
│   └── 01..12-*.json                      # Individual standalone RapidRAW presets
├── docs/
│   ├── TEMPLATE.md                        # Standardized scientific dossier schema
│   └── films/01..12-*.md                  # Complete per-film scientific dossiers
├── renders/
│   ├── overview/                          # 4 master 12-film comparison sheets
│   └── films/01..12-*/                    # Standardized 3-artifact proof pack per stock
├── data/
│   ├── datasheets/                        # Digitized D-log H curves (JSON) + manufacturer PDFs
│   └── validation_metrics.json            # Full 12-film x 7-scene quantitative telemetry
├── samples/
│   └── MANIFEST.md                        # Provenance for 18 DPReview DNGs + {total_scans} real 35mm scans
└── scripts/
    ├── film_catalog.py                    # Single source of truth for all 12 stocks
    ├── film_physics.py                    # AgX tone mapper & Jones-diagram cascade solver
    ├── rapidraw_sim.py                    # Faithful Python/NumPy replica of RapidRAW shader.wgsl
    ├── digitize_datasheets.py             # Reproducible PDF vector & image curve digitizer
    ├── fetch_multisource_scans.py         # Multi-source real-35mm scan harvester
    ├── build_presets.py                   # Strict validator, builder, and live installer
    ├── validate_and_render.py             # 7-scene validator & 40-image proof-pack renderer
    └── generate_docs.py                   # Dossier, manifest, and README generator
```

---

## License & Attribution

- Presets, scripts, methodology, and documentation are released under the **MIT License** ([`LICENSE`](LICENSE)).
- Manufacturer technical datasheets belong to Eastman Kodak Company, Harman Technology Ltd. (Ilford), and Fujifilm Corporation and are cited for educational sensitometric reference.
- Sample RAW files are © DPReview; third-party 35mm film reference scans remain the copyright of their respective photographers under Creative Commons licenses (full attribution in [`samples/MANIFEST.md`](samples/MANIFEST.md)).
"""
    (REPO / "README.md").write_text(md)


def main() -> None:
    for film in FILMS:
        write_film_dossier(film)
    write_samples_manifest()
    write_readme()
    print(f"[OK] Generated 12 scientific dossiers in docs/films/, samples/MANIFEST.md, and README.md!")


if __name__ == "__main__":
    main()
