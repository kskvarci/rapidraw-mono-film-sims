# RapidRAW Classic B&W Film Simulations (Ricoh GR IV Monochrome)

Scientifically derived, empirically validated **1960s–2000s classic black-and-white film simulation presets** for **[RapidRAW](https://github.com/CyberTimon/RapidRAW) (v1.7.0+)**, calibrated specifically for the **Ricoh GR IV Monochrome** (14-bit LinearRaw monochrome DNG).

Every preset in this repository is derived from **primary manufacturer technical datasheets** (Kodak, Ilford, Fujifilm), cascaded through a physical **darkroom Jones-diagram paper model**, inverted analytically against RapidRAW's **AgX tone mapper**, tested across **18 real Ricoh GR IV Monochrome DNGs (ISO 160–25,600)**, and cross-checked against **92 real 35mm film negative scans from 84 independent photographers**.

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
| 01 | **[Kodak Tri-X 400](docs/films/01-kodak-tri-x-400.md)** | 400-Speed Classics | `17` | `11.4/255` (`5.1px`) | `46/48/72` | 8 scans (8 authors) | [`01-kodak-tri-x-400.json`](presets/01-kodak-tri-x-400.json) |
| 02 | **[Ilford HP5 Plus 400](docs/films/02-ilford-hp5-plus-400.md)** | 400-Speed Classics | `16` | `10.5/255` (`4.9px`) | `42/46/58` | 8 scans (8 authors) | [`02-ilford-hp5-plus-400.json`](presets/02-ilford-hp5-plus-400.json) |
| 03 | **[Ilford XP2 Super 400](docs/films/03-ilford-xp2-super-400.md)** | 400-Speed Classics | `8.5` | `5.9/255` (`4.2px`) | `24/36/32` | 8 scans (8 authors) | [`03-ilford-xp2-super-400.json`](presets/03-ilford-xp2-super-400.json) |
| 04 | **[Ilford FP4 Plus 125](docs/films/04-ilford-fp4-plus-125.md)** | Fine & Medium-Speed Daylight | `10` | `7.0/255` (`4.5px`) | `28/38/48` | 6 scans (6 authors) | [`04-ilford-fp4-plus-125.json`](presets/04-ilford-fp4-plus-125.json) |
| 05 | **[Kodak T-Max 100](docs/films/05-kodak-tmax-100.md)** | Fine & Medium-Speed Daylight | `8` | `4.4/255` (`3.9px`) | `18/30/28` | 6 scans (6 authors) | [`05-kodak-tmax-100.json`](presets/05-kodak-tmax-100.json) |
| 06 | **[Ilford Pan F Plus 50](docs/films/06-ilford-pan-f-plus-50.md)** | Fine & Medium-Speed Daylight | `7.5` | `3.9/255` (`3.9px`) | `16/28/34` | 8 scans (8 authors) | [`06-ilford-pan-f-plus-50.json`](presets/06-ilford-pan-f-plus-50.json) |
| 07 | **[Kodak Plus-X Pan 125](docs/films/07-kodak-plus-x-125.md)** | Fine & Medium-Speed Daylight | `10` | `7.5/255` (`4.6px`) | `30/40/54` | 8 scans (8 authors) | [`07-kodak-plus-x-125.json`](presets/07-kodak-plus-x-125.json) |
| 08 | **[Kodak T-Max 400](docs/films/08-kodak-tmax-400.md)** | 400-Speed Classics | `10` | `7.2/255` (`4.3px`) | `29/36/36` | 8 scans (8 authors) | [`08-kodak-tmax-400.json`](presets/08-kodak-tmax-400.json) |
| 09 | **[Ilford Delta 3200](docs/films/09-ilford-delta-3200.md)** | High-Speed & Character | `28` | `17.6/255` (`5.5px`) | `72/68/84` | 8 scans (8 authors) | [`09-ilford-delta-3200.json`](presets/09-ilford-delta-3200.json) |
| 10 | **[Kodak Tri-X 400 Pushed +2 (EI 1600)](docs/films/10-kodak-trix-400-pushed-1600.md)** | High-Speed & Character | `24` | `15.7/255` (`5.5px`) | `66/58/86` | 8 scans (8 authors) | [`10-kodak-trix-400-pushed-1600.json`](presets/10-kodak-trix-400-pushed-1600.json) |
| 11 | **[Fujifilm Neopan Acros 100 II](docs/films/11-fuji-acros-100.md)** | Fine & Medium-Speed Daylight | `7` | `3.5/255` (`3.7px`) | `14/26/22` | 8 scans (8 authors) | [`11-fuji-acros-100.json`](presets/11-fuji-acros-100.json) |
| 12 | **[Kodak Eastman Double-X 5222](docs/films/12-kodak-double-x-5222.md)** | High-Speed & Character | `14` | `9.9/255` (`5.0px`) | `40/46/66` | 8 scans (8 authors) | [`12-kodak-double-x-5222.json`](presets/12-kodak-double-x-5222.json) |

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
│   └── MANIFEST.md                        # Provenance for 18 DPReview DNGs + 92 real 35mm scans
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
