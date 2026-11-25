# 10. Kodak Tri-X 400 Pushed +2 (EI 1600)

**Preset file:** [`presets/10-kodak-trix-400-pushed-1600.json`](../../presets/10-kodak-trix-400-pushed-1600.json)
**Family:** High-Speed & Character  |  **Era:** 1960s-present (classic +2 stop press/street push)
**Family peers:** [Kodak Tri-X 400](./01-kodak-tri-x-400.md), [Ilford Delta 3200](./09-ilford-delta-3200.md), [Kodak Eastman Double-X 5222](./12-kodak-double-x-5222.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication F-4017 (p. 8 vector #20, 12-min push) |
| **Emulsion / Grain Architecture** | Classic cubic silver halide (extended development clumping) |
| **Reference Chemistry** | Kodak D-76 (stock, 12 min @ 20 C, gamma = 0.82, -1.4 EV underexposure) |
| **Darkroom Print Model** | Kodak Polymax Grade 2.25 condenser, -1.4 EV shadow toe shift (Q = 1.14) |
| **Datasheet RMS Granularity** | `24` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `40 / 80 lines/mm (push-degraded)` |
| **Measured Simulation Z5 Grain** | `15.72 / 255` RMS, `5.46 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `10` · Structure `16` · Glow `7` |
| **RapidRAW Grain Parameters** | Amount `66` · Size `58` · Roughness `86` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[0.9, 0.19, 0.059, 0.047]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 3, wikimedia: 5) |

---

## 2. Historical Context & Emulsion Physics

Rating Tri-X 400 at EI 1600 and pushing development two stops (modeled directly from Kodak F-4017 p. 8 vector curve #20: D-76 12 min, straight-line gamma = 0.82 with a -1.4 EV toe shift) is the defining visual language of Daido Moriyama, Garry Winogrand's night frames, and 1970s wire-service photojournalism. Because push processing cannot recover shadow photons below the film's threshold speed, Zone II-III shadows drop sharply into deep graphic black while extended development drives Zone VI-VIII highlights steeply upward and swells metallic silver clumps to ~24 RMS.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Grade 2.25 condenser, -1.4 EV shadow toe shift (Q = 1.14)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Kodak Tri-X 400 Pushed +2 (EI 1600) Transfer Curve](../../renders/films/10-kodak-trix-400-pushed-1600/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  1.5` | ` +1.5` |
| ` 12.0` | `  1.8` | `-10.2` |
| ` 26.0` | `  5.1` | `-20.9` |
| ` 46.0` | ` 14.6` | `-31.4` |
| ` 72.0` | ` 45.5` | `-26.5` |
| `102.0` | ` 94.7` | ` -7.3` |
| `134.0` | `162.1` | `+28.1` |
| `166.0` | `223.8` | `+57.8` |
| `194.0` | `249.0` | `+55.0` |
| `214.0` | `252.8` | `+38.8` |
| `236.0` | `254.1` | `+18.1` |
| `255.0` | `255.0` | ` +0.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Kodak Tri-X 400 Pushed +2 (EI 1600) 6-Scene Lighting Contact Sheet](../../renders/films/10-kodak-trix-400-pushed-1600/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `1` (`3`) | `3` (`19`) | `46` (`73`) | `254` (`221`) | `151` (`110`) | `3.56%` |
| Harsh Desert Sun (ISO 160) | `2` (`11`) | `10` (`38`) | `39` (`67`) | `191` (`146`) | `74` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `2` (`7`) | `5` (`26`) | `57` (`79`) | `219` (`160`) | `170` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `1` (`0`) | `2` (`3`) | `8` (`33`) | `238` (`174`) | `113` (`108`) | `0.19%` |
| Studio High-DR (ISO 500) | `1` (`2`) | `3` (`20`) | `49` (`73`) | `255` (`255`) | `162` (`114`) | `6.82%` |
| Subway Platform (ISO 1250) | `1` (`3`) | `2` (`15`) | `8` (`35`) | `253` (`214`) | `29` (`46`) | `1.12%` |
| Night Neon Puddle (ISO 12800) | `1` (`0`) | `1` (`0`) | `2` (`4`) | `255` (`247`) | `2` (`20`) | `1.86%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak Tri-X 400 Pushed +2 (EI 1600) Real 35mm Scans and 100% Native Crops](../../renders/films/10-kodak-trix-400-pushed-1600/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 49365428@N07 | `Flickr public feed (reference only)` | `0` / `12` / `35` / `229` | `82` | [Source](https://www.flickr.com/photos/l-oeil-du-chat/52925895573/) |
| 2 | `wikimedia` | rpavich from Bridgeport, United States | `CC BY 2.0` | `37` / `132` / `170` / `255` | `59` | [Source](https://commons.wikimedia.org/wiki/File:10-21-16-FM2-Tri-x-1600-XTOL1-1-Ark_Encounter-06_(30338267680).jpg) |
| 3 | `wikimedia` | madras91 | `CC BY 2.0` | `0` / `1` / `6` / `251` | `37` | [Source](https://commons.wikimedia.org/wiki/File:By_night_(46119495492).jpg) |
| 4 | `wikimedia` | Ant Jackson from Leeds, England | `CC BY 2.0` | `2` / `5` / `26` / `255` | `135` | [Source](https://commons.wikimedia.org/wiki/File:Rat_race_-_Flickr_-_Ant_Jackson.jpg) |
| 5 | `flickr` | 149829109@N03 | `Flickr public feed (reference only)` | `9` / `51` / `164` / `247` | `156` | [Source](https://www.flickr.com/photos/149829109@N03/46661153824/) |
| 6 | `wikimedia` | Anthony DeLorenzo from Whitehorse, Yukon, Canada | `CC BY 2.0` | `22` / `69` / `226` / `254` | `173` | [Source](https://commons.wikimedia.org/wiki/File:River_Runner_(8509400690).jpg) |
| 7 | `flickr` | 138051153@N03 | `Flickr public feed (reference only)` | `71` / `118` / `180` / `253` | `114` | [Source](https://www.flickr.com/photos/jimmylloyd/46439630545/) |
| 8 | `wikimedia` | Robert Couse-Baker from Sacramento, California | `CC BY 2.0` | `18` / `196` / `225` / `250` | `41` | [Source](https://commons.wikimedia.org/wiki/File:Sheriff%27s_lockup_in_Eureka,_California,_about_1985.jpg) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** High-drama, graphic 'are-bure-boke' street contrast — crushed inky shadows (`p25=3`), searing luminous highlights (`IQR=151`), pronounced silver clumping (Z5 RMS 15.72/255), and gritty edge bite.
- **Best subjects on GR IV Monochrome:** High-energy street photography, nocturnal neon/headlights, rainy reflections, stark graphic silhouettes.
- **Contrast vs family peers:** Dramatic opposite of Ilford Delta 3200 — instead of smoky lifted shadows, Tri-X +2 delivers ruthless graphic black-and-white punch.
