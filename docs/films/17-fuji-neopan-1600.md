# 17. Fujifilm Neopan 1600 Super Presto

**Preset file:** [`presets/17-fuji-neopan-1600.json`](../../presets/17-fuji-neopan-1600.json)
**RapidRAW Folder:** `B&W — 4. High-Speed, Pushed & Gritty`  |  **Family:** High-Speed & Character  |  **Era:** 1986-2010 (1600SP cult available-light noir legend)
**Family peers:** [Fujifilm Neopan 400 Presto](./16-fuji-neopan-400.md), [Kodak T-Max P3200](./15-kodak-tmax-p3200.md), [Kodak Tri-X 400 Pushed +2 (EI 1600)](./10-kodak-trix-400-pushed-1600.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Fujifilm Data Sheet AF3-071E (p. 6 characteristic curve) |
| **Emulsion / Grain Architecture** | High-speed Fujifilm low-fog fine-grain silver halide |
| **Reference Chemistry** | Kodak D-76 (stock, 5.25 min @ 20 C, G-bar = 0.65, gamma = 0.69) |
| **Darkroom Print Model** | Polymax Grade 2.30 semi-condenser (Q = 1.09) |
| **Datasheet RMS Granularity** | `16` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `40 / 110 lines/mm` |
| **Measured Simulation Z5 Grain** | `11.10 / 255` RMS, `4.95 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `6` · Structure `8` · Glow `5` |
| **RapidRAW Grain Parameters** | Amount `44` · Size `47` · Roughness `64` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.461, 1.19, 0.795, 0.553]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Fujifilm Neopan 1600 Super Presto (1600SP) achieved cult status among documentary and concert photographers for doing what no other ultra-fast film could: delivering true EI 1600 low-light speed with astonishingly low base+fog (`D_min = 0.23`), remarkably tight RMS 16 grain (matching standard 400-speed HP5+!), and moody, high-drama shadows. Digitizing Fujifilm Data Sheet AF3-071E (p. 6, D-76 5.25 min) confirms its signature rapid development curve: a steep drop through the shadow toe into rich noir blacks (`p25=4`), luminous sculpted midtones, and a forgiving shoulder that tames bare tungsten bulbs and streetlamps (`0.03%` clip on Studio High-DR).

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Polymax Grade 2.30 semi-condenser (Q = 1.09)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Fujifilm Neopan 1600 Super Presto Transfer Curve](../../renders/films/17-fuji-neopan-1600/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.5` | ` +2.5` |
| ` 12.0` | `  3.0` | ` -9.0` |
| ` 26.0` | `  3.6` | `-22.4` |
| ` 46.0` | ` 10.8` | `-35.2` |
| ` 72.0` | ` 43.0` | `-29.0` |
| `102.0` | ` 80.1` | `-21.9` |
| `134.0` | `119.7` | `-14.3` |
| `166.0` | `159.3` | ` -6.7` |
| `194.0` | `200.2` | ` +6.2` |
| `214.0` | `224.0` | `+10.0` |
| `236.0` | `241.5` | ` +5.5` |
| `255.0` | `252.0` | ` -3.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Fujifilm Neopan 1600 Super Presto 6-Scene Lighting Contact Sheet](../../renders/films/17-fuji-neopan-1600/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `2` (`5`) | `4` (`21`) | `34` (`66`) | `236` (`226`) | `113` (`110`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `3` (`13`) | `6` (`35`) | `28` (`60`) | `144` (`150`) | `60` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `3` (`9`) | `4` (`26`) | `44` (`72`) | `170` (`166`) | `127` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`1`) | `3` (`5`) | `5` (`30`) | `191` (`182`) | `83` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `2` (`4`) | `4` (`21`) | `34` (`65`) | `251` (`252`) | `120` (`116`) | `0.03%` |
| Subway Platform (ISO 1250) | `2` (`5`) | `3` (`16`) | `5` (`32`) | `231` (`220`) | `19` (`40`) | `0.01%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `2` (`1`) | `3` (`6`) | `250` (`252`) | `2` (`21`) | `0.01%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fujifilm Neopan 1600 Super Presto Real 35mm Scans and 100% Native Crops](../../renders/films/17-fuji-neopan-1600/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 44880182@N07 | `Flickr public feed (reference only)` | `149` / `210` / `222` / `248` | `21` | [Source](https://www.flickr.com/photos/scottadolan/55666944442/) |
| 2 | `wikimedia` | Rama | `CC BY-SA 2.0 fr` | `1` / `9` / `18` / `255` | `48` | [Source](https://commons.wikimedia.org/wiki/File:Colt-armee-1860-Negative0-03-03(1).jpg) |
| 3 | `wikimedia` | Markus Winkler (markuswinkler.de) | `CC BY 4.0` | `8` / `13` / `38` / `243` | `77` | [Source](https://commons.wikimedia.org/wiki/File:Friedrichtstra%C3%9Fe_T%C3%BCbingen_bei_Nacht_2012_(Neopan_1600_%2B_Nikon_EM).jpg) |
| 4 | `wikimedia` | Acabashi | `CC BY-SA 4.0` | `0` / `13` / `87` / `248` | `156` | [Source](https://commons.wikimedia.org/wiki/File:Fuji_Neopan_1600_-_DXO_PhotoLab.jpg) |
| 5 | `wikimedia` | boklm | `CC0` | `0` / `1` / `10` / `255` | `32` | [Source](https://commons.wikimedia.org/wiki/File:Gare_d%27Austerlitz_bw_2009_08.jpg) |
| 6 | `flickr` | 91030041@N04 | `Flickr public feed (reference only)` | `0` / `0` / `0` / `206` | `22` | [Source](https://www.flickr.com/photos/thierrymezenge/55665813524/) |
| 7 | `flickr` | 42539973@N00 | `Flickr public feed (reference only)` | `28` / `47` / `99` / `213` | `101` | [Source](https://www.flickr.com/photos/gazkinz/55586769588/) |
| 8 | `flickr` | 11954252@N00 | `Flickr public feed (reference only)` | `5` / `218` / `229` / `244` | `16` | [Source](https://www.flickr.com/photos/11954252@N00/55542490084/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Sleek available-light noir — inkier shadows and dramatically finer, cleaner grain (Z5 RMS 11.10/255) than Delta 3200 or pushed Tri-X, with controlled nocturnal highlights.
- **Best subjects on GR IV Monochrome:** Rainy night streets, jazz clubs, dimly lit cafes, dramatic available-light portraits.
- **Contrast vs family peers:** Finer grain and deeper blacks than Kodak T-Max P3200 and Ilford Delta 3200; smoother highlight preservation than Tri-X 400 Pushed +2.
