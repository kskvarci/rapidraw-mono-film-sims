# 13. Ilford Delta 100 Professional

**Preset file:** [`presets/13-ilford-delta-100.json`](../../presets/13-ilford-delta-100.json)
**Family:** Fine & Medium-Speed Daylight  |  **Era:** 1992-present
**Family peers:** [Kodak T-Max 100](./05-kodak-tmax-100.md), [Fujifilm Neopan Acros 100 II](./11-fuji-acros-100.md), [Ilford Delta 400 Professional](./14-ilford-delta-400.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ilford Delta 100 Professional Technical Information (Nov 2018, p. 4) |
| **Emulsion / Grain Architecture** | Ilford Core-Shell epitaxial tabular crystal silver halide |
| **Reference Chemistry** | Ilford ID-11 (stock, 8.5 min @ 20 C, G-bar = 0.65, gamma = 0.74) |
| **Darkroom Print Model** | Ilford Multigrade fiber Grade 1.95 diffusion (Q = 1.03) |
| **Datasheet RMS Granularity** | `8` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `63 / 200 lines/mm` |
| **Measured Simulation Z5 Grain** | `4.73 / 255` RMS, `4.00 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `5` · Structure `9` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `19` · Size `31` · Roughness `30` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.35, 0.695, 0.186, 0.068]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 5, wikimedia: 3) |

---

## 2. Historical Context & Emulsion Physics

Ilford Delta 100 Professional is HARMAN/Ilford's modern tabular answer to Kodak T-Max 100 — engineered using proprietary Core-Shell epitaxial crystal growth where an iodide-rich core is wrapped in a bromide-rich shell. Digitizing the official Ilford Nov 2018 datasheet (ID-11 8.5 min) shows an ultra-clean base+fog (`D_min = 0.09`), a crisp, smooth toe, and a brisk straight-line gradient (`gamma = 0.74`) that rolls slightly more gently at the top of the highlight scale than T-Max 100's razor-straight line. Its RMS 8 granularity and 63/200 lpmm resolving power rival T-Max 100 while preserving Ilford's signature creamy British midtone polish.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Ilford Multigrade fiber Grade 1.95 diffusion (Q = 1.03)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Ilford Delta 100 Professional Transfer Curve](../../renders/films/13-ilford-delta-100/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.5` | ` +2.5` |
| ` 12.0` | `  5.6` | ` -6.4` |
| ` 26.0` | ` 14.5` | `-11.5` |
| ` 46.0` | ` 32.8` | `-13.2` |
| ` 72.0` | ` 59.5` | `-12.5` |
| `102.0` | ` 95.2` | ` -6.8` |
| `134.0` | `141.5` | ` +7.5` |
| `166.0` | `196.9` | `+30.9` |
| `194.0` | `234.7` | `+40.7` |
| `214.0` | `248.6` | `+34.6` |
| `236.0` | `252.7` | `+16.7` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Ilford Delta 100 Professional 6-Scene Lighting Contact Sheet](../../renders/films/13-ilford-delta-100/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `3` (`3`) | `10` (`19`) | `60` (`73`) | `251` (`221`) | `125` (`110`) | `0.43%` |
| Harsh Desert Sun (ISO 160) | `5` (`11`) | `25` (`38`) | `54` (`67`) | `163` (`146`) | `62` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `4` (`7`) | `15` (`26`) | `68` (`79`) | `188` (`160`) | `137` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`0`) | `3` (`3`) | `20` (`33`) | `212` (`174`) | `105` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `3` (`2`) | `10` (`20`) | `61` (`73`) | `254` (`255`) | `133` (`114`) | `5.59%` |
| Subway Platform (ISO 1250) | `3` (`3`) | `7` (`15`) | `22` (`35`) | `249` (`214`) | `41` (`46`) | `0.66%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `3` (`0`) | `3` (`4`) | `254` (`247`) | `7` (`20`) | `1.51%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Ilford Delta 100 Professional Real 35mm Scans and 100% Native Crops](../../renders/films/13-ilford-delta-100/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 32324938@N00 | `Flickr public feed (reference only)` | `31` / `109` / `192` / `251` | `118` | [Source](https://www.flickr.com/photos/arnolo/55637447555/) |
| 2 | `wikimedia` | madras91 | `CC BY 2.0` | `12` / `88` / `163` / `244` | `126` | [Source](https://commons.wikimedia.org/wiki/File:A_celebrity_(42221980034).jpg) |
| 3 | `flickr` | 33182025@N00 | `Flickr public feed (reference only)` | `31` / `79` / `121` / `240` | `87` | [Source](https://www.flickr.com/photos/axle81401/55592950291/) |
| 4 | `wikimedia` | Matthew Paul  Argall from Australia | `CC BY 2.0` | `31` / `142` / `193` / `246` | `76` | [Source](https://commons.wikimedia.org/wiki/File:Shadow_-_Flickr_-_Matthew_Paul_Argall.jpg) |
| 5 | `wikimedia` | incidencematrix | `CC BY 2.0` | `7` / `56` / `97` / `254` | `106` | [Source](https://commons.wikimedia.org/wiki/File:The_Hour_Is_Late_-_Flickr_-_incidencematrix.jpg) |
| 6 | `flickr` | 14689635@N07 | `Flickr public feed (reference only)` | `4` / `35` / `57` / `132` | `38` | [Source](https://www.flickr.com/photos/ailk/55672175304/) |
| 7 | `flickr` | 204070023@N04 | `Flickr public feed (reference only)` | `10` / `24` / `45` / `191` | `58` | [Source](https://www.flickr.com/photos/eliemoughanni/55669780227/) |
| 8 | `flickr` | 195797446@N03 | `Flickr public feed (reference only)` | `21` / `82` / `147` / `240` | `110` | [Source](https://www.flickr.com/photos/195797446@N03/55670416010/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Modern ultra-fine Core-Shell elegance (Z5 RMS 4.73/255), luminous creamy highlights (`p99=251`), clean velvety blacks, and crisp architectural detail.
- **Best subjects on GR IV Monochrome:** Fine-art landscapes, studio portraits, architectural minimalism, high-detail daylight scenes.
- **Contrast vs family peers:** Slightly smoother highlight shoulder and rounder midtone transition than Kodak T-Max 100; marginally livelier highlight sparkle than Fuji Acros 100 II; much finer grain than FP4+ 125.
