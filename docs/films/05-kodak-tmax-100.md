# 05. Kodak T-Max 100

**Preset file:** [`presets/05-kodak-tmax-100.json`](../../presets/05-kodak-tmax-100.json)
**Family:** Fine & Medium-Speed Daylight  |  **Era:** 1986-present (100TMX)
**Family peers:** [Fujifilm Neopan Acros 100 II](./11-fuji-acros-100.md), [Kodak T-Max 400](./08-kodak-tmax-400.md), [Kodak Plus-X Pan 125](./07-kodak-plus-x-125.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication F-4016 (Rev. 2018, p. 8 vector) |
| **Emulsion / Grain Architecture** | Kodak T-Grain (flat tabular silver-halide crystals) |
| **Reference Chemistry** | Kodak D-76 (stock, 7.5 min @ 20 C, gamma = 0.69) |
| **Darkroom Print Model** | Kodak Polymax Grade 1.95 diffusion/semi-condenser (Q = 1.03) |
| **Datasheet RMS Granularity** | `8` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `63 / 200 lines/mm (MTF > 105% at 15 cyc/mm)` |
| **Measured Simulation Z5 Grain** | `4.39 / 255` RMS, `3.94 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `6` · Structure `10` · Glow `1` |
| **RapidRAW Grain Parameters** | Amount `18` · Size `30` · Roughness `28` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.036, 0.775, 0.386, 0.263]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **6 independent scans** from **6 unique photographers** (flickr: 4, wikimedia: 2) |

---

## 2. Historical Context & Emulsion Physics

Introduced in 1986, Kodak T-Max 100 (100TMX) revolutionized black-and-white sensitometry by replacing chunky cubic crystals with flat, light-efficient T-Grain tabular crystals. The Kodak F-4016 PDF vector curve reveals one of the straightest characteristic lines ever engineered in silver film: crisp shadow separation straight off the toe, linear midtones, and unyielding highlight separation all the way up to D > 2.5. Its MTF exceeds 105% at 15 cycles/mm (chemical adjacency edge effects) with 63/200 lpmm resolving power and ultra-fine RMS 8 granularity.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Grade 1.95 diffusion/semi-condenser (Q = 1.03)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Kodak T-Max 100 Transfer Curve](../../renders/films/05-kodak-tmax-100/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.5` | ` +2.5` |
| ` 12.0` | `  5.2` | ` -6.8` |
| ` 26.0` | ` 13.5` | `-12.5` |
| ` 46.0` | ` 34.5` | `-11.5` |
| ` 72.0` | ` 67.5` | ` -4.5` |
| `102.0` | `107.0` | ` +5.0` |
| `134.0` | `152.5` | `+18.5` |
| `166.0` | `196.5` | `+30.5` |
| `194.0` | `225.5` | `+31.5` |
| `214.0` | `241.0` | `+27.0` |
| `236.0` | `249.5` | `+13.5` |
| `255.0` | `254.5` | ` -0.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Kodak T-Max 100 6-Scene Lighting Contact Sheet](../../renders/films/05-kodak-tmax-100/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `3` (`3`) | `9` (`19`) | `68` (`73`) | `245` (`221`) | `138` (`110`) | `0.30%` |
| Harsh Desert Sun (ISO 160) | `5` (`11`) | `25` (`38`) | `61` (`67`) | `170` (`146`) | `74` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `4` (`7`) | `14` (`26`) | `77` (`79`) | `190` (`160`) | `147` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`0`) | `3` (`3`) | `20` (`33`) | `208` (`174`) | `117` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `3` (`2`) | `9` (`20`) | `70` (`73`) | `255` (`255`) | `145` (`114`) | `4.86%` |
| Subway Platform (ISO 1250) | `3` (`3`) | `6` (`15`) | `22` (`35`) | `242` (`214`) | `47` (`46`) | `0.47%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `3` (`0`) | `3` (`4`) | `253` (`247`) | `6` (`20`) | `1.30%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **6 real 35mm negative scans** shot and scanned by **6 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak T-Max 100 Real 35mm Scans and 100% Native Crops](../../renders/films/05-kodak-tmax-100/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 154377259@N04 | `Flickr public feed (reference only)` | `20` / `46` / `88` / `251` | `127` | [Source](https://www.flickr.com/photos/154377259@N04/55644342588/) |
| 2 | `flickr` | 135302578@N07 | `Flickr public feed (reference only)` | `22` / `39` / `218` / `251` | `208` | [Source](https://www.flickr.com/photos/tomschulz/55601450090/) |
| 3 | `wikimedia` | Toomore Chiang | `CC BY 3.0` | `9` / `14` / `39` / `236` | `155` | [Source](https://commons.wikimedia.org/wiki/File:%E4%BA%AC%E9%83%BD_Kyoto_Japan_Kodak_Tmax_Nikon_Fm2_(163244715).jpeg) |
| 4 | `flickr` | 96009702@N08 | `Flickr public feed (reference only)` | `1` / `24` / `144` / `244` | `187` | [Source](https://www.flickr.com/photos/evan_tchelepi/55591305145/) |
| 5 | `flickr` | 196454174@N03 | `Flickr public feed (reference only)` | `22` / `104` / `149` / `240` | `67` | [Source](https://www.flickr.com/photos/erwinvdbosch/55580208701/) |
| 6 | `wikimedia` | Alexey Komarov | `CC BY 3.0` | `26` / `176` / `206` / `252` | `56` | [Source](https://commons.wikimedia.org/wiki/File:Lago-Naki_-_panoramio_(8).jpg) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Razor-sharp architectural clarity, crisp deep blacks, linear silvery midtones, luminous unmuddied highlights, and virtually invisible ultra-fine grain (Z5 RMS 4.39/255).
- **Best subjects on GR IV Monochrome:** Fine-art landscapes, architecture, product/still life, intricate textures where the GR IV Monochrome's CFA-free 26MP sensor shines.
- **Contrast vs family peers:** Crisper, cleaner, and more linear than FP4+ 125 and Plus-X 125; marginally coarser and slightly punchier in midtones than Fuji Acros 100 II.
