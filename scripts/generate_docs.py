#!/usr/bin/env python3
"""Generates all 27 standardized scientific film dossiers, docs/darkroom-toning.md,
samples/MANIFEST.md, and README.md.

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

from film_catalog import (
    DARKROOM_TONERS,
    FILMS,
    FILMS_BY_SLUG,
    PRESET_GROUPS,
    TONING_FOLDER_NAME,
)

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
            "- **Signature look:** Balanced classic medium-speed gradation, fine tight cubic grain (Z5 RMS 7.05/255), natural shadow separation, and graceful highlight roll-off.\n"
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
            "- **Signature look:** Razor-sharp architectural clarity, crisp deep blacks, linear silvery midtones, luminous unmuddied highlights, and virtually invisible ultra-fine grain (Z5 RMS 4.49/255).\n"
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
            "- **Signature look:** Rich, authoritative slow-speed contrast, deep ink blacks, gleaming highlight peaks, crisp micro-acutance, and ultra-fine grain (Z5 RMS 3.99/255).\n"
            "- **Best subjects on GR IV Monochrome:** Sculptural still life, overcast landscapes needing bite, architectural geometry, bright daylight portraiture.\n"
            "- **Contrast vs family peers:** Punchiest classic slow-speed stock alongside Agfa APX 25 — noticeably higher contrast than FP4+ 125, T-Max 100, and Acros 100 II."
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
            "- **Signature look:** Creamy vintage editorial tonality, open flattering shadows (`p25=9`), sparkling upper-midtone skin luminescence (`p99=239` on portrait, `252` on High-DR), and classic fine cubic silver grain (Z5 RMS 7.57/255).\n"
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
            "- **Signature look:** Modern, razor-sharp 400-speed precision — tight fine tabular grain (Z5 RMS 7.27/255, matching 125-speed cubic films), open linear shadows (`p25=13`), and clean high-acutance micro-contrast.\n"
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
            "- **Signature look:** Smoky, lifted charcoal black floor (`y@0 = 7.0`), velvety non-clipping highlights (`0.00%` clip on Studio High-DR), and large, cinematic popcorn grain (Z5 RMS 17.88/255).\n"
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
            "- **Signature look:** High-drama, graphic 'are-bure-boke' street contrast — crushed inky shadows (`p25=2`), searing luminous highlights (`IQR=118–128`), pronounced silver clumping (Z5 RMS 16.46/255), and gritty edge bite.\n"
            "- **Best subjects on GR IV Monochrome:** High-energy street photography, nocturnal neon/headlights, rainy reflections, stark graphic silhouettes.\n"
            "- **Contrast vs family peers:** Dramatic opposite of Ilford Delta 3200 — instead of smoky lifted shadows, Tri-X +2 delivers ruthless graphic black-and-white punch; far grittier than the clean Japanese hard-print stocks (`23–27`)."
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
            "- **Signature look:** Ultra-clean, velvety fine-art precision — the finest grain of any ISO 100 stock in the catalog (Z5 RMS 3.49/255), clean deep blacks, silky highlight gradients, and jewel-like detail.\n"
            "- **Best subjects on GR IV Monochrome:** Night long exposures (Acros's legendary reciprocity hallmark), minimalist architecture, fine-art landscapes, studio portraits. Pair with a physical green/yellow-green filter on the GR IV Monochrome to echo Acros's orthopanchromatic red-channel darkening.\n"
            "- **Contrast vs family peers:** Finer grain and silkier highlight roll-off than Kodak T-Max 100; cleaner, deeper blacks and dramatically finer texture than Ilford FP4+ 125; smoother and gentler than its Grade 4 sister stock (`25-fuji-acros-100-hard-print`)."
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
            "- **Signature look:** Authentic 35mm theatrical silver-screen noir — deep dramatic cinema shadows (`p25=4`), glowing backlit halation (`glowAmount=9`), sculpted midtone contrast (`IQR=119–127`), and classic 1960s cinema grain (Z5 RMS 10.11/255).\n"
            "- **Best subjects on GR IV Monochrome:** Atmospheric street photography, moody backlit portraits, nighttime cinema frames, dramatic indoor window light.\n"
            "- **Contrast vs family peers:** Richer shadow depth and stronger cinema highlight glow than Tri-X 400; more nuanced midtone gradation and less extreme highlight clip than Tri-X Pushed +2."
        ),
    },
    "13-ilford-delta-100": {
        "era": "1992-present",
        "grain_type": "Ilford Core-Shell epitaxial tabular crystal silver halide",
        "chemistry": "Ilford ID-11 (stock, 8.5 min @ 20 C, G-bar = 0.65, gamma = 0.74)",
        "physics": (
            "Ilford Delta 100 Professional is HARMAN/Ilford's modern tabular answer to Kodak T-Max 100 — engineered using "
            "proprietary Core-Shell epitaxial crystal growth where an iodide-rich core is wrapped in a bromide-rich shell. "
            "Digitizing the official Ilford Nov 2018 datasheet (ID-11 8.5 min) shows an ultra-clean base+fog (`D_min = 0.09`), "
            "a crisp, smooth toe, and a brisk straight-line gradient (`gamma = 0.74`) that rolls slightly more gently at the "
            "top of the highlight scale than T-Max 100's razor-straight line. Its RMS 8 granularity and 63/200 lpmm resolving "
            "power rival T-Max 100 while preserving Ilford's signature creamy British midtone polish."
        ),
        "field_notes": (
            "- **Signature look:** Modern ultra-fine Core-Shell elegance (Z5 RMS 4.78/255), luminous creamy highlights (`p99=252` on Studio High-DR), clean velvety blacks, and crisp architectural detail.\n"
            "- **Best subjects on GR IV Monochrome:** Fine-art landscapes, studio portraits, architectural minimalism, high-detail daylight scenes.\n"
            "- **Contrast vs family peers:** Slightly smoother highlight shoulder and rounder midtone transition than Kodak T-Max 100; marginally livelier highlight sparkle than Fuji Acros 100 II; much finer grain than FP4+ 125."
        ),
    },
    "14-ilford-delta-400": {
        "era": "1990-present (redesigned 2001)",
        "grain_type": "Ilford Core-Shell epitaxial tabular crystal silver halide",
        "chemistry": "Ilford ID-11 (stock, 8 min @ 20 C, G-bar = 0.62, gamma = 0.69)",
        "physics": (
            "Ilford Delta 400 Professional bridges the gap between classic HP5 Plus 400 and Kodak T-Max 400. Its 2001 "
            "second-generation Core-Shell emulsion delivers tight RMS 11 granularity and 50/145 lpmm resolving power — "
            "noticeably finer and cleaner than HP5+ while retaining Ilford's beloved open-shadow poise. Digitizing the "
            "official Ilford Nov 2018 datasheet (ID-11 8 min) reveals a moderate straight-line gradient (`gamma = 0.69`) "
            "with a gentle, wide-latitude toe and a protective upper shoulder that handles backlit highlights gracefully."
        ),
        "field_notes": (
            "- **Signature look:** Clean, refined 400-speed versatility — tight Core-Shell grain (Z5 RMS 7.53/255), poised midtone separation, natural shadow detail, and forgiving highlight roll-off.\n"
            "- **Best subjects on GR IV Monochrome:** Everyday documentary, environmental portraiture, travel reportage, mixed indoor/outdoor light.\n"
            "- **Contrast vs family peers:** Cleaner and tighter grain than HP5+ 400 and Tri-X 400; warmer, slightly softer highlight shoulder than Kodak T-Max 400; less shadow crush than Fuji Neopan 400 Presto."
        ),
    },
    "15-kodak-tmax-p3200": {
        "era": "1988-2012, relaunched 2018-present (TMZ)",
        "grain_type": "Ultra-fast multi-speed Kodak T-Grain tabular silver halide",
        "chemistry": "Kodak T-Max Developer (1+4, 10 min @ 24 C, EI 3200, CI = 0.72, gamma = 0.82)",
        "physics": (
            "Kodak T-Max P3200 (TMZ) is Kodak's iconic multi-speed nocturnal photojournalism film — a native ISO ~800-1000 "
            "tabular T-Grain emulsion engineered explicitly for push processing to EI 1600, 3200, and 6400. Exact PDF vector "
            "extraction from Kodak Publication F-4001 (p. 12, T-Max Developer 10 min) shows an elevated high-speed base+fog "
            "(`D_min = 0.30`) paired with a surprisingly assertive tabular straight-line gradient (`gamma = 0.82`) and a "
            "protective highlight shoulder. Compared to Ilford Delta 3200's soft, huge popcorn grain (RMS 28), T-Max P3200 "
            "exhibits markedly crisper, denser RMS 18 tabular grain and noticeably punchier nocturnal contrast."
        ),
        "field_notes": (
            "- **Signature look:** Crisp, gritty tabular low-light punch — tighter, sharper RMS 18 grain (Z5 RMS 13.58/255) than Delta 3200, subtly lifted charcoal floor (`y@0=4.5`), and zero highlight clip (`0.00%` on Studio High-DR).\n"
            "- **Best subjects on GR IV Monochrome:** Night street photography, live music/jazz venues, dimly lit transit and interiors at ISO 3200-16000.\n"
            "- **Contrast vs family peers:** Tighter grain and crisper midtone snap than Ilford Delta 3200; far more shadow retention and highlight safety than Tri-X 400 Pushed +2."
        ),
    },
    "16-fuji-neopan-400": {
        "era": "1979-2013 (400PR iconic Japanese street classic)",
        "grain_type": "Fujifilm hybrid fine-grain silver halide (panchromatic)",
        "chemistry": "Kodak D-76 (stock, 8.75 min @ 20 C, G-bar = 0.65, gamma = 0.66)",
        "physics": (
            "Discontinued in 2013 and mourned by street photographers worldwide ever since, Fujifilm Neopan 400 Presto (400PR) "
            "combined Japanese high-acutance fine grain (RMS 12, 50/130 lpmm) with one of the most seductive S-curves in 400-speed "
            "history. Digitizing Fujifilm Data Sheet AF3-029E (p. 6, D-76 8.75 min) reveals a decisive, compact shadow toe that "
            "anchors blacks crisply without muddiness, followed by an electric, brisk midtone rise and a silky highlight shoulder. "
            "On the street, Presto delivered Tri-X's graphic authority with nearly the grain refinement of T-Max 400."
        ),
        "field_notes": (
            "- **Signature look:** Electric Japanese street contrast — deep graphic shadow anchor (`p25=3`), brisk expressive midtones (`IQR=120–128`), luminous clean highlights, and remarkably tight RMS 12 grain (Z5 RMS 8.57/255).\n"
            "- **Best subjects on GR IV Monochrome:** Candid Tokyo-style street photography, high-energy urban architecture, sunlit shadows, reportage.\n"
            "- **Contrast vs family peers:** Deeper shadow drop and finer grain than Kodak Tri-X 400; substantially punchier and darker in the shadows than Ilford HP5+ 400 and Delta 400."
        ),
    },
    "17-fuji-neopan-1600": {
        "era": "1986-2010 (1600SP cult available-light noir legend)",
        "grain_type": "High-speed Fujifilm low-fog fine-grain silver halide",
        "chemistry": "Kodak D-76 (stock, 5.25 min @ 20 C, G-bar = 0.65, gamma = 0.69)",
        "physics": (
            "Fujifilm Neopan 1600 Super Presto (1600SP) achieved cult status among documentary and concert photographers for doing "
            "what no other ultra-fast film could: delivering true EI 1600 low-light speed with astonishingly low base+fog "
            "(`D_min = 0.23`), remarkably tight RMS 16 grain (matching standard 400-speed HP5+!), and moody, high-drama shadows. "
            "Digitizing Fujifilm Data Sheet AF3-071E (p. 6, D-76 5.25 min) confirms its signature rapid development curve: a steep "
            "drop through the shadow toe into rich noir blacks (`p25=4`), luminous sculpted midtones, and a forgiving shoulder "
            "that tames bare tungsten bulbs and streetlamps (`0.03%` clip on Studio High-DR)."
        ),
        "field_notes": (
            "- **Signature look:** Sleek available-light noir — inkier shadows and dramatically finer, cleaner grain (Z5 RMS 11.10/255) than Delta 3200 or pushed Tri-X, with controlled nocturnal highlights.\n"
            "- **Best subjects on GR IV Monochrome:** Rainy night streets, jazz clubs, dimly lit cafes, dramatic available-light portraits.\n"
            "- **Contrast vs family peers:** Finer grain and deeper blacks than Kodak T-Max P3200 and Ilford Delta 3200; smoother highlight preservation than Tri-X 400 Pushed +2."
        ),
    },
    "18-agfa-apx-25": {
        "era": "1989-2001 (legendary Leverkusen ultra-slow classic)",
        "grain_type": "Ultra-fine classic Leverkusen cubic silver halide",
        "chemistry": "Agfa Refinal / Rodinal (6 min @ 20 C, gamma = 0.68)",
        "physics": (
            "Before Agfa-Gevaert ceased coating APX 25 in Leverkusen in 2001, Agfapan APX 25 was revered across Europe as the "
            "pinnacle of slow-speed classic cubic silver emulsions — the quintessential partner for Agfa Rodinal. Exact PDF vector "
            "extraction from Agfa Technical Data Sheet F-PF-E3 (p. 6) reveals a deep, sculptural shadow toe (`y@0=1.0`) paired with "
            "extraordinary upper-midtone brilliance (`x=166 -> y=184.4`, `x=194 -> y=224.6`) and razor-sharp micro-acutance "
            "(65/200 lpmm, RMS 7.0). Unlike flat modern tabular films, APX 25 produces a glowing, architectural silver sheen with "
            "chiseled edge contrast."
        ),
        "field_notes": (
            "- **Signature look:** Chiseled Germanic fine-art brilliance — velvety deep blacks, bold sculptural upper-midtones, crisp Rodinal-style edge acutance (`clarity=8, structure=12`), and ultra-fine RMS 7 grain (Z5 RMS 3.53/255).\n"
            "- **Best subjects on GR IV Monochrome:** Architecture, fine-art landscapes, studio still life, dramatic bright-daylight geometry.\n"
            "- **Contrast vs family peers:** Brighter, more chiseled upper-midtones than Fuji Acros 100 II and Kodak T-Max 100; slightly cleaner highlight polish than Ilford Pan F Plus 50; slightly more organic grain than Kodak Technical Pan."
        ),
    },
    "19-agfa-apx-100": {
        "era": "1989-2005 (original Leverkusen Agfapan APX 100)",
        "grain_type": "Classic Leverkusen medium-speed cubic silver halide",
        "chemistry": "Agfa Refinal / Rodinal 1+25 (6 min @ 20 C, gamma = 0.71)",
        "physics": (
            "The original Leverkusen-coated Agfa APX 100 (distinct from later Kentmere-coated rebadges) was Europe's beloved "
            "100-speed portrait, fashion, and travel film — famed for its classic tonal richness when paired with Rodinal 1+25 or "
            "Refinal. Exact PDF vector extraction from Agfa Technical Data Sheet F-PF-E3 (p. 6) reveals a noticeably more open, "
            "forgiving shadow toe than APX 25 (`p25=12` vs `6`), a smooth, authoritative midtone curve (`gamma = 0.71`), luminous "
            "Zone VIII highlights, and crisp classic cubic grain (RMS 9.0, 50/150 lpmm) with palpable silver texture."
        ),
        "field_notes": (
            "- **Signature look:** Classic European medium-speed poise — open expressive shadows (`p25=12`), balanced sculptural midtones, luminous highlights, and crisp RMS 9 cubic grain (Z5 RMS 6.32/255).\n"
            "- **Best subjects on GR IV Monochrome:** Natural-light portraits, European street and travel photography, daylight landscapes.\n"
            "- **Contrast vs family peers:** More open shadows and gentler contrast than Agfa APX 25; slightly crisper edge bite than Ilford FP4+ 125; warmer, more organic grain than Kodak T-Max 100."
        ),
    },
    "20-agfa-scala-200x": {
        "era": "1995-2005 (only commercial B&W reversal slide transparency)",
        "grain_type": "Direct-positive B&W silver-halide reversal transparency (clear PET base)",
        "chemistry": "Dedicated Agfa Scala 200x Reversal Process (D_max = 3.01, D_min = 0.067, gamma = -2.30)",
        "physics": (
            "Agfa Scala 200x occupies a category entirely of its own in photographic history: it was the only commercially "
            "processed black-and-white **reversal slide film**. Rather than cascading a negative onto reflective paper (`D_max ~ 2.1`), "
            "Scala creates a direct positive transparency on crystal-clear PET film with an astonishing transmissive density range "
            "from `D_min = 0.067` (pure clear highlights) down to **`D_max = 3.01`** (bottomless projector blacks — nearly 10× "
            "deeper optical density than fiber paper!). Exact PDF vector extraction of the descending reversal curve from Agfa "
            "Technical Data Sheet F-PF-E14 (p. 6, `gamma = -2.30`), mapped directly through slide transmittance `T = 10^-D`, "
            "reproduces Scala's unmistakable three-dimensional transparency pop: jet-black shadows (`y@0=0.0`, `p25=1`), dramatic "
            "sculpted midtones, razor-clean specular whites (`255.0`), and tight RMS 11 slide grain."
        ),
        "field_notes": (
            "- **Signature look:** Unmistakable B&W slide transparency depth — bottomless `D_max 3.01` projector blacks (`p25=1`), vivid direct-positive midtone presence (`IQR=121–129`), sparkling clear-base whites, and crisp RMS 11 grain (Z5 RMS 7.30/255).\n"
            "- **Best subjects on GR IV Monochrome:** High-impact street photography, sunlit architecture, dramatic portraiture, overcast scenes that come alive with slide-film punch. Meter carefully for highlights, just as with real slide film.\n"
            "- **Contrast vs family peers:** Deepest optical blacks among the 22 classic stocks — cleaner and sharper than Tri-X Pushed +2, with a unique direct-positive transparency presence distinct from negative-paper cascades."
        ),
    },
    "21-kodak-technical-pan": {
        "era": "1977-2004 (TP 2415 extended-red microfilm pictorial legend)",
        "grain_type": "Ultra-microfine extended-red panchromatic silver halide (Estar-AH base)",
        "chemistry": "Kodak Technidol Liquid Developer (9 min @ 20 C, EI 25, CI = 0.65)",
        "physics": (
            "Kodak Technical Pan 2415 (TP 2415) was originally designed for solar physics, photomicrography, and high-altitude "
            "surveillance — boasting an unmatched **320 lines/mm** resolving power and an RMS granularity **below 4** (so fine "
            "Kodak's standard diffuse densitometer could barely measure it!). Photographers discovered that developing Tech Pan at "
            "EI 25 in compensating **Kodak Technidol LC** tamed its native lith contrast down to a silky continuous-tone `CI = 0.65` "
            "(verified via exact PDF vector extraction from Kodak Publication P-255, p. 11). The result is porcelain-smooth, "
            "virtually grainless large-format clarity from a 35mm frame. Note: Tech Pan's extended red sensitivity (to 690 nm, "
            "which renders skies dramatic and smooths skin blemishes) can be echoed on the GR IV Monochrome by mounting a physical "
            "orange (#21) or light-red (#25) glass filter."
        ),
        "field_notes": (
            "- **Signature look:** Virtually grainless microfilm clarity (Z5 RMS 1.06/255 — lowest in the entire 27-film catalog!), porcelain-smooth linear continuous tones, deep crisp blacks, and razor-sharp micro-acutance (`clarity=9, structure=13`).\n"
            "- **Best subjects on GR IV Monochrome:** Fine-art landscapes, ultra-detailed architecture, macro/botanical studies, porcelain-skin portraits (add a physical orange/red lens filter to emulate Tech Pan's 690 nm extended-red response).\n"
            "- **Contrast vs family peers:** Virtually zero grain even compared to Fuji Acros 100 II and Agfa APX 25; smoother, less exaggerated highlight shoulder than Pan F+ 50 and APX 25; gentler pictorial tone curve than its HC-110 Hard sibling (`27-kodak-techpan-hc110-hard`)."
        ),
    },
    "22-fomapan-400-action": {
        "era": "1990s-present (Foma Bohemia, Hradec Králové, Czech Republic)",
        "grain_type": "Traditional thick-coated European cubic silver halide",
        "chemistry": "Ilford Microphen / Kodak D-76 (9 min @ 20 C, effective EI 250-320)",
        "physics": (
            "Coated in Hradec Králové using traditional mid-century European thick-emulsion silver-halide technology, Fomapan 400 "
            "Action is the last surviving affordable classic-recipe 400-speed film with genuine vintage quirks. Exact PDF vector "
            "extraction from Foma Bohemia's official Technical Data Sheet (p. 4, Microphen 9 min) reveals why Fomapan 400 looks "
            "unmistakably different from Kodak and Ilford: its true shadow speed sits closer to EI 250-320, producing an abrupt, "
            "graphic shadow toe that drops deep shadows quickly into dark charcoal (`p25=3`), followed by bold punchy midtones, "
            "an early protective highlight roll-off (`0.04%` clip on Studio High-DR), classic halation bloom (`glowAmount=8`), "
            "and gritty, nostalgic RMS 17.5 cubic grain."
        ),
        "field_notes": (
            "- **Signature look:** Authentic old-world Eastern European film grit — abrupt graphic shadows (`p25=3`), punchy nostalgic midtones, gentle halation-kissed highlights (`0.04%` clip on High-DR), and chunky RMS 17.5 cubic grain (Z5 RMS 12.10/255).\n"
            "- **Best subjects on GR IV Monochrome:** Gritty documentary, vintage-mood street frames, overcast industrial/urban textures, atmospheric portraits.\n"
            "- **Contrast vs family peers:** Heavier shadow drop and grittier texture than HP5+ 400; more vintage halation and gentler highlight ceiling than Kodak Tri-X 400; rougher and less modern than Fuji Neopan 400 Presto."
        ),
    },
    "23-fuji-neopan-ss-100-seagull": {
        "era": "1960s-2000s (classic Tokyo street & Oriental Seagull G-4 silver-gelatin printing)",
        "grain_type": "Fine Japanese cubic silver halide (clean midtone bite, low granularity)",
        "chemistry": "Fujidol / Kodak D-76 (20 °C, 6.5 min, CI ~0.62) printed on Oriental Seagull G-4 Fiber",
        "physics": (
            "Before the Provoke movement pushed 400-speed emulsions to brutal grain, Tokyo street masters like Shomei Tomatsu, "
            "Ikko Narahara, and classic Showa-era reportage photographers frequently paired medium-speed Fuji Neopan emulsions with "
            "Oriental New Seagull glossy fiber paper and semi-condenser enlargers (Callier Q = 1.09). Cascading the digitized "
            "Fujifilm Neopan D-log H curve through an Oriental Seagull G-4 (Grade 3.9) paper model with ICC Black-Point Compensation "
            "produces bold, obsidian-leaning Zone II-III blacks (`Z3 ~ 18`), an assertive ~70 sRGB/EV midtone slope, and luminous "
            "pearl highlights — all while keeping grain tight and refined (Z5 RMS 4.50/255) so the Ricoh GR IV Monochrome lens's "
            "micro-acutance shines unhindered."
        ),
        "field_notes": (
            "- **Signature look:** Clean, authoritative Tokyo street print — deep ink-black shadows, energetic ~70/EV midtone snap, clean luminous highlights, and fine controlled silver texture (`grainAmount=18`, Z5 RMS 4.50/255).\n"
            "- **Best subjects on GR IV Monochrome:** Everyday high-contrast street photography, sunlit alleyways, crisp architectural geometry, candid urban portraits.\n"
            "- **Contrast vs family peers:** Noticeably punchier and darker in the shadows than standard Fuji Neopan 400 Presto, yet far cleaner and smoother than Tri-X Pushed 1600; the most versatile daily driver among the 5 Japanese hard-print stocks."
        ),
    },
    "24-fuji-neopan-400-shinjuku-hard": {
        "era": "1970s-1990s (Shinjuku nocturnal street & Moriyama-era Grade 4.5 silver-gelatin print)",
        "grain_type": "Fine-to-medium Japanese cubic halide (tight graphic silver, zero mush)",
        "chemistry": "Fujifilm Microfine / D-76 (20 °C, 8.75 min) -> Oriental Seagull G-4.5 Glossy Fiber",
        "physics": (
            "Channeling the stark graphic geometry of Showa-era Shinjuku street photography — Daido Moriyama's *Farewell Photography* "
            "and Nobuyoshi Araki's hard-printed Tokyo nights — without drowning the GR IV Monochrome's 25.7 MP sensor in heavy grain. "
            "Cascading the official Fujifilm Neopan 400 AF3-029E D-log H curve (condenser Q = 1.11, -1/3 stop shadow anchor) through "
            "a steep Oriental New Seagull G-4.5 glossy fiber model drives Zone III shadows into velvety obsidian ink (`Z3 ~ 3`) while "
            "snapping midtones at ~88 sRGB/EV. Procedural grain stays deliberately restrained (Z5 RMS 5.52/255) with crisp micro-acutance "
            "(`clarity=10, structure=14`) and subtle nocturnal specular halation (`glowAmount=4`)."
        ),
        "field_notes": (
            "- **Signature look:** Dramatic Shinjuku noir print — obsidian blacks (`Z3 ~ 3`), electric ~88/EV midtone bite, gleaming wet-asphalt highlights, and disciplined fine-medium grain (`grainAmount=22`, Z5 RMS 5.52/255).\n"
            "- **Best subjects on GR IV Monochrome:** Night neon street scenes, hard noon shadows, stark human silhouettes, rainy Tokyo-style urban frames.\n"
            "- **Contrast vs family peers:** Substantially steeper and darker than Neopan SS 100 Seagull and Tri-X Pushed 1600, with roughly one-third the grain of Tri-X Pushed; slightly less binary than Minicopy HR II."
        ),
    },
    "25-fuji-acros-100-hard-print": {
        "era": "2000s-present (Fujifilm Super Fine-Sigma tabular emulsion on hard Grade 4.15 paper)",
        "grain_type": "Super Fine-Sigma ultra-fine hexagonal tabular grain (datasheet RMS 7)",
        "chemistry": "Kodak D-76 / Fuji Microfine (20 °C, 7 min) -> Glossy Neutral Fiber Grade 4.15",
        "physics": (
            "Fujifilm Neopan 100 Acros II's orthopanchromatic Super Fine-Sigma crystals (RMS 7, 200 lpmm) are famed for razor-clean "
            "tonality and near-invisible grain. When darkroom printers take an Acros negative onto Grade 4.15 hard glossy silver "
            "fiber paper under a semi-condenser enlarger (Callier Q = 1.04), the result marries modern microfilm-adjacent cleanliness "
            "with bold graphic contrast: deep shadow blacks (`Z3 ~ 19`), an incisive ~73 sRGB/EV midtone curve, crisp specular sparkle, "
            "and whisper-quiet grain (Z5 RMS 2.50/255)."
        ),
        "field_notes": (
            "- **Signature look:** Modern architectural gallery print — razor-clean micro-detail (`clarity=9, structure=13`), deep glossy blacks, punchy ~73/EV midtones, and whisper-fine grain (`grainAmount=10`, Z5 RMS 2.50/255).\n"
            "- **Best subjects on GR IV Monochrome:** Minimalist street geometry, Brutalist concrete, stark portraits, mist-and-stone landscapes where grain would distract.\n"
            "- **Contrast vs family peers:** Same ultra-clean Super Fine-Sigma DNA as standard Acros 100 II (`11-fuji-acros-100`), stepped up to Grade 4.15 for immediate graphic punch; cleaner grain than Neopan SS 100 Seagull."
        ),
    },
    "26-fuji-minicopy-hr-ii": {
        "era": "1970s-2000s (Japanese avant-garde high-contrast document microfilm & Provoke-era hard print)",
        "grain_type": "Ultra-fine orthopanchromatic document microfilm (near-grainless high acutance)",
        "chemistry": "Compensating POTA / dilute D-76 -> Oriental New Seagull G-5 / Grade 4.75 Paper",
        "physics": (
            "Fujifilm Neopan Minicopy HR II — prized by Japanese graphic artists and experimental street photographers alongside Kodak "
            "Kodalith and High Contrast Copy — is an ultra-fine-grain document microfilm emulsion (300+ lpmm) with virtually zero "
            "visible grain and an extraordinarily steep characteristic curve. Modeled with an aggressive high-acutance graphic cascade "
            "(Oriental New Seagull G-5 / Grade 4.75, Callier Q = 1.07, ICC Black-Point Compensation), shadows collapse decisively into "
            "sumi-ink black below Zone III (`Z3 ~ 1`) while midtones surge at ~98 sRGB/EV into chalk-bright concrete highlights — yet "
            "our strictly unimodal S-curve solver preserves silky continuous gradation across Zone IV-VI without digital posterization."
        ),
        "field_notes": (
            "- **Signature look:** Stark ink-on-baryta Japanese graphic print — jet-black shadows (`Z3 ~ 1`), razor-steep ~98/EV midtones, surgical sharpness (`clarity=12, structure=15`), and near-zero grain (`grainAmount=6`, Z5 RMS 1.53/255).\n"
            "- **Best subjects on GR IV Monochrome:** High-key minimalist geometry, harsh midday shadows, silhouetted street figures, stark signage and architectural abstractions.\n"
            "- **Contrast vs family peers:** The boldest, steepest contrast stock in the entire 27-film catalog, while remaining nearly grainless — pure graphic monochrome power."
        ),
    },
    "27-kodak-techpan-hc110-hard": {
        "era": "1980-2004 (Kodak Technical Pan 2415 pictorial HC-110 high-contrast development)",
        "grain_type": "Ultra-fine extended-red micro-emulsion (datasheet RMS ~4.5, 320 lpmm)",
        "chemistry": "Kodak HC-110 Dilution F (CI ~1.15) -> Grade 4.15 Glossy Neutral Fiber Paper",
        "physics": (
            "Whereas standard Kodak Technical Pan in Technidol LC tames the emulsion down to a gentle pictorial gamma (CI = 0.65), "
            "developing Technical Pan 2415 in Kodak HC-110 Dilution F (Kodak P-255, CI ~1.15) unleashes its legendary high-contrast "
            "pictorial personality: razor-sharp 320 lpmm resolving power, virtually nonexistent grain (Z5 RMS 1.29/255), obsidian "
            "blacks (`Z3 ~ 5`), and a commanding ~80 sRGB/EV midtone sweep printed on Grade 4.15 glossy fiber paper — delivering an "
            "unmistakable liquid-mercury gallery print aesthetic with zero halation (`glowAmount=0`)."
        ),
        "field_notes": (
            "- **Signature look:** Porcelain-clean high-contrast gallery print — virtually grainless (`grainAmount=5`, Z5 RMS 1.29/255), deep obsidian blacks (`Z3 ~ 5`), crisp ~80/EV midtone separation, and exquisite lens micro-acutance (`clarity=11, structure=15`).\n"
            "- **Best subjects on GR IV Monochrome:** Fine-art architecture, dramatic chiaroscuro street photography, sharp studio/window portraits, graphic urban minimalism.\n"
            "- **Contrast vs family peers:** Dramatically punchier than standard Technidol Tech Pan (`21-kodak-technical-pan`); smoother and more graduated than Fuji Minicopy HR II (`26-fuji-minicopy-hr-ii`) with even finer grain than Acros Hard Print."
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
    folder_name = next(g["name"] for g in PRESET_GROUPS if slug in g["slugs"])

    md = f"""# {film['num']:02d}. {film['name']}

