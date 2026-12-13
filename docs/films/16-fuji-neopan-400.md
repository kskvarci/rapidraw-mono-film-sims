# 16. Fujifilm Neopan 400 Presto

**Preset file:** [`presets/16-fuji-neopan-400.json`](../../presets/16-fuji-neopan-400.json)
**RapidRAW Folder:** `B&W — 3. Classic Punch & Street`  |  **Family:** 400-Speed Classics  |  **Era:** 1979-2013 (400PR iconic Japanese street classic)
**Family peers:** [Kodak Tri-X 400](./01-kodak-tri-x-400.md), [Fujifilm Neopan 1600 Super Presto](./17-fuji-neopan-1600.md), [Ilford Delta 400 Professional](./14-ilford-delta-400.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Fujifilm Data Sheet AF3-029E (p. 6 characteristic curve) |
| **Emulsion / Grain Architecture** | Fujifilm hybrid fine-grain silver halide (panchromatic) |
| **Reference Chemistry** | Kodak D-76 (stock, 8.75 min @ 20 C, G-bar = 0.65, gamma = 0.66) |
| **Darkroom Print Model** | Fuji/Polymax Grade 2.35 semi-condenser (Q = 1.07) |
| **Datasheet RMS Granularity** | `12` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 130 lines/mm` |
| **Measured Simulation Z5 Grain** | `8.57 / 255` RMS, `4.61 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `6` · Structure `9` · Glow `3` |
| **RapidRAW Grain Parameters** | Amount `34` · Size `41` · Roughness `52` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.271, 1.18, 0.786, 0.532]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Discontinued in 2013 and mourned by street photographers worldwide ever since, Fujifilm Neopan 400 Presto (400PR) combined Japanese high-acutance fine grain (RMS 12, 50/130 lpmm) with one of the most seductive S-curves in 400-speed history. Digitizing Fujifilm Data Sheet AF3-029E (p. 6, D-76 8.75 min) reveals a decisive, compact shadow toe that anchors blacks crisply without muddiness, followed by an electric, brisk midtone rise and a silky highlight shoulder. On the street, Presto delivered Tri-X's graphic authority with nearly the grain refinement of T-Max 400.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Fuji/Polymax Grade 2.35 semi-condenser (Q = 1.07)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Fujifilm Neopan 400 Presto Transfer Curve](../../renders/films/16-fuji-neopan-400/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.0` | ` +2.0` |
| ` 12.0` | `  2.3` | ` -9.7` |
| ` 26.0` | `  3.5` | `-22.5` |
| ` 46.0` | ` 11.3` | `-34.7` |
| ` 72.0` | ` 42.2` | `-29.8` |
| `102.0` | ` 85.4` | `-16.6` |
| `134.0` | `126.1` | ` -7.9` |
| `166.0` | `166.9` | ` +0.9` |
| `194.0` | `202.5` | ` +8.5` |
| `214.0` | `226.1` | `+12.1` |
| `236.0` | `243.4` | ` +7.4` |
| `255.0` | `253.5` | ` -1.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Fujifilm Neopan 400 Presto 6-Scene Lighting Contact Sheet](../../renders/films/16-fuji-neopan-400/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `2` (`5`) | `3` (`21`) | `33` (`66`) | `238` (`226`) | `120` (`110`) | `0.04%` |
| Harsh Desert Sun (ISO 160) | `2` (`13`) | `6` (`35`) | `27` (`60`) | `149` (`150`) | `63` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `2` (`9`) | `4` (`26`) | `44` (`72`) | `174` (`166`) | `134` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`1`) | `2` (`5`) | `5` (`30`) | `194` (`182`) | `90` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `2` (`4`) | `3` (`21`) | `33` (`65`) | `252` (`252`) | `128` (`116`) | `0.81%` |
| Subway Platform (ISO 1250) | `2` (`5`) | `3` (`16`) | `5` (`32`) | `233` (`220`) | `19` (`40`) | `0.18%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `2` (`1`) | `2` (`6`) | `252` (`252`) | `1` (`21`) | `0.35%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fujifilm Neopan 400 Presto Real 35mm Scans and 100% Native Crops](../../renders/films/16-fuji-neopan-400/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 8239887@N03 | `Flickr public feed (reference only)` | `11` / `70` / `147` / `254` | `145` | [Source](https://www.flickr.com/photos/mattbell/55548144062/) |
| 2 | `wikimedia` | Marco Pasqualotto | `CC BY 3.0` | `5` / `57` / `119` / `255` | `105` | [Source](https://commons.wikimedia.org/wiki/File:Banner_(28954481).jpeg) |
| 3 | `wikimedia` | Markus Winkler (markuswinkler.de) | `CC BY 4.0` | `9` / `68` / `206` / `249` | `171` | [Source](https://commons.wikimedia.org/wiki/File:Belsener_Kapelle_auf_Neopan.jpg) |
| 4 | `wikimedia` | Jim Fischer from Portland, Oregon, USA | `CC BY 2.0` | `25` / `57` / `78` / `237` | `68` | [Source](https://commons.wikimedia.org/wiki/File:Empty_Bus_in_LA.jpg) |
| 5 | `wikimedia` | Dolly Salazar | `CC BY-SA 4.0` | `13` / `44` / `131` / `247` | `188` | [Source](https://commons.wikimedia.org/wiki/File:Lime_Kiln_Lighthouse_(2).jpg) |
| 6 | `flickr` | 200787716@N02 | `Flickr public feed (reference only)` | `14` / `31` / `66` / `234` | `121` | [Source](https://www.flickr.com/photos/200787716@N02/55071705871/) |
| 7 | `flickr` | 64073503@N05 | `Flickr public feed (reference only)` | `15` / `39` / `97` / `255` | `134` | [Source](https://www.flickr.com/photos/ne_pas_toucher/51751901608/) |
| 8 | `flickr` | 146574773@N08 | `Flickr public feed (reference only)` | `4` / `11` / `40` / `255` | `193` | [Source](https://www.flickr.com/photos/146574773@N08/31874505944/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Electric Japanese street contrast — deep graphic shadow anchor (`p25=3`), brisk expressive midtones (`IQR=120–128`), luminous clean highlights, and remarkably tight RMS 12 grain (Z5 RMS 8.57/255).
- **Best subjects on GR IV Monochrome:** Candid Tokyo-style street photography, high-energy urban architecture, sunlit shadows, reportage.
- **Contrast vs family peers:** Deeper shadow drop and finer grain than Kodak Tri-X 400; substantially punchier and darker in the shadows than Ilford HP5+ 400 and Delta 400.
