# 09. Ilford Delta 3200

**Preset file:** [`presets/09-ilford-delta-3200.json`](../../presets/09-ilford-delta-3200.json)
**Family:** High-Speed & Character  |  **Era:** 1998-present (EI 3200 pushed from ISO 1000 core-shell)
**Family peers:** [Kodak Tri-X 400 Pushed +2 (EI 1600)](./10-kodak-trix-400-pushed-1600.md), [Ilford HP5 Plus 400](./02-ilford-hp5-plus-400.md), [Kodak Eastman Double-X 5222](./12-kodak-double-x-5222.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ilford Delta 3200 Technical Information (Nov 2018, p. 5) |
| **Emulsion / Grain Architecture** | Large high-speed Core-Shell tabular silver halide |
| **Reference Chemistry** | Ilford Microphen / Ilfotec DD-X 1+4 (9 min @ 20 C, gamma = 0.57, D_min = 0.32) |
| **Darkroom Print Model** | Grade 2.25 fiber with authentic D_min = 0.32 base-fog charcoal floor (Q = 1.05) |
| **Datasheet RMS Granularity** | `28` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `32 / 70 lines/mm` |
| **Measured Simulation Z5 Grain** | `17.58 / 255` RMS, `5.47 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `3` · Structure `12` · Glow `6` |
| **RapidRAW Grain Parameters** | Amount `72` · Size `68` · Roughness `84` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[0.964, 0.775, 0.577, 0.489]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 7, wikimedia: 1) |

---

## 2. Historical Context & Emulsion Physics

Ilford Delta 3200 Professional is actually a true ISO ~1000 Core-Shell emulsion engineered explicitly to survive aggressive development to EI 3200-6400 in low-contrast artificial and nocturnal light. Digitizing the Ilford Nov 2018 datasheet exposes its two defining physical signatures: (1) an elevated base-plus-fog density (D_min = 0.32) combined with a remarkably soft straight-line gradient (gamma = 0.57), producing lifted, smoky charcoal shadows and gentle, non-clipping highlights; and (2) huge, unmistakable popcorn silver-halide grain (RMS ~28, 32/70 lpmm resolving power) that turns shadows and midtones into impressionistic atmospheric texture.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Grade 2.25 fiber with authentic D_min = 0.32 base-fog charcoal floor (Q = 1.05)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Ilford Delta 3200 Transfer Curve](../../renders/films/09-ilford-delta-3200/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | ` 11.5` | `+11.5` |
| ` 12.0` | ` 14.5` | ` +2.5` |
| ` 26.0` | ` 20.5` | ` -5.5` |
| ` 46.0` | ` 36.5` | ` -9.5` |
| ` 72.0` | ` 70.0` | ` -2.0` |
| `102.0` | `105.0` | ` +3.0` |
| `134.0` | `147.5` | `+13.5` |
| `166.0` | `182.0` | `+16.0` |
| `194.0` | `209.0` | `+15.0` |
| `214.0` | `224.5` | `+10.5` |
| `236.0` | `237.2` | ` +1.2` |
| `255.0` | `246.5` | ` -8.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Ilford Delta 3200 6-Scene Lighting Contact Sheet](../../renders/films/09-ilford-delta-3200/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `12` (`3`) | `18` (`19`) | `70` (`73`) | `232` (`221`) | `124` (`110`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `14` (`11`) | `29` (`38`) | `63` (`67`) | `167` (`146`) | `70` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `13` (`7`) | `21` (`26`) | `79` (`79`) | `188` (`160`) | `132` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `10` (`0`) | `13` (`3`) | `26` (`33`) | `199` (`174`) | `105` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `11` (`2`) | `18` (`20`) | `72` (`73`) | `247` (`255`) | `131` (`114`) | `0.00%` |
| Subway Platform (ISO 1250) | `11` (`3`) | `16` (`15`) | `27` (`35`) | `226` (`214`) | `40` (`46`) | `0.00%` |
| Night Neon Puddle (ISO 12800) | `9` (`0`) | `11` (`0`) | `13` (`4`) | `242` (`247`) | `8` (`20`) | `0.00%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Ilford Delta 3200 Real 35mm Scans and 100% Native Crops](../../renders/films/09-ilford-delta-3200/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 201112900@N03 | `Flickr public feed (reference only)` | `24` / `39` / `59` / `254` | `88` | [Source](https://www.flickr.com/photos/201112900@N03/55606334314/) |
| 2 | `wikimedia` | Dolly Salazar | `CC BY-SA 4.0` | `21` / `50` / `76` / `198` | `105` | [Source](https://commons.wikimedia.org/wiki/File:Hoover_Dam_tower_(1).jpg) |
| 3 | `flickr` | 203767080@N07 | `Flickr public feed (reference only)` | `34` / `77` / `112` / `192` | `76` | [Source](https://www.flickr.com/photos/203767080@N07/55556776903/) |
| 4 | `flickr` | 8239887@N03 | `Flickr public feed (reference only)` | `30` / `68` / `105` / `241` | `91` | [Source](https://www.flickr.com/photos/mattbell/55548138432/) |
| 5 | `flickr` | 84585925@N00 | `Flickr public feed (reference only)` | `28` / `52` / `69` / `254` | `66` | [Source](https://www.flickr.com/photos/train_spotting/55669773144/) |
| 6 | `flickr` | 50604678@N02 | `Flickr public feed (reference only)` | `7` / `33` / `73` / `201` | `138` | [Source](https://www.flickr.com/photos/miklosrabi/55672558308/) |
| 7 | `flickr` | 201877797@N02 | `Flickr public feed (reference only)` | `5` / `17` / `70` / `233` | `112` | [Source](https://www.flickr.com/photos/201877797@N02/55659763917/) |
| 8 | `flickr` | 150667356@N05 | `Flickr public feed (reference only)` | `3` / `23` / `81` / `248` | `106` | [Source](https://www.flickr.com/photos/150667356@N05/55653115658/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Smoky, lifted charcoal black floor (`y@0 = 11.5`), velvety non-clipping highlights (`0.00%` clip on Studio High-DR), and large, cinematic popcorn grain (Z5 RMS 17.58/255).
- **Best subjects on GR IV Monochrome:** Late-night street scenes, concerts, dimly lit bars/subways, moody high-ISO portraits (pairs beautifully with GR4M ISO 3200-16000 frames).
- **Contrast vs family peers:** Far softer, smokier, and more atmospheric than Tri-X Pushed +2 (EI 1600) — lifted shadows vs Tri-X Push's crushed graphic ink blacks.
