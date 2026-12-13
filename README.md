# RapidRAW Classic B&W Film Simulations & Darkroom Toners (Ricoh GR IV Monochrome)

Scientifically derived, empirically validated **1960s–2000s classic black-and-white film simulation library (27 film stocks — 22 classic emulsions + 5 subtle-clean Japanese street & high-contrast hard-print stocks — plus 6 stackable darkroom paper toners)** for **[RapidRAW](https://github.com/CyberTimon/RapidRAW) (v1.7.2+)**, calibrated specifically for the **Ricoh GR IV Monochrome** (14-bit LinearRaw monochrome DNG).

Every film stock in this repository is derived from **primary manufacturer technical datasheets** (Kodak, Ilford, Fujifilm, Agfa-Gevaert, Foma Bohemia), cascaded through a physical **darkroom Jones-diagram paper model with ICC Black-Point Compensation** (or direct-positive slide transmittance for Agfa Scala 200x), inverted analytically against RapidRAW v1.7.2's **darktable-AgX tone mapper** with strictly unimodal S-curve slope continuity, validated directly through RapidRAW's **headless Vulkan GPU pipeline** across **18 real Ricoh GR IV Monochrome DNGs (ISO 160–25,600)**, and cross-checked against **164 real 35mm film negative scans from 143 independent photographers**.

> **Full scientific methodology:** See [`METHODOLOGY.md`](METHODOLOGY.md).
> **Stackable OKLab darkroom toning guide:** See [`docs/darkroom-toning.md`](docs/darkroom-toning.md).
> **Sample provenance & attribution:** See [`samples/MANIFEST.md`](samples/MANIFEST.md).

---

## Visual Overview — All 27 B&W Film Stocks & 6 Stackable Toners

### Identical Ricoh GR IV Monochrome Portrait (ISO 320)
![All 27 B&W Film Simulations on Ricoh GR IV Monochrome Portrait](renders/overview/all-27-portrait-grid.png)

### Sensitometric Scene EV → Display sRGB Transfer Curves (5 Families + Contrast/Grain Map)
![All 27 Transfer Curves](renders/overview/all-27-transfer-curves.png)

### 100% Native 6224px Grain Ladder (Kodak Tech Pan / Minicopy → Ilford Delta 3200 RMS 28)
![All 27 Film Grain Ladder at 100%](renders/overview/all-27-grain-ladder-100pct.png)

### Stackable Darkroom Paper Toners (OKLab `presetType: "tool"` Overlay)
![Stackable B&W Darkroom Paper Toners](renders/overview/darkroom-toning-sheet.png)

### High-Dynamic-Range Studio Window Stress Test (ISO 500)
![All 27 Film Simulations High-DR Stress Test](renders/overview/all-27-highdr-grid.png)

---

## The 27-Film Catalog (5 Shooting-Intent Folders · `presetType: "style"`)

Organized directly inside RapidRAW from softest/widest-latitude to boldest high-contrast Japanese hard-print renderings. Click any film name to inspect its full scientific dossier (datasheet analysis, 12-knot curve, 6-scene lighting contact sheet, multi-source real 35mm scans, and 100% native pixel crops).

### `B&W — 1. Wide Latitude & Smooth` (5 stocks)
*Forgiving shadows, gentle highlight roll-off, everyday portrait & reportage starting points*

| # | Film Stock & Scientific Dossier | Datasheet RMS | Measured Z5 Grain | RapidRAW Grain (A/S/R) | Real 35mm Reference | Preset File |
|---:|---|---:|---:|---:|---|---|
| 02 | **[Ilford HP5 Plus 400](docs/films/02-ilford-hp5-plus-400.md)** | `16` | `10.6/255` (`4.8px`) | `42/46/58` | 8 scans (8 authors) | [`02-ilford-hp5-plus-400.json`](presets/02-ilford-hp5-plus-400.json) |
| 03 | **[Ilford XP2 Super 400](docs/films/03-ilford-xp2-super-400.md)** | `8.5` | `6.0/255` (`4.2px`) | `24/36/32` | 8 scans (8 authors) | [`03-ilford-xp2-super-400.json`](presets/03-ilford-xp2-super-400.json) |
| 04 | **[Ilford FP4 Plus 125](docs/films/04-ilford-fp4-plus-125.md)** | `10` | `7.0/255` (`4.4px`) | `28/38/48` | 6 scans (6 authors) | [`04-ilford-fp4-plus-125.json`](presets/04-ilford-fp4-plus-125.json) |
| 07 | **[Kodak Plus-X Pan 125](docs/films/07-kodak-plus-x-125.md)** | `10` | `7.6/255` (`4.6px`) | `30/40/54` | 8 scans (8 authors) | [`07-kodak-plus-x-125.json`](presets/07-kodak-plus-x-125.json) |
| 19 | **[Agfa APX 100](docs/films/19-agfa-apx-100.md)** | `9` | `6.3/255` (`4.3px`) | `25/36/46` | 4 scans (4 authors) | [`19-agfa-apx-100.json`](presets/19-agfa-apx-100.json) |

### `B&W — 2. Modern Clean & Fine Grain` (6 stocks)
*Linear tabular T-grain & micro-grain emulsions for high detail and neutral precision*

| # | Film Stock & Scientific Dossier | Datasheet RMS | Measured Z5 Grain | RapidRAW Grain (A/S/R) | Real 35mm Reference | Preset File |
|---:|---|---:|---:|---:|---|---|
| 05 | **[Kodak T-Max 100](docs/films/05-kodak-tmax-100.md)** | `8` | `4.5/255` (`3.9px`) | `18/30/28` | 6 scans (6 authors) | [`05-kodak-tmax-100.json`](presets/05-kodak-tmax-100.json) |
| 08 | **[Kodak T-Max 400](docs/films/08-kodak-tmax-400.md)** | `10` | `7.3/255` (`4.2px`) | `29/36/36` | 8 scans (8 authors) | [`08-kodak-tmax-400.json`](presets/08-kodak-tmax-400.json) |
| 11 | **[Fujifilm Neopan Acros 100 II](docs/films/11-fuji-acros-100.md)** | `7` | `3.5/255` (`3.7px`) | `14/26/22` | 8 scans (8 authors) | [`11-fuji-acros-100.json`](presets/11-fuji-acros-100.json) |
| 13 | **[Ilford Delta 100 Professional](docs/films/13-ilford-delta-100.md)** | `8` | `4.8/255` (`4.0px`) | `19/31/30` | 8 scans (8 authors) | [`13-ilford-delta-100.json`](presets/13-ilford-delta-100.json) |
| 14 | **[Ilford Delta 400 Professional](docs/films/14-ilford-delta-400.md)** | `11` | `7.5/255` (`4.5px`) | `30/39/44` | 8 scans (8 authors) | [`14-ilford-delta-400.json`](presets/14-ilford-delta-400.json) |
| 21 | **[Kodak Technical Pan 2415](docs/films/21-kodak-technical-pan.md)** | `4` | `1.1/255` (`3.4px`) | `4/18/15` | 8 scans (8 authors) | [`21-kodak-technical-pan.json`](presets/21-kodak-technical-pan.json) |

### `B&W — 3. Classic Punch & Street` (5 stocks)
*Signature mid-century silver-halide midtone snap, condenser depth, and classic contrast*

| # | Film Stock & Scientific Dossier | Datasheet RMS | Measured Z5 Grain | RapidRAW Grain (A/S/R) | Real 35mm Reference | Preset File |
|---:|---|---:|---:|---:|---|---|
| 01 | **[Kodak Tri-X 400](docs/films/01-kodak-tri-x-400.md)** | `17` | `11.6/255` (`5.1px`) | `46/48/72` | 8 scans (8 authors) | [`01-kodak-tri-x-400.json`](presets/01-kodak-tri-x-400.json) |
| 16 | **[Fujifilm Neopan 400 Presto](docs/films/16-fuji-neopan-400.md)** | `12` | `8.6/255` (`4.6px`) | `34/41/52` | 8 scans (8 authors) | [`16-fuji-neopan-400.json`](presets/16-fuji-neopan-400.json) |
| 12 | **[Kodak Eastman Double-X 5222](docs/films/12-kodak-double-x-5222.md)** | `14` | `10.1/255` (`4.9px`) | `40/46/66` | 8 scans (8 authors) | [`12-kodak-double-x-5222.json`](presets/12-kodak-double-x-5222.json) |
| 06 | **[Ilford Pan F Plus 50](docs/films/06-ilford-pan-f-plus-50.md)** | `7.5` | `4.0/255` (`3.9px`) | `16/28/34` | 8 scans (8 authors) | [`06-ilford-pan-f-plus-50.json`](presets/06-ilford-pan-f-plus-50.json) |
| 18 | **[Agfa APX 25](docs/films/18-agfa-apx-25.md)** | `7` | `3.5/255` (`3.8px`) | `14/26/30` | 8 scans (8 authors) | [`18-agfa-apx-25.json`](presets/18-agfa-apx-25.json) |

### `B&W — 4. High-Speed, Pushed & Gritty` (6 stocks)
*Chunky nocturnal grain, pushed EI 1600–3200 drama, B&W slide, and vintage European grit*

| # | Film Stock & Scientific Dossier | Datasheet RMS | Measured Z5 Grain | RapidRAW Grain (A/S/R) | Real 35mm Reference | Preset File |
|---:|---|---:|---:|---:|---|---|
| 09 | **[Ilford Delta 3200](docs/films/09-ilford-delta-3200.md)** | `28` | `17.9/255` (`5.5px`) | `72/68/84` | 8 scans (8 authors) | [`09-ilford-delta-3200.json`](presets/09-ilford-delta-3200.json) |
| 15 | **[Kodak T-Max P3200](docs/films/15-kodak-tmax-p3200.md)** | `18` | `13.6/255` (`5.2px`) | `54/54/68` | 8 scans (8 authors) | [`15-kodak-tmax-p3200.json`](presets/15-kodak-tmax-p3200.json) |
| 17 | **[Fujifilm Neopan 1600 Super Presto](docs/films/17-fuji-neopan-1600.md)** | `16` | `11.1/255` (`5.0px`) | `44/47/64` | 8 scans (8 authors) | [`17-fuji-neopan-1600.json`](presets/17-fuji-neopan-1600.json) |
| 10 | **[Kodak Tri-X 400 Pushed +2 (EI 1600)](docs/films/10-kodak-trix-400-pushed-1600.md)** | `24` | `16.5/255` (`5.4px`) | `66/58/86` | 8 scans (8 authors) | [`10-kodak-trix-400-pushed-1600.json`](presets/10-kodak-trix-400-pushed-1600.json) |
| 20 | **[Agfa Scala 200x](docs/films/20-agfa-scala-200x.md)** | `11` | `7.3/255` (`4.4px`) | `29/38/42` | 8 scans (8 authors) | [`20-agfa-scala-200x.json`](presets/20-agfa-scala-200x.json) |
| 22 | **[Fomapan 400 Action](docs/films/22-fomapan-400-action.md)** | `17.5` | `12.1/255` (`5.2px`) | `48/50/76` | 4 scans (4 authors) | [`22-fomapan-400-action.json`](presets/22-fomapan-400-action.json) |

### `B&W — 5. High-Contrast Japanese Hard Print` (5 stocks)
*Bold Grade 4–4.75 contrast with subtle/clean grain and razor GR IV Monochrome acutance*

| # | Film Stock & Scientific Dossier | Datasheet RMS | Measured Z5 Grain | RapidRAW Grain (A/S/R) | Real 35mm Reference | Preset File |
|---:|---|---:|---:|---:|---|---|
| 23 | **[Fuji Neopan SS 100 (Seagull G-4)](docs/films/23-fuji-neopan-ss-100-seagull.md)** | `10` | `4.5/255` (`4.0px`) | `18/30/42` | 8 scans (8 authors) | [`23-fuji-neopan-ss-100-seagull.json`](presets/23-fuji-neopan-ss-100-seagull.json) |
| 25 | **[Fuji Acros 100 II (Hard Print G-4)](docs/films/25-fuji-acros-100-hard-print.md)** | `7` | `2.5/255` (`3.6px`) | `10/24/20` | 8 scans (8 authors) | [`25-fuji-acros-100-hard-print.json`](presets/25-fuji-acros-100-hard-print.json) |
| 27 | **[Kodak Technical Pan (HC-110 Hard)](docs/films/27-kodak-techpan-hc110-hard.md)** | `4.5` | `1.3/255` (`3.4px`) | `5/18/15` | 8 scans (8 authors) | [`27-kodak-techpan-hc110-hard.json`](presets/27-kodak-techpan-hc110-hard.json) |
| 24 | **[Fuji Neopan 400 (Shinjuku Hard G-4.5)](docs/films/24-fuji-neopan-400-shinjuku-hard.md)** | `11` | `5.5/255` (`4.2px`) | `22/33/48` | 8 scans (8 authors) | [`24-fuji-neopan-400-shinjuku-hard.json`](presets/24-fuji-neopan-400-shinjuku-hard.json) |
| 26 | **[Fuji Minicopy HR II (Hard Print)](docs/films/26-fuji-minicopy-hr-ii.md)** | `5.5` | `1.5/255` (`3.5px`) | `6/20/18` | 8 scans (8 authors) | [`26-fuji-minicopy-hr-ii.json`](presets/26-fuji-minicopy-hr-ii.json) |

---

## The 6 Stackable Darkroom Paper Toners (`B&W — 6. Darkroom Toning (Stackable)` · `presetType: "tool"`)

Every toner stacks cleanly on top of **any** active film stock without altering its tone curve, micro-contrast, glow, or 35mm grain, and responds smoothly to RapidRAW's **Preset Intensity** slider (`0–100%`). See [`docs/darkroom-toning.md`](docs/darkroom-toning.md) for darkroom chemistry details.

| ID | Toner Preset | Shadow (`H / S`) | Highlight (`H / S`) | Balance | Reference Darkroom Paper | Preset File |
|---|---|---|---|---:|---|---|
| `T01` | **[Toner: Selenium Fiber](docs/darkroom-toning.md)** | `305° / 14` | `42° / 4` | `-20` | Ilford Multigrade FB Classic / Oriental Seagull G | [`toning/t01-selenium-fiber.json`](presets/toning/t01-selenium-fiber.json) |
| `T02` | **[Toner: Warmtone Chlorobromide Fiber](docs/darkroom-toning.md)** | `34° / 16` | `44° / 18` | `+10` | Ilford Multigrade FB Warmtone / Agfa Portriga-Rapid | [`toning/t02-warmtone-chlorobromide.json`](presets/toning/t02-warmtone-chlorobromide.json) |
| `T03` | **[Toner: Classic Archival Sepia](docs/darkroom-toning.md)** | `30° / 30` | `40° / 34` | `+5` | Double-weight fiber-base silver-gelatin paper | [`toning/t03-classic-archival-sepia.json`](presets/toning/t03-classic-archival-sepia.json) |
| `T04` | **[Toner: Split-Tone Selenium + Warm Fiber](docs/darkroom-toning.md)** | `295° / 20` | `42° / 20` | `+0` | Ilford Multigrade FB Warmtone / Fomatone MG Classic | [`toning/t04-split-selenium-warmtone.json`](presets/toning/t04-split-selenium-warmtone.json) |
| `T05` | **[Toner: Gold Chloride Blue-Black](docs/darkroom-toning.md)** | `218° / 18` | `212° / 10` | `-15` | Cool-tone bromide fiber / chloride contact paper | [`toning/t05-gold-chloride-blue-black.json`](presets/toning/t05-gold-chloride-blue-black.json) |
| `T06` | **[Toner: Cyanotype Prussian Blue](docs/darkroom-toning.md)** | `214° / 68` | `206° / 28` | `-12` | 100% cotton hot-press watercolor rag (Arches Platine) | [`toning/t06-cyanotype-prussian-blue.json`](presets/toning/t06-cyanotype-prussian-blue.json) |

---

## Installation (RapidRAW v1.7.2+)

### Option A — One-Click Import inside RapidRAW (Recommended)
1. Download [`presets/bw-film-collection-import.json`](presets/bw-film-collection-import.json) (or any individual `presets/NN-*.json` / `presets/toning/tNN-*.json` file).
2. Open **RapidRAW** → **Presets** panel → **Import Presets** → select the JSON file.
3. All 27 film stocks appear in 5 shooting-intent folders (**`B&W — 1. Wide Latitude & Smooth`** through **`B&W — 5. High-Contrast Japanese Hard Print`**) and all 6 stackable toners appear under **`B&W — 6. Darkroom Toning (Stackable)`**.

### Option B — Automated CLI Install (Linux / macOS)
```bash
python3 scripts/build_presets.py --install
```
This validates all 27 film curves + 6 toners, builds fresh JSONs, and safely merges all 6 organized folders into `~/.local/share/io.github.CyberTimon.RapidRAW/presets/presets.json` (upgrading any legacy flat `B&W Film` folder automatically without touching your other user presets).

### Switching & Stacking Behavior
- **Film Stocks (`presetType: "style"`):** Preserve frame-level **Exposure**, White Balance, Crop/Transform, Masks, Lens Profile, and AI Denoise; cleanly reset curves, tone mapper (`agx`), clarity, structure, glow, grain, and neutral monochrome toning when switching stocks.
- **Darkroom Toners (`presetType: "tool"`):** Write **only** `monochromeEnabled` + `monochromeToning`, so they stack non-destructively over any active film simulation and scale smoothly with RapidRAW's intensity slider.

---

## Why Calibrate Specifically for the Ricoh GR IV Monochrome?

> **Works on any camera in RapidRAW v1.7.2+:** Because every preset sets `monochromeEnabled: true` and calibrates in scene-referred post-AgX luminance space, all 27 film stocks and 6 stackable toners also work cleanly on Leica Monochrom, Pentax K-3 III Monochrome, and standard Bayer color RAWs (Fujifilm, Sony, Nikon, Canon, Ricoh GR III/IV, etc.). On color sensors you can optionally tweak RapidRAW's monochrome channel mixer after applying a stock to emulate yellow/orange/red/green glass filters.

1. **No Bayer CFA:** Every pixel captures full visible luminance directly; there is no RGB channel mixer to emulate film spectral sensitivity (use physical yellow/orange/red/green glass filters on the lens when desired, just as with real silver film).
2. **Dynamic DNG `BaselineExposure`:** The GR IV Monochrome shifts `BaselineExposure` from `-0.506 EV` at ISO 160 to `+0.494 EV` at ISO 320 and `+0.306 EV` at ISO 12,800–25,600. RapidRAW applies this automatically before tone mapping, so calibrating in post-AgX scene-referred space guarantees consistent film contrast across the entire ISO range.
3. **Native 6K Grain Scaling:** RapidRAW scales procedural film grain relative to `min(W, H) / 1080`. All 27 grain recipes are calibrated specifically for the GR IV Monochrome's `6224×4160` active sensor area (`6192×4128` DNG `DefaultCropSize` output) so 35mm grain particle size (`3.4–5.5 px/cycle`) and RMS amplitude (`1.1–17.9 / 255`) track official manufacturer RMS granularity from Kodak Technical Pan (`RMS < 4`) to Ilford Delta 3200 (`RMS 28`).

---

## Reproducing the Validation & Renders

All datasheets, digitized curves, shader simulator, preset builder, 6-axis optical benchmark, and contact-sheet generators live in this repository:

```bash
# 1. Digitize primary manufacturer PDF datasheets (vector extraction + 300 DPI verification)
python3 scripts/digitize_datasheets.py

# 2. Rebuild and validate all 27 film presets + 6 stackable darkroom toners
python3 scripts/build_presets.py

# 3. Run full 27-film x 7-scene live GPU validation + darkroom toning sheet (86 proof artifacts)
python3 scripts/validate_and_render.py --engine gpu

# 4. Run 6-axis ISO/ANSI B&W optical benchmark (step-wedge sensitometry, grain PSD, slanted-edge MTF)
python3 scripts/benchmark_6axis.py

# 5. Regenerate all 27 dossiers, darkroom toning guide, samples/MANIFEST.md, and README.md
python3 scripts/generate_docs.py
```

---

## Repository Layout

```text
rapidraw-mono-film-sims/
├── README.md                              # Project overview & 33-preset catalog
├── METHODOLOGY.md                         # Full scientific & engineering methodology
├── LICENSE                                # MIT License
├── presets/
│   ├── bw-film-collection-import.json     # One-click RapidRAW import (6 folders: 27 films + 6 toners)
│   ├── presets.json                       # Clean RapidRAW presets.json (all 6 folders)
│   ├── 01..27-*.json                      # Individual standalone film presets (style)
│   └── toning/t01..t06-*.json             # Individual stackable darkroom toners (tool)
├── docs/
│   ├── TEMPLATE.md                        # Standardized scientific dossier schema
│   ├── darkroom-toning.md                 # OKLab darkroom paper toning chemistry & guide
│   └── films/01..27-*.md                  # Complete per-film scientific dossiers
├── renders/
│   ├── overview/                          # 5 master comparison sheets (27-film + toning)
│   └── films/01..27-*/                    # Standardized 3-artifact proof pack per stock
├── data/
│   ├── datasheets/                        # Digitized D-log H curves (JSON) + manufacturer PDFs
│   └── validation_metrics.json            # Full 27-film + 6-toner quantitative telemetry
├── samples/
│   └── MANIFEST.md                        # Provenance for 18 DPReview DNGs + 164 real 35mm scans
└── scripts/
    ├── film_catalog.py                    # Single source of truth (27 films + 6 toners)
    ├── film_physics.py                    # RapidRAW v1.7.2 darktable-AgX, Jones cascade & unimodal solver
    ├── rapidraw_sim.py                    # Faithful Python/NumPy replica of shader.wgsl + OKLab toning
    ├── benchmark_6axis.py                 # 6-axis ISO/ANSI B&W GPU optical & perceptual audit harness
    ├── digitize_datasheets.py             # Reproducible PDF vector & image curve digitizer
    ├── fetch_multisource_scans.py         # Multi-source real-35mm scan harvester
    ├── build_presets.py                   # Strict validator, builder, and live installer
    ├── validate_and_render.py             # 7-scene live GPU validator & 86-image proof-pack renderer
    └── generate_docs.py                   # Dossier, toning guide, manifest, and README generator
```

---

## License & Attribution

- Presets, scripts, methodology, and documentation are released under the **MIT License** ([`LICENSE`](LICENSE)).
- Manufacturer technical datasheets belong to Eastman Kodak Company, Harman Technology Ltd. (Ilford), Fujifilm Corporation, Agfa-Gevaert, and Foma Bohemia and are cited for educational sensitometric reference.
- Sample RAW files are © DPReview; third-party 35mm film reference scans remain the copyright of their respective photographers under Creative Commons licenses (full attribution in [`samples/MANIFEST.md`](samples/MANIFEST.md)).
