<div align="center">

# Classic B&W Film Simulations for RapidRAW

**27 iconic monochrome film emulsions + 6 stackable darkroom paper toners**<br>
Engineered from primary Kodak, Ilford, Fujifilm, Agfa & Foma technical datasheets — GPU-verified on real 14-bit monochrome RAWs for **[RapidRAW v1.7.2+](https://github.com/CyberTimon/RapidRAW)**.

[**Download All 33 Presets**](presets/bw-film-collection-import.json) &nbsp;·&nbsp; [**Install in 30 Seconds**](#install-in-30-seconds) &nbsp;·&nbsp; [**Browse the 6 Collections**](#the-6-collections) &nbsp;·&nbsp; [**Science & Benchmarks**](METHODOLOGY.md)

</div>

<br>

![One RAW Frame. Four Darkroom Voices.](renders/showcase/01-hero-four-voices.png)

---

## Why This Pack Feels Different

- **Real Film Sensitometry, Not Random Sliders** — Every tone curve is derived from published manufacturer H&D datasheets, cascaded through physical darkroom paper grades, and analytically inverted for RapidRAW v1.7.2's darktable-AgX engine. HP5 opens shadows like HP5; Tri-X bites like Tri-X; Acros stays whisper-clean.
- **Organized by Shooting Intent** — No flat wall of 30 names. All 27 stocks arrive pre-sorted inside RapidRAW into **5 intuitive folders**, ordered from forgiving wide-latitude classics to bold, low-grain Japanese street hard prints.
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
> **Safe switching & non-destructive stacking:** Switching between any of the 27 film stocks preserves your frame **Exposure**, Crop/Transform, Masks, Lens Profile, and AI Denoise while cleanly resetting curves, grain, and toning. Applying any toner from **`B&W — 6. Darkroom Toning (Stackable)`** layers cleanly over your active film and responds smoothly to RapidRAW's **Preset Intensity** slider (`0–100%`).

<details>
<summary><strong>Linux / macOS Automated CLI Install</strong> (merges directly into RapidRAW without touching your user presets)</summary>

```bash
python3 scripts/build_presets.py --install
```

Validates all 27 film curves and 6 toners, builds fresh JSONs, and merges all 6 organized folders into `~/.local/share/io.github.CyberTimon.RapidRAW/presets/presets.json` while preserving your existing presets.

</details>

---

## True 35mm Silver Grain — Calibrated to Manufacturer RMS

Grain scales continuously from virtually grainless micro-emulsions (`Kodak Technical Pan`, `RMS 4`) and subtle-clean Japanese hard prints (`Acros 100 Hard Print`, `Shinjuku Hard`) all the way to bold nocturnal silver storms (`Ilford Delta 3200`, `RMS 28`).

![True 35mm Silver Grain — 200% Native 6K Pixel Loupe](renders/showcase/03-grain-100pct.png)

---

## Stackable Darkroom Paper Toning

In a real darkroom, film emulsion and paper toning are two separate decisions. Apply **any** of the 27 film stocks first, click **any** toner in **`B&W — 6. Darkroom Toning (Stackable)`**, and use RapidRAW's **Preset Intensity** slider like chemical tray dilution (`0–100%`).

![Stackable Darkroom Paper Toning](renders/showcase/04-darkroom-toning.png)

| Stackable Toner *(chemistry guide)* | Look & Paper Feel | Preset |
|---|---|---|
| **[`T01` · Selenium Fiber](docs/darkroom-toning.md)** | Deep plum-black Dmax with whisper-warm baryta highlights — the classic gallery finish | [`JSON`](presets/toning/t01-selenium-fiber.json) |
| **[`T02` · Warmtone Chlorobromide Fiber](docs/darkroom-toning.md)** | Creamy ivory fiber base and rich chocolate-umber shadows without synthetic yellow | [`JSON`](presets/toning/t02-warmtone-chlorobromide.json) |
| **[`T03` · Classic Archival Sepia](docs/darkroom-toning.md)** | Restrained archival sulfide warmth across midtones & highlights with crisp blacks | [`JSON`](presets/toning/t03-classic-archival-sepia.json) |
| **[`T04` · Split-Tone Selenium + Warm Fiber](docs/darkroom-toning.md)** | Dual-bath exhibition split — cool eggplant shadows gliding into creamy warm highlights | [`JSON`](presets/toning/t04-split-selenium-warmtone.json) |
| **[`T05` · Gold Chloride Blue-Black](docs/darkroom-toning.md)** | Architectural cool slate-blue metallic sheen with crisp, icy-neutral highlights | [`JSON`](presets/toning/t05-gold-chloride-blue-black.json) |
| **[`T06` · Cyanotype Prussian Blue](docs/darkroom-toning.md)** | Historical ferric Prussian blue shadows tapering into softly tinted cotton rag | [`JSON`](presets/toning/t06-cyanotype-prussian-blue.json) |

---

## The 6 Collections

Click **any film name** to open its complete scientific dossier — including manufacturer datasheet analysis, 12-knot transfer curve, 6-scene lighting contact sheet, independent real 35mm scans, and 100% native pixel crops.

### 1. `B&W — 1. Wide Latitude & Smooth` (5 stocks)
*Forgiving shadows, gentle highlight roll-off, everyday portrait & reportage starting points*

| Film Stock *(full dossier)* | Character & Look | Grain | Preset |
|---|---|---|---|
| **[Ilford HP5 Plus 400](docs/films/02-ilford-hp5-plus-400.md)** | Open shadows, creamy highlight roll-off, forgiving everyday documentary classic | Classic 35mm | [`JSON`](presets/02-ilford-hp5-plus-400.json) |
| **[Ilford XP2 Super 400](docs/films/03-ilford-xp2-super-400.md)** | Velvety C-41 chromogenic midtones with unbeatable highlight protection | Subtle Fine | [`JSON`](presets/03-ilford-xp2-super-400.json) |
| **[Ilford FP4 Plus 125](docs/films/04-ilford-fp4-plus-125.md)** | Smooth British daylight silver with deeper blacks and seamless tonal transitions | Fine | [`JSON`](presets/04-ilford-fp4-plus-125.json) |
| **[Kodak Plus-X Pan 125](docs/films/07-kodak-plus-x-125.md)** | Golden-age American daylight snap with pearlescent, vintage-smooth highlights | Fine | [`JSON`](presets/07-kodak-plus-x-125.json) |
| **[Agfa APX 100](docs/films/19-agfa-apx-100.md)** | Sculptural European portrait & street tones with crisp Rodinal edge bite | Fine | [`JSON`](presets/19-agfa-apx-100.json) |

### 2. `B&W — 2. Modern Clean & Fine Grain` (6 stocks)
*Linear tabular T-grain & micro-grain emulsions for high detail and neutral precision*

| Film Stock *(full dossier)* | Character & Look | Grain | Preset |
|---|---|---|---|
| **[Kodak T-Max 100](docs/films/05-kodak-tmax-100.md)** | Razor-linear modern tabular emulsion with architectural micro-acutance | Subtle Fine | [`JSON`](presets/05-kodak-tmax-100.json) |
| **[Kodak T-Max 400](docs/films/08-kodak-tmax-400.md)** | Finest-grained 400-speed silver film — neutral shadows, crisp modern bite | Fine | [`JSON`](presets/08-kodak-tmax-400.json) |
| **[Fujifilm Neopan Acros 100 II](docs/films/11-fuji-acros-100.md)** | Ultra-clean velvet blacks and silky Japanese tonal precision | Ultra-Fine | [`JSON`](presets/11-fuji-acros-100.json) |
| **[Ilford Delta 100 Professional](docs/films/13-ilford-delta-100.md)** | Creamy Core-Shell detail with rounder, more luminous highlight roll-off | Subtle Fine | [`JSON`](presets/13-ilford-delta-100.json) |
| **[Ilford Delta 400 Professional](docs/films/14-ilford-delta-400.md)** | Cleaner, tighter grain than HP5+ with classic British open-shadow poise | Fine | [`JSON`](presets/14-ilford-delta-400.json) |
| **[Kodak Technical Pan 2415](docs/films/21-kodak-technical-pan.md)** | Porcelain-smooth continuous tones and 320 lp/mm virtually grainless clarity | Virtually Grainless | [`JSON`](presets/21-kodak-technical-pan.json) |

### 3. `B&W — 3. Classic Punch & Street` (5 stocks)
*Signature mid-century silver-halide midtone snap, condenser depth, and classic contrast*

| Film Stock *(full dossier)* | Character & Look | Grain | Preset |
|---|---|---|---|
| **[Kodak Tri-X 400](docs/films/01-kodak-tri-x-400.md)** | Deep graphic shadows, punchy midtone snap, and unmistakable 35mm cubic grit | Classic 35mm | [`JSON`](presets/01-kodak-tri-x-400.json) |
| **[Fujifilm Neopan 400 Presto](docs/films/16-fuji-neopan-400.md)** | Cult Japanese street stock — deep anchor blacks, electric midtones, tight grain | Fine | [`JSON`](presets/16-fuji-neopan-400.json) |
| **[Kodak Eastman Double-X 5222](docs/films/12-kodak-double-x-5222.md)** | Classic 35mm monochrome cinema — velvety theater blacks & glowing highlights | Classic 35mm | [`JSON`](presets/12-kodak-double-x-5222.json) |
| **[Ilford Pan F Plus 50](docs/films/06-ilford-pan-f-plus-50.md)** | Jewel-like slow-speed contrast with deep inky blacks and gleaming whites | Ultra-Fine | [`JSON`](presets/06-ilford-pan-f-plus-50.json) |
| **[Agfa APX 25](docs/films/18-agfa-apx-25.md)** | Bottomless Leverkusen velvet blacks and bold, luminous upper-midtone pop | Ultra-Fine | [`JSON`](presets/18-agfa-apx-25.json) |

### 4. `B&W — 4. High-Speed, Pushed & Gritty` (6 stocks)
*Chunky nocturnal grain, pushed EI 1600–3200 drama, B&W slide, and vintage European grit*

| Film Stock *(full dossier)* | Character & Look | Grain | Preset |
|---|---|---|---|
| **[Ilford Delta 3200](docs/films/09-ilford-delta-3200.md)** | Smoky charcoal nocturnal floor, soft night-bulb roll-off, bold popcorn grain | Bold / High-ISO | [`JSON`](presets/09-ilford-delta-3200.json) |
| **[Kodak T-Max P3200](docs/films/15-kodak-tmax-p3200.md)** | Tighter, punchier night-street 3200-speed grit with crisp tabular texture | Bold / High-ISO | [`JSON`](presets/15-kodak-tmax-p3200.json) |
| **[Fujifilm Neopan 1600 Super Presto](docs/films/17-fuji-neopan-1600.md)** | Tokyo-night available-light legend — inkier shadows and finer grain than pushed Tri-X | Classic 35mm | [`JSON`](presets/17-fuji-neopan-1600.json) |
| **[Kodak Tri-X 400 Pushed +2 (EI 1600)](docs/films/10-kodak-trix-400-pushed-1600.md)** | Raw 1960s–90s photojournalism grit — crushed graphic blacks and blazing highlights | Bold / High-ISO | [`JSON`](presets/10-kodak-trix-400-pushed-1600.json) |
| **[Agfa Scala 200x](docs/films/20-agfa-scala-200x.md)** | True B&W slide transparency — bottomless projector blacks and shimmering whites | Fine | [`JSON`](presets/20-agfa-scala-200x.json) |
| **[Fomapan 400 Action](docs/films/22-fomapan-400-action.md)** | Old-school Bohemian character — abrupt shadow drop, halation glow, gritty grain | Classic 35mm | [`JSON`](presets/22-fomapan-400-action.json) |

### 5. `B&W — 5. High-Contrast Japanese Hard Print` (5 stocks)
*Bold Grade 4–4.75 contrast with subtle/clean grain and razor GR IV Monochrome acutance*

| Film Stock *(full dossier)* | Character & Look | Grain | Preset |
|---|---|---|---|
| **[Fuji Neopan SS 100 (Seagull G-4)](docs/films/23-fuji-neopan-ss-100-seagull.md)** | Showa-era Tokyo documentary print — lacquer blacks, Grade 4 silver highlights | Subtle Fine | [`JSON`](presets/23-fuji-neopan-ss-100-seagull.json) |
| **[Fuji Acros 100 II (Hard Print G-4)](docs/films/25-fuji-acros-100-hard-print.md)** | Glass-clean architectural minimalism — Acros micro-grain meets Grade 4 contrast | Ultra-Fine | [`JSON`](presets/25-fuji-acros-100-hard-print.json) |
| **[Kodak Technical Pan (HC-110 Hard)](docs/films/27-kodak-techpan-hc110-hard.md)** | Liquid-mercury GR IV acutance — virtually grainless HC-110 graphic snap | Virtually Grainless | [`JSON`](presets/27-kodak-techpan-hc110-hard.json) |
| **[Fuji Neopan 400 (Shinjuku Hard G-4.5)](docs/films/24-fuji-neopan-400-shinjuku-hard.md)** | Shinjuku night-and-asphalt Grade 4.5 drama without muddy pushed-soup grain | Subtle Fine | [`JSON`](presets/24-fuji-neopan-400-shinjuku-hard.json) |
| **[Fuji Minicopy HR II (Hard Print)](docs/films/26-fuji-minicopy-hr-ii.md)** | Provoke-era sumi-ink shadows and chalk-bright concrete — boldest look in the pack | Virtually Grainless | [`JSON`](presets/26-fuji-minicopy-hr-ii.json) |

### 6. `B&W — 6. Darkroom Toning (Stackable)` (6 toners)
*Stackable OKLab darkroom paper baths — [see visual showcase & table above](#stackable-darkroom-paper-toning) or read the [full toning chemistry guide](docs/darkroom-toning.md).*

---

## Under the Hood — Science, Full 27-Stock Reference Grids & Reproducibility

Every preset in this repository is backed by reproducible physics, live headless Vulkan GPU validation across 18 Ricoh GR IV Monochrome DNGs (ISO 160–25,600), and cross-checks against **164 real 35mm film negative scans from 143 independent photographers**.

- **Deep-Dive Guides:** [`METHODOLOGY.md`](METHODOLOGY.md) *(sensitometry, Jones-diagram cascade, darktable-AgX inversion & 6-axis optical benchmarks)* · [`docs/darkroom-toning.md`](docs/darkroom-toning.md) *(OKLab toning chemistry)* · [`samples/MANIFEST.md`](samples/MANIFEST.md) *(DNG & scan attribution)*
- **Full 27-Stock Reference Sheets:** [All 27 Portraits](renders/overview/all-27-portrait-grid.png) · [All 27 High-DR Stress Test](renders/overview/all-27-highdr-grid.png) · [All 27 Transfer Curves](renders/overview/all-27-transfer-curves.png) · [All 27 Grain Ladder (100%)](renders/overview/all-27-grain-ladder-100pct.png) · [Full Toning Proof Sheet](renders/overview/darkroom-toning-sheet.png)

<details>
<summary><strong>Why calibrate specifically on the Ricoh GR IV Monochrome?</strong> (and tips for Bayer color RAWs)</summary>

1. **Pure Luminance Sensor (No Bayer CFA):** Every pixel captures full visible luminance directly; physical yellow, orange, red, or green glass lens filters emulate film spectral sensitivity just as with silver film. *(On Bayer color RAWs, you can also adjust RapidRAW's monochrome channel mixer after applying any preset.)*
2. **Dynamic DNG `BaselineExposure`:** The GR IV Monochrome shifts `BaselineExposure` from `-0.506 EV` (ISO 160) to `+0.494 EV` (ISO 320) and `+0.306 EV` (ISO 12,800–25,600). Calibrating in post-AgX scene-referred space keeps film contrast consistent across every ISO.
3. **Native 6K Grain Scaling:** RapidRAW scales procedural grain relative to `min(W, H) / 1080`. All 27 grain recipes are calibrated to the GR IV Monochrome's `6224×4160` active sensor area (`6192×4128` DNG `DefaultCropSize` output) so grain pitch (`3.4–5.5 px/cycle`) and Zone V RMS (`1.1–17.9 / 255`) track official manufacturer RMS granularity.

</details>

<details>
<summary><strong>Reproducing the Build, 6-Axis Benchmarks & GPU Renders</strong></summary>

```bash
# 1. Digitize primary manufacturer PDF datasheets (vector extraction + 300 DPI verification)
python3 scripts/digitize_datasheets.py

# 2. Rebuild and validate all 27 film presets + 6 stackable darkroom toners
python3 scripts/build_presets.py

# 3. Run full 27-film x 7-scene live GPU validation + overview sheets (86 proof artifacts)
python3 scripts/validate_and_render.py --engine gpu

# 4. Render the 4 large-format README storefront showcase plates on GPU
python3 scripts/render_showcase.py

# 5. Run 6-axis ISO/ANSI B&W optical benchmark (step-wedge sensitometry, grain PSD, slanted-edge MTF)
python3 scripts/benchmark_6axis.py

# 6. Regenerate all 27 dossiers, darkroom toning guide, samples/MANIFEST.md, and README.md
python3 scripts/generate_docs.py
```

</details>

<details>
<summary><strong>Repository Layout</strong></summary>

```text
rapidraw-mono-film-sims/
├── README.md                              # Product overview & 33-preset catalog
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
│   ├── showcase/                          # 4 large-format editorial storefront plates (GPU-rendered)
│   ├── overview/                          # 5 master 27-film & toning comparison sheets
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
    ├── render_showcase.py                 # 4-plate large-format storefront showcase renderer
    └── generate_docs.py                   # Dossier, toning guide, manifest, and README generator
```

</details>

---

## License & Attribution

- Presets, scripts, methodology, and documentation are released under the **MIT License** ([`LICENSE`](LICENSE)).
- Manufacturer technical datasheets belong to Eastman Kodak Company, Harman Technology Ltd. (Ilford), Fujifilm Corporation, Agfa-Gevaert, and Foma Bohemia and are cited for educational sensitometric reference.
- Sample RAW files are © DPReview; third-party 35mm film reference scans remain the copyright of their respective photographers under Creative Commons licenses (full attribution in [`samples/MANIFEST.md`](samples/MANIFEST.md)).
