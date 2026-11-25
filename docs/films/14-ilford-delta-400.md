# 14. Ilford Delta 400 Professional

**Preset file:** [`presets/14-ilford-delta-400.json`](../../presets/14-ilford-delta-400.json)
**Family:** 400-Speed Classics  |  **Era:** 1990-present (redesigned 2001)
**Family peers:** [Ilford HP5 Plus 400](./02-ilford-hp5-plus-400.md), [Kodak T-Max 400](./08-kodak-tmax-400.md), [Ilford Delta 100 Professional](./13-ilford-delta-100.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ilford Delta 400 Professional Technical Information (Nov 2018, p. 4) |
| **Emulsion / Grain Architecture** | Ilford Core-Shell epitaxial tabular crystal silver halide |
| **Reference Chemistry** | Ilford ID-11 (stock, 8 min @ 20 C, G-bar = 0.62, gamma = 0.69) |
| **Darkroom Print Model** | Ilford Multigrade fiber Grade 2.05 diffusion (Q = 1.04) |
| **Datasheet RMS Granularity** | `11` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 145 lines/mm` |
| **Measured Simulation Z5 Grain** | `7.56 / 255` RMS, `4.45 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `4` · Structure `7` · Glow `3` |
| **RapidRAW Grain Parameters** | Amount `30` · Size `39` · Roughness `44` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.179, 0.8, 0.409, 0.158]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Ilford Delta 400 Professional bridges the gap between classic HP5 Plus 400 and Kodak T-Max 400. Its 2001 second-generation Core-Shell emulsion delivers tight RMS 11 granularity and 50/145 lpmm resolving power — noticeably finer and cleaner than HP5+ while retaining Ilford's beloved open-shadow poise. Digitizing the official Ilford Nov 2018 datasheet (ID-11 8 min) reveals a moderate straight-line gradient (`gamma = 0.69`) with a gentle, wide-latitude toe and a protective upper shoulder that handles backlit highlights gracefully.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Ilford Multigrade fiber Grade 2.05 diffusion (Q = 1.04)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Ilford Delta 400 Professional Transfer Curve](../../renders/films/14-ilford-delta-400/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  4.0` | ` +4.0` |
| ` 12.0` | `  8.0` | ` -4.0` |
| ` 26.0` | ` 19.0` | ` -7.0` |
| ` 46.0` | ` 41.0` | ` -5.0` |
| ` 72.0` | ` 70.0` | ` -2.0` |
| `102.0` | `106.0` | ` +4.0` |
| `134.0` | `147.0` | `+13.0` |
| `166.0` | `192.0` | `+26.0` |
| `194.0` | `225.0` | `+31.0` |
| `214.0` | `241.0` | `+27.0` |
| `236.0` | `250.0` | `+14.0` |
| `255.0` | `253.0` | ` -2.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Ilford Delta 400 Professional 6-Scene Lighting Contact Sheet](../../renders/films/14-ilford-delta-400/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `4` (`2`) | `9` (`13`) | `53` (`58`) | `231` (`200`) | `108` (`98`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `10` (`16`) | `46` (`51`) | `85` (`84`) | `194` (`167`) | `77` (`64`) | `0.00%` |
| River & Rock (ISO 160) | `8` (`11`) | `31` (`37`) | `101` (`97`) | `214` (`182`) | `154` (`124`) | `0.00%` |
| Architectural Louvers (ISO 320) | `4` (`0`) | `5` (`1`) | `16` (`22`) | `181` (`155`) | `89` (`91`) | `0.00%` |
| Studio High-DR (ISO 500) | `4` (`1`) | `9` (`13`) | `53` (`57`) | `250` (`235`) | `114` (`102`) | `0.00%` |
| Subway Platform (ISO 1250) | `4` (`1`) | `7` (`9`) | `18` (`25`) | `226` (`193`) | `37` (`40`) | `0.00%` |
| Night Neon Puddle (ISO 12800) | `3` (`0`) | `4` (`0`) | `5` (`3`) | `251` (`243`) | `8` (`17`) | `0.03%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Ilford Delta 400 Professional Real 35mm Scans and 100% Native Crops](../../renders/films/14-ilford-delta-400/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 19109134@N00 | `Flickr public feed (reference only)` | `36` / `107` / `156` / `224` | `80` | [Source](https://www.flickr.com/photos/ozgfk/55668282750/) |
| 2 | `wikimedia` | biosfear | `CC BY 2.0` | `46` / `86` / `107` / `254` | `45` | [Source](https://commons.wikimedia.org/wiki/File:2018-163_-_Flickr_-_biosfear.jpg) |
| 3 | `flickr` | 142702910@N03 | `Flickr public feed (reference only)` | `25` / `67` / `233` / `254` | `175` | [Source](https://www.flickr.com/photos/svennds/55663379004/) |
| 4 | `wikimedia` | Baly Wu from Taipei | `CC BY 2.0` | `32` / `67` / `112` / `245` | `102` | [Source](https://commons.wikimedia.org/wiki/File:2018_%E5%8F%B0%E5%8C%97%E5%90%9B%E6%82%85_-_Flickr_-_BALY_WU.jpg) |
| 5 | `wikimedia` | Andrew Basterfield | `CC BY-SA 2.0` | `15` / `35` / `62` / `227` | `69` | [Source](https://commons.wikimedia.org/wiki/File:Alley_(explored)_-_Flickr_-_andrewbasterfield.jpg) |
| 6 | `wikimedia` | Robin Férand | `CC BY 3.0` | `36` / `91` / `154` / `233` | `114` | [Source](https://commons.wikimedia.org/wiki/File:Awaken_Stream_(212265065).jpeg) |
| 7 | `flickr` | 33182025@N00 | `Flickr public feed (reference only)` | `34` / `73` / `99` / `241` | `57` | [Source](https://www.flickr.com/photos/axle81401/55671958982/) |
| 8 | `flickr` | 39410773@N05 | `Flickr public feed (reference only)` | `44` / `72` / `118` / `240` | `87` | [Source](https://www.flickr.com/photos/javfutura/55664816437/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Clean, refined 400-speed versatility — tight Core-Shell grain (Z5 RMS 7.53/255), poised midtone separation, natural shadow detail, and forgiving highlight roll-off.
- **Best subjects on GR IV Monochrome:** Everyday documentary, environmental portraiture, travel reportage, mixed indoor/outdoor light.
- **Contrast vs family peers:** Cleaner and tighter grain than HP5+ 400 and Tri-X 400; warmer, slightly softer highlight shoulder than Kodak T-Max 400; less shadow crush than Fuji Neopan 400 Presto.
