# 16. Fujifilm Neopan 400 Presto

**Preset file:** [`presets/16-fuji-neopan-400.json`](../../presets/16-fuji-neopan-400.json)
**Family:** 400-Speed Classics  |  **Era:** 1979-2013 (400PR iconic Japanese street classic)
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
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.179, 0.75, 0.273, 0.158]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Discontinued in 2013 and mourned by street photographers worldwide ever since, Fujifilm Neopan 400 Presto (400PR) combined Japanese high-acutance fine grain (RMS 12, 50/130 lpmm) with one of the most seductive S-curves in 400-speed history. Digitizing Fujifilm Data Sheet AF3-029E (p. 6, D-76 8.75 min) reveals a decisive, compact shadow toe that anchors blacks crisply without muddiness, followed by an electric, brisk midtone rise and a silky highlight shoulder. On the street, Presto delivered Tri-X's graphic authority with nearly the grain refinement of T-Max 400.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Fuji/Polymax Grade 2.35 semi-condenser (Q = 1.07)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Fujifilm Neopan 400 Presto Transfer Curve](../../renders/films/16-fuji-neopan-400/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  3.0` | ` +3.0` |
| ` 12.0` | `  6.0` | ` -6.0` |
| ` 26.0` | ` 14.0` | `-12.0` |
| ` 46.0` | ` 34.0` | `-12.0` |
| ` 72.0` | ` 66.0` | ` -6.0` |
| `102.0` | `105.0` | ` +3.0` |
| `134.0` | `150.0` | `+16.0` |
| `166.0` | `197.0` | `+31.0` |
| `194.0` | `230.0` | `+36.0` |
| `214.0` | `245.0` | `+31.0` |
| `236.0` | `251.0` | `+15.0` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Fujifilm Neopan 400 Presto 6-Scene Lighting Contact Sheet](../../renders/films/16-fuji-neopan-400/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `3` (`2`) | `6` (`13`) | `47` (`58`) | `236` (`200`) | `111` (`98`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `8` (`16`) | `39` (`51`) | `82` (`84`) | `200` (`167`) | `85` (`64`) | `0.00%` |
| River & Rock (ISO 160) | `6` (`11`) | `24` (`37`) | `100` (`97`) | `220` (`182`) | `166` (`124`) | `0.00%` |
| Architectural Louvers (ISO 320) | `3` (`0`) | `4` (`1`) | `11` (`22`) | `187` (`155`) | `88` (`91`) | `0.00%` |
| Studio High-DR (ISO 500) | `3` (`1`) | `6` (`13`) | `47` (`57`) | `251` (`235`) | `118` (`102`) | `0.02%` |
| Subway Platform (ISO 1250) | `3` (`1`) | `5` (`9`) | `13` (`25`) | `231` (`193`) | `33` (`40`) | `0.01%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `3` (`0`) | `4` (`3`) | `252` (`243`) | `6` (`17`) | `0.50%` |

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

- **Signature look:** Electric Japanese street contrast — deep graphic shadow anchor (`p25=7`), brisk expressive midtones (`IQR=130`), luminous clean highlights, and remarkably tight RMS 12 grain (Z5 RMS 8.52/255).
- **Best subjects on GR IV Monochrome:** Candid Tokyo-style street photography, high-energy urban architecture, sunlit shadows, reportage.
- **Contrast vs family peers:** Deeper shadow drop and finer grain than Kodak Tri-X 400; substantially punchier and darker in the shadows than Ilford HP5+ 400 and Delta 400.
