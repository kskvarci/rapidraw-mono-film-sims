# 04. Ilford FP4 Plus 125

**Preset file:** [`presets/04-ilford-fp4-plus-125.json`](../../presets/04-ilford-fp4-plus-125.json)
**Family:** Fine & Medium-Speed Daylight  |  **Era:** 1968 (FP4) / 1990-present (FP4 Plus)
**Family peers:** [Ilford HP5 Plus 400](./02-ilford-hp5-plus-400.md), [Kodak Plus-X Pan 125](./07-kodak-plus-x-125.md), [Ilford Pan F Plus 50](./06-ilford-pan-f-plus-50.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ilford FP4 Plus Technical Information (Nov 2018, p. 5) |
| **Emulsion / Grain Architecture** | Classic fine cubic silver halide |
| **Reference Chemistry** | Ilford ID-11 / Ilfotec HC (G-bar = 0.62, straight-line gamma = 0.77) |
| **Darkroom Print Model** | Ilford Multigrade fiber Grade 1.75–2.0 diffusion (Q = 1.04) |
| **Datasheet RMS Granularity** | `10` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 125 lines/mm` |
| **Measured Simulation Z5 Grain** | `6.98 / 255` RMS, `4.46 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `4` · Structure `6` · Glow `3` |
| **RapidRAW Grain Parameters** | Amount `28` · Size `38` · Roughness `48` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.071, 0.85, 0.5, 0.316]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **6 independent scans** from **6 unique photographers** (flickr: 4, wikimedia: 2) |

---

## 2. Historical Context & Emulsion Physics

Ilford FP4 Plus 125 is the benchmark medium-speed classic cubic-grain film — prized for five decades for its harmonious balance of fine grain (RMS 10), high resolving power (50/125 lpmm), and effortless exposure latitude. Digitizing the official Ilford Nov 2018 datasheet shows a remarkably graceful, sweeping toe and a controlled straight-line gradient (gamma = 0.77) that rolls smoothly into Zone VIII-IX highlights when paired with Ilford Multigrade Grade 1.75 diffusion paper. Unlike tabular films that can look clinical, FP4+ retains warm, sculptural midtone roundness.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Ilford Multigrade fiber Grade 1.75–2.0 diffusion (Q = 1.04)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Ilford FP4 Plus 125 Transfer Curve](../../renders/films/04-ilford-fp4-plus-125/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  3.5` | ` +3.5` |
| ` 12.0` | `  8.4` | ` -3.6` |
| ` 26.0` | ` 21.0` | ` -5.0` |
| ` 46.0` | ` 42.0` | ` -4.0` |
| ` 72.0` | ` 68.5` | ` -3.5` |
| `102.0` | `104.5` | ` +2.5` |
| `134.0` | `145.5` | `+11.5` |
| `166.0` | `188.5` | `+22.5` |
| `194.0` | `218.5` | `+24.5` |
| `214.0` | `235.5` | `+21.5` |
| `236.0` | `246.5` | `+10.5` |
| `255.0` | `252.5` | ` -2.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Ilford FP4 Plus 125 6-Scene Lighting Contact Sheet](../../renders/films/04-ilford-fp4-plus-125/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `5` (`3`) | `14` (`19`) | `69` (`73`) | `240` (`221`) | `126` (`110`) | `0.11%` |
| Harsh Desert Sun (ISO 160) | `8` (`11`) | `33` (`38`) | `63` (`67`) | `162` (`146`) | `64` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `6` (`7`) | `21` (`26`) | `77` (`79`) | `183` (`160`) | `133` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `3` (`0`) | `5` (`3`) | `28` (`33`) | `200` (`174`) | `111` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `4` (`2`) | `15` (`20`) | `70` (`73`) | `253` (`255`) | `131` (`114`) | `2.15%` |
| Subway Platform (ISO 1250) | `5` (`3`) | `11` (`15`) | `30` (`35`) | `236` (`214`) | `46` (`46`) | `0.19%` |
| Night Neon Puddle (ISO 12800) | `3` (`0`) | `4` (`0`) | `5` (`4`) | `250` (`247`) | `11` (`20`) | `0.00%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **6 real 35mm negative scans** shot and scanned by **6 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Ilford FP4 Plus 125 Real 35mm Scans and 100% Native Crops](../../renders/films/04-ilford-fp4-plus-125/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 53683896@N05 | `Flickr public feed (reference only)` | `3` / `57` / `128` / `255` | `144` | [Source](https://www.flickr.com/photos/53683896@N05/55644005076/) |
| 2 | `wikimedia` | Bernt Sønvisen from Oslo, Norway | `CC BY 4.0` | `6` / `59` / `169` / `255` | `171` | [Source](https://commons.wikimedia.org/wiki/File:Midsummer_-_Flickr_-_Bernt_S%C3%B8nvisen.jpg) |
| 3 | `wikimedia` | Jay DeFehr | `CC BY-SA 4.0` | `5` / `62` / `107` / `253` | `97` | [Source](https://commons.wikimedia.org/wiki/File:My_beautiful_nieces,_Rose_and_Andrea_Nikon_N90S,_Nikkor_AF_DC_105mm_f-2_Ilford_FP4_Plus_Ichor_1-100_20C_8-30_Jobo_CPP2_-_Flickr_-_Jay_DeFehr.jpg) |
| 4 | `flickr` | 44123655@N00 | `Flickr public feed (reference only)` | `14` / `60` / `117` / `242` | `122` | [Source](https://www.flickr.com/photos/badaud/55505038345/) |
| 5 | `flickr` | 7767960@N02 | `Flickr public feed (reference only)` | `16` / `71` / `121` / `253` | `143` | [Source](https://www.flickr.com/photos/7767960@N02/55462503373/) |
| 6 | `flickr` | 78738090@N08 | `Flickr public feed (reference only)` | `3` / `32` / `70` / `233` | `106` | [Source](https://www.flickr.com/photos/philch6/55671609597/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Balanced classic medium-speed gradation, fine tight cubic grain (Z5 RMS 6.98/255), natural shadow separation, and graceful highlight roll-off.
- **Best subjects on GR IV Monochrome:** Daylight landscapes, architecture, studio portraits, travel photography where you want classic silver character without 400-speed grit.
- **Contrast vs family peers:** Finer and tighter than HP5+ 400; warmer and less clinical than Kodak T-Max 100; slightly calmer and more open in the shadows than Ilford Pan F Plus 50.