**Preset file:** [`presets/{slug}.json`](../../presets/{slug}.json)
**RapidRAW Folder:** `{folder_name}`  |  **Family:** {film['family']}  |  **Era:** {nar['era']}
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

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`{film['paper_model']}`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![{film['name']} Transfer Curve](../../renders/films/{slug}/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
{knots_rows}

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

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
    seen_scan_slugs: set[str] = set()
    total_scans = 0
    all_authors = set()
    for film in FILMS:
        s_slug = film["scan_slug"]
        if s_slug in seen_scan_slugs:
            continue
        seen_scan_slugs.add(s_slug)
        block = SCANS.get(s_slug, {})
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

Raw DNG camera files and third-party real-film scans are excluded from git (`.gitignore`) to keep the repository lightweight and strictly respect photographer copyrights. Every file used to calibrate and validate these {len(FILMS)} film presets and {len(DARKROOM_TONERS)} stackable darkroom toners is fully documented below so anyone can reproduce the corpus independently.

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


def write_toning_doc() -> None:
    toner_metrics = METRICS.get("toners", {})
    rows = []
    for t in DARKROOM_TONERS:
        tn = t["toning"]
        tm = toner_metrics.get(t["slug"], {})
        sw = tm.get("oklab_rgb_L20_L50_L80", [[0, 0, 0], [0, 0, 0], [0, 0, 0]])
        rows.append(
            f"| `T{t['num']:02d}` | **{t['name']}** | `{tn['shadowHue']}° / {tn['shadowSaturation']}` "
            f"| `{tn['highlightHue']}° / {tn['highlightSaturation']}` | `{tn['balance']:+d}` "
            f"| `RGB{tuple(sw[0])}` / `RGB{tuple(sw[1])}` / `RGB{tuple(sw[2])}` "
            f"| [`presets/toning/{t['slug']}.json`](../presets/toning/{t['slug']}.json) |"
        )
    table = "\n".join(rows)

    details = []
    for t in DARKROOM_TONERS:
        tn = t["toning"]
        details.append(
            f"### T{t['num']:02d}. {t['name']}\n\n"
            f"- **Darkroom chemistry:** {t['chemistry']}\n"
            f"- **Reference paper base:** {t['paper_base']}\n"
            f"- **RapidRAW OKLab parameters:** `shadowHue={tn['shadowHue']}`, `shadowSaturation={tn['shadowSaturation']}`, "
            f"`highlightHue={tn['highlightHue']}`, `highlightSaturation={tn['highlightSaturation']}`, `balance={tn['balance']:+d}`\n"
            f"- **Visual behavior:** {t['summary']}\n"
        )
    details_md = "\n".join(details)

    md = f"""# Stackable B&W Darkroom Paper Toners (RapidRAW v1.7.2 OKLab Engine)

In traditional darkroom silver-gelatin printing, film emulsion and paper toning are **two independent stages**: you choose your film stock for its tone curve, latitude, and silver grain, and then choose a chemical toning bath (selenium, sulfide sepia, gold chloride, warmtone chlorobromide paper, or ferric cyanotype) to shift the final print's shadow and highlight hue.

RapidRAW v1.7.2 supports this exact two-stage darkroom workflow natively via **`presetType: "tool"`** presets and its perceptual **OKLab `monochromeToning`** shader (`src-tauri/src/shaders/shader.wgsl`).

![Stackable B&W Darkroom Paper Toners Proof Sheet](../renders/overview/darkroom-toning-sheet.png)

---

## How Stacking Works in RapidRAW v1.7.2

Inspecting RapidRAW's preset engine (`src/components/panel/right/PresetsPanel.tsx`, `applyPresetAdjustments`) confirms:

1. **Apply any of the {len(FILMS)} film stocks** from one of the five shooting-intent **`B&W — 1..5`** folders (`presetType: "style"`). This sets the film's AgX luma curve, micro-contrast, halation glow, and 35mm grain, and resets `monochromeToning` to neutral silver.
2. **Click any of the {len(DARKROOM_TONERS)} toners** in the **`{TONING_FOLDER_NAME}`** folder (`presetType: "tool"`). Because each toner JSON writes **only** `monochromeEnabled` and `monochromeToning`, RapidRAW's shallow merge (`{{ ...adjustments, ...preset.adjustments }}`) overlays the darkroom chemical tint **without altering your active film's curve, clarity, structure, glow, or grain**.
3. **Dial the chemical dilution with RapidRAW's Preset Intensity slider** (`0%–100%`): RapidRAW's `mixAdjustments` smoothly interpolates `shadowSaturation` and `highlightSaturation`, behaving just like diluting a selenium or sepia tray from 1:9 down to 1:30.
4. **Switching film stocks resets toning cleanly back to neutral**, preventing accidental color casts when auditing another emulsion.

---

## The 6 Stackable Darkroom Paper Toners

| ID | Toner Preset | Shadow (`Hue / Sat`) | Highlight (`Hue / Sat`) | Balance | Exact OKLab Neutral Ramp (`L=20% / 50% / 80%`) | Preset File |
|---|---|---|---|---:|---|---|
{table}

---

## Darkroom Chemistry Notes

{details_md}
"""
    (REPO / "docs" / "darkroom-toning.md").write_text(md)


def write_readme() -> None:
    unique_scan_slugs = {f["scan_slug"] for f in FILMS}
    total_scans = sum(SCANS.get(s, {}).get("count", 0) for s in unique_scan_slugs)
    all_authors = {
        f"{sc['platform']}:{sc['author']}"
        for s in unique_scan_slugs
        for sc in SCANS.get(s, {}).get("scans", [])
    }
    total_presets = len(FILMS) + len(DARKROOM_TONERS)
    total_artifacts = len(FILMS) * 3 + 5

    # Concise, evocative storefront taglines for all 27 stocks (each row still links to the full scientific dossier)
    storefront_blurbs: dict[str, str] = {
        # Folder 1 — Wide Latitude & Smooth
        "02-ilford-hp5-plus-400": "Open shadows, creamy highlight roll-off, forgiving everyday documentary classic",
        "03-ilford-xp2-super-400": "Velvety C-41 chromogenic midtones with unbeatable highlight protection",
        "04-ilford-fp4-plus-125": "Smooth British daylight silver with deeper blacks and seamless tonal transitions",
        "07-kodak-plus-x-125": "Golden-age American daylight snap with pearlescent, vintage-smooth highlights",
        "19-agfa-apx-100": "Sculptural European portrait & street tones with crisp Rodinal edge bite",
        # Folder 2 — Modern Clean & Fine Grain
        "05-kodak-tmax-100": "Razor-linear modern tabular emulsion with architectural micro-acutance",
        "08-kodak-tmax-400": "Finest-grained 400-speed silver film — neutral shadows, crisp modern bite",
        "11-fuji-acros-100": "Ultra-clean velvet blacks and silky Japanese tonal precision",
        "13-ilford-delta-100": "Creamy Core-Shell detail with rounder, more luminous highlight roll-off",
        "14-ilford-delta-400": "Cleaner, tighter grain than HP5+ with classic British open-shadow poise",
        "21-kodak-technical-pan": "Porcelain-smooth continuous tones and 320 lp/mm virtually grainless clarity",
        # Folder 3 — Classic Punch & Street
        "01-kodak-tri-x-400": "Deep graphic shadows, punchy midtone snap, and unmistakable 35mm cubic grit",
        "16-fuji-neopan-400": "Cult Japanese street stock — deep anchor blacks, electric midtones, tight grain",
        "12-kodak-double-x-5222": "Classic 35mm monochrome cinema — velvety theater blacks & glowing highlights",
        "06-ilford-pan-f-plus-50": "Jewel-like slow-speed contrast with deep inky blacks and gleaming whites",
        "18-agfa-apx-25": "Bottomless Leverkusen velvet blacks and bold, luminous upper-midtone pop",
        # Folder 4 — High-Speed, Pushed & Gritty
        "09-ilford-delta-3200": "Smoky charcoal nocturnal floor, soft night-bulb roll-off, bold popcorn grain",
        "15-kodak-tmax-p3200": "Tighter, punchier night-street 3200-speed grit with crisp tabular texture",
        "17-fuji-neopan-1600": "Tokyo-night available-light legend — inkier shadows and finer grain than pushed Tri-X",
        "10-kodak-trix-400-pushed-1600": "Raw 1960s–90s photojournalism grit — crushed graphic blacks and blazing highlights",
        "20-agfa-scala-200x": "True B&W slide transparency — bottomless projector blacks and shimmering whites",
        "22-fomapan-400-action": "Old-school Bohemian character — abrupt shadow drop, halation glow, gritty grain",
        # Folder 5 — High-Contrast Japanese Hard Print
        "23-fuji-neopan-ss-100-seagull": "Showa-era Tokyo documentary print — lacquer blacks, Grade 4 silver highlights",
        "25-fuji-acros-100-hard-print": "Glass-clean architectural minimalism — Acros micro-grain meets Grade 4 contrast",
        "27-kodak-techpan-hc110-hard": "Liquid-mercury GR IV acutance — virtually grainless HC-110 graphic snap",
        "24-fuji-neopan-400-shinjuku-hard": "Shinjuku night-and-asphalt Grade 4.5 drama without muddy pushed-soup grain",
        "26-fuji-minicopy-hr-ii": "Provoke-era sumi-ink shadows and chalk-bright concrete — boldest look in the pack",
    }

    toner_blurbs: dict[str, str] = {
        "t01-selenium-fiber": "Deep plum-black Dmax with whisper-warm baryta highlights — the classic gallery finish",
        "t02-warmtone-chlorobromide": "Creamy ivory fiber base and rich chocolate-umber shadows without synthetic yellow",
        "t03-classic-archival-sepia": "Restrained archival sulfide warmth across midtones & highlights with crisp blacks",
        "t04-split-selenium-warmtone": "Dual-bath exhibition split — cool eggplant shadows gliding into creamy warm highlights",
        "t05-gold-chloride-blue-black": "Architectural cool slate-blue metallic sheen with crisp, icy-neutral highlights",
        "t06-cyanotype-prussian-blue": "Historical ferric Prussian blue shadows tapering into softly tinted cotton rag",
    }

    def grain_badge(film: dict[str, Any]) -> str:
        ga = int(film["overrides"]["grainAmount"])
        if ga <= 6:
            return "Virtually Grainless"
        if ga <= 16:
            return "Ultra-Fine"
        if ga <= 24:
            return "Subtle Fine"
        if ga <= 34:
            return "Fine"
        if ga <= 48:
            return "Classic 35mm"
        return "Bold / High-ISO"

    group_sections = []
    for idx, grp in enumerate(PRESET_GROUPS, start=1):
        rows = []
        for slug in grp["slugs"]:
            f = FILMS_BY_SLUG[slug]
            blurb = storefront_blurbs[slug]
            rows.append(
                f"| **[{f['name']}](docs/films/{slug}.md)** "
                f"| {blurb} "
                f"| {grain_badge(f)} "
                f"| [`JSON`](presets/{slug}.json) |"
            )
        rows_md = "\n".join(rows)
        group_sections.append(
            f"### {idx}. `{grp['name']}` ({len(grp['slugs'])} stocks)\n"
            f"*{grp['subtitle']}*\n\n"
            f"| Film Stock *(full dossier)* | Character & Look | Grain | Preset |\n"
            f"|---|---|---|---|\n"
            f"{rows_md}"
        )
    catalog_sections = "\n\n".join(group_sections)

    toner_rows = []
    for t in DARKROOM_TONERS:
        clean_name = t["name"].replace("Toner: ", "")
        toner_rows.append(
            f"| **[`T{t['num']:02d}` · {clean_name}](docs/darkroom-toning.md)** "
            f"| {toner_blurbs[t['slug']]} "
            f"| [`JSON`](presets/toning/{t['slug']}.json) |"
        )
    toner_table = "\n".join(toner_rows)

    md = f"""<div align="center">

# Classic B&W Film Simulations for RapidRAW

**{len(FILMS)} iconic monochrome film emulsions + {len(DARKROOM_TONERS)} stackable darkroom paper toners**<br>
Engineered from primary Kodak, Ilford, Fujifilm, Agfa & Foma technical datasheets — GPU-verified on real 14-bit monochrome RAWs for **[RapidRAW v1.7.2+](https://github.com/CyberTimon/RapidRAW)**.

[**Download All {total_presets} Presets**](presets/bw-film-collection-import.json) &nbsp;·&nbsp; [**Install in 30 Seconds**](#install-in-30-seconds) &nbsp;·&nbsp; [**Browse the 6 Collections**](#the-6-collections) &nbsp;·&nbsp; [**Science & Benchmarks**](METHODOLOGY.md)

</div>

<br>

![One RAW Frame. Four Darkroom Voices.](renders/showcase/01-hero-four-voices.png)

---

## Why This Pack Feels Different

- **Real Film Sensitometry, Not Random Sliders** — Every tone curve is derived from published manufacturer H&D datasheets, cascaded through physical darkroom paper grades, and analytically inverted for RapidRAW v1.7.2's darktable-AgX engine. HP5 opens shadows like HP5; Tri-X bites like Tri-X; Acros stays whisper-clean.
- **Organized by Shooting Intent** — No flat wall of 30 names. All {len(FILMS)} stocks arrive pre-sorted inside RapidRAW into **5 intuitive folders**, ordered from forgiving wide-latitude classics to bold, low-grain Japanese street hard prints.
- **Non-Destructive, Stackable Darkroom Toning** — Layer **6 authentic OKLab chemical toners** (Selenium, Warmtone, Archival Sepia, Split-Tone, Gold Chloride, Cyanotype) over *any* active film without altering its curve or grain — then dial dilution `0–100%` with RapidRAW's Preset Intensity slider.
- **Calibrated on Ricoh GR IV Monochrome · Works on Every Camera** — Dialed in across 18 real 14-bit GR IV Monochrome DNGs (ISO 160–25,600) and equally clean on Leica Monochrom, Pentax K-3 III Monochrome, and any Bayer color RAW (Fujifilm, Sony, Nikon, Canon, GR III/IV).

---

## Before & After — Zero Manual Sliders

Every preset transforms flat digital monochrome RAW directly into a darkroom-inspired silver-gelatin print in one click while keeping your exposure, white balance, crop, and masks untouched.

![From Flat Digital RAW to Silver-Gelatin Print](renders/showcase/02-before-after-stories.png)

---

## Install in 30 Seconds

1. **Download** [`presets/bw-film-collection-import.json`](presets/bw-film-collection-import.json) *(on GitHub, click the **Download raw file** icon or **Raw → Save As**)*.
2. **Import** inside **RapidRAW v1.7.2+**: open **Presets** → **Import Presets** → select the downloaded JSON file.
3. **Shoot & stack**: all **6 folders (`B&W — 1.` through `B&W — 6.`)** appear immediately in your Presets panel.

> [!TIP]
> **Safe switching & non-destructive stacking:** Switching between any of the {len(FILMS)} film stocks preserves your frame **Exposure**, Crop/Transform, Masks, Lens Profile, and AI Denoise while cleanly resetting curves, grain, and toning. Applying any toner from **`B&W — 6. Darkroom Toning (Stackable)`** layers cleanly over your active film and responds smoothly to RapidRAW's **Preset Intensity** slider (`0–100%`).

<details>
<summary><strong>Linux / macOS Automated CLI Install</strong> (merges directly into RapidRAW without touching your user presets)</summary>

```bash
python3 scripts/build_presets.py --install
```

Validates all {len(FILMS)} film curves and {len(DARKROOM_TONERS)} toners, builds fresh JSONs, and merges all 6 organized folders into `~/.local/share/io.github.CyberTimon.RapidRAW/presets/presets.json` while preserving your existing presets.

</details>

---

## True 35mm Silver Grain — Calibrated to Manufacturer RMS

Grain scales continuously from virtually grainless micro-emulsions (`Kodak Technical Pan`, `RMS 4`) and subtle-clean Japanese hard prints (`Acros 100 Hard Print`, `Shinjuku Hard`) all the way to bold nocturnal silver storms (`Ilford Delta 3200`, `RMS 28`).

![True 35mm Silver Grain — 200% Native 6K Pixel Loupe](renders/showcase/03-grain-100pct.png)

---

## Stackable Darkroom Paper Toning

In a real darkroom, film emulsion and paper toning are two separate decisions. Apply **any** of the {len(FILMS)} film stocks first, click **any** toner in **`{TONING_FOLDER_NAME}`**, and use RapidRAW's **Preset Intensity** slider like chemical tray dilution (`0–100%`).

![Stackable Darkroom Paper Toning](renders/showcase/04-darkroom-toning.png)

| Stackable Toner *(chemistry guide)* | Look & Paper Feel | Preset |
|---|---|---|
{toner_table}

---

## The 6 Collections

Click **any film name** to open its complete scientific dossier — including manufacturer datasheet analysis, 12-knot transfer curve, 6-scene lighting contact sheet, independent real 35mm scans, and 100% native pixel crops.

{catalog_sections}

### 6. `{TONING_FOLDER_NAME}` ({len(DARKROOM_TONERS)} toners)
*Stackable OKLab darkroom paper baths — [see visual showcase & table above](#stackable-darkroom-paper-toning) or read the [full toning chemistry guide](docs/darkroom-toning.md).*

---

## Under the Hood — Science, Full 27-Stock Reference Grids & Reproducibility

Every preset in this repository is backed by reproducible physics, live headless Vulkan GPU validation across 18 Ricoh GR IV Monochrome DNGs (ISO 160–25,600), and cross-checks against **{total_scans} real 35mm film negative scans from {len(all_authors)} independent photographers**.

- **Deep-Dive Guides:** [`METHODOLOGY.md`](METHODOLOGY.md) *(sensitometry, Jones-diagram cascade, darktable-AgX inversion & 6-axis optical benchmarks)* · [`docs/darkroom-toning.md`](docs/darkroom-toning.md) *(OKLab toning chemistry)* · [`samples/MANIFEST.md`](samples/MANIFEST.md) *(DNG & scan attribution)*
- **Full 27-Stock Reference Sheets:** [All 27 Portraits](renders/overview/all-27-portrait-grid.png) · [All 27 High-DR Stress Test](renders/overview/all-27-highdr-grid.png) · [All 27 Transfer Curves](renders/overview/all-27-transfer-curves.png) · [All 27 Grain Ladder (100%)](renders/overview/all-27-grain-ladder-100pct.png) · [Full Toning Proof Sheet](renders/overview/darkroom-toning-sheet.png)

<details>
<summary><strong>Why calibrate specifically on the Ricoh GR IV Monochrome?</strong> (and tips for Bayer color RAWs)</summary>

1. **Pure Luminance Sensor (No Bayer CFA):** Every pixel captures full visible luminance directly; physical yellow, orange, red, or green glass lens filters emulate film spectral sensitivity just as with silver film. *(On Bayer color RAWs, you can also adjust RapidRAW's monochrome channel mixer after applying any preset.)*
2. **Dynamic DNG `BaselineExposure`:** The GR IV Monochrome shifts `BaselineExposure` from `-0.506 EV` (ISO 160) to `+0.494 EV` (ISO 320) and `+0.306 EV` (ISO 12,800–25,600). Calibrating in post-AgX scene-referred space keeps film contrast consistent across every ISO.
3. **Native 6K Grain Scaling:** RapidRAW scales procedural grain relative to `min(W, H) / 1080`. All {len(FILMS)} grain recipes are calibrated to the GR IV Monochrome's `6224×4160` active sensor area (`6192×4128` DNG `DefaultCropSize` output) so grain pitch (`3.4–5.5 px/cycle`) and Zone V RMS (`1.1–17.9 / 255`) track official manufacturer RMS granularity.

</details>

<details>
<summary><strong>Reproducing the Build, 6-Axis Benchmarks & GPU Renders</strong></summary>

```bash
# 1. Digitize primary manufacturer PDF datasheets (vector extraction + 300 DPI verification)
python3 scripts/digitize_datasheets.py

# 2. Rebuild and validate all {len(FILMS)} film presets + {len(DARKROOM_TONERS)} stackable darkroom toners
python3 scripts/build_presets.py

# 3. Run full {len(FILMS)}-film x 7-scene live GPU validation + overview sheets ({total_artifacts} proof artifacts)
python3 scripts/validate_and_render.py --engine gpu

# 4. Render the 4 large-format README storefront showcase plates on GPU
python3 scripts/render_showcase.py

# 5. Run 6-axis ISO/ANSI B&W optical benchmark (step-wedge sensitometry, grain PSD, slanted-edge MTF)
python3 scripts/benchmark_6axis.py

# 6. Regenerate all {len(FILMS)} dossiers, darkroom toning guide, samples/MANIFEST.md, and README.md
python3 scripts/generate_docs.py
```

</details>

<details>
<summary><strong>Repository Layout</strong></summary>

```text
rapidraw-mono-film-sims/
├── README.md                              # Product overview & {total_presets}-preset catalog
├── METHODOLOGY.md                         # Full scientific & engineering methodology
├── LICENSE                                # MIT License
├── presets/
│   ├── bw-film-collection-import.json     # One-click RapidRAW import (6 folders: {len(FILMS)} films + {len(DARKROOM_TONERS)} toners)
│   ├── presets.json                       # Clean RapidRAW presets.json (all 6 folders)
│   ├── 01..27-*.json                      # Individual standalone film presets (style)
│   └── toning/t01..t06-*.json             # Individual stackable darkroom toners (tool)
├── docs/
│   ├── TEMPLATE.md                        # Standardized scientific dossier schema
│   ├── darkroom-toning.md                 # OKLab darkroom paper toning chemistry & guide
│   └── films/01..27-*.md                  # Complete per-film scientific dossiers
├── renders/
│   ├── showcase/                          # 4 large-format editorial storefront plates (GPU-rendered)
│   ├── overview/                          # 5 master 27-film & toning comparison sheets
│   └── films/01..27-*/                    # Standardized 3-artifact proof pack per stock
├── data/
│   ├── datasheets/                        # Digitized D-log H curves (JSON) + manufacturer PDFs
│   └── validation_metrics.json            # Full {len(FILMS)}-film + {len(DARKROOM_TONERS)}-toner quantitative telemetry
├── samples/
│   └── MANIFEST.md                        # Provenance for 18 DPReview DNGs + {total_scans} real 35mm scans
└── scripts/
    ├── film_catalog.py                    # Single source of truth ({len(FILMS)} films + {len(DARKROOM_TONERS)} toners)
    ├── film_physics.py                    # RapidRAW v1.7.2 darktable-AgX, Jones cascade & unimodal solver
    ├── rapidraw_sim.py                    # Faithful Python/NumPy replica of shader.wgsl + OKLab toning
    ├── benchmark_6axis.py                 # 6-axis ISO/ANSI B&W GPU optical & perceptual audit harness
    ├── digitize_datasheets.py             # Reproducible PDF vector & image curve digitizer
    ├── fetch_multisource_scans.py         # Multi-source real-35mm scan harvester
    ├── build_presets.py                   # Strict validator, builder, and live installer
    ├── validate_and_render.py             # 7-scene live GPU validator & {total_artifacts}-image proof-pack renderer
    ├── render_showcase.py                 # 4-plate large-format storefront showcase renderer
    └── generate_docs.py                   # Dossier, toning guide, manifest, and README generator
```

</details>

---

## License & Attribution

- Presets, scripts, methodology, and documentation are released under the **MIT License** ([`LICENSE`](LICENSE)).
- Manufacturer technical datasheets belong to Eastman Kodak Company, Harman Technology Ltd. (Ilford), Fujifilm Corporation, Agfa-Gevaert, and Foma Bohemia and are cited for educational sensitometric reference.
- Sample RAW files are © DPReview; third-party 35mm film reference scans remain the copyright of their respective photographers under Creative Commons licenses (full attribution in [`samples/MANIFEST.md`](samples/MANIFEST.md)).
"""
    (REPO / "README.md").write_text(md)


def main() -> None:
    for film in FILMS:
        write_film_dossier(film)
    write_toning_doc()
    write_samples_manifest()
    write_readme()
    print(f"[OK] Generated {len(FILMS)} scientific dossiers, docs/darkroom-toning.md, samples/MANIFEST.md, and README.md!")


if __name__ == "__main__":
    main()
