# 06. Ilford Pan F Plus 50

**Preset file:** [`presets/06-ilford-pan-f-plus-50.json`](../../presets/06-ilford-pan-f-plus-50.json)
**Family:** Fine & Medium-Speed Daylight  |  **Era:** 1968 (Pan F) / 1992-present (Pan F Plus)
**Family peers:** [Ilford FP4 Plus 125](./04-ilford-fp4-plus-125.md), [Kodak T-Max 100](./05-kodak-tmax-100.md), [Fujifilm Neopan Acros 100 II](./11-fuji-acros-100.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ilford Pan F Plus Technical Information (Dec 2018, p. 4) |
| **Emulsion / Grain Architecture** | Ultra-fine slow-speed cubic silver halide |
| **Reference Chemistry** | Ilford ID-11 / Ilfotec HC (G-bar = 0.71, straight-line gamma = 0.83) |
| **Darkroom Print Model** | Ilford Multigrade fiber Grade 1.85–2.0 (Q = 1.05) |
| **Datasheet RMS Granularity** | `7.5` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `65 / 160 lines/mm` |
| **Measured Simulation Z5 Grain** | `3.89 / 255` RMS, `3.88 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `8` · Structure `12` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `16` · Size `28` · Roughness `34` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.089, 0.415, 0.145, 0.105]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 7, wikimedia: 1) |

---

## 2. Historical Context & Emulsion Physics

Ilford Pan F Plus 50 is the iconic slow-speed fine-art silver emulsion. Its tiny, uniform cubic crystals deliver extraordinary acutance (65/160 lpmm) and RMS ~7.5 grain, but its defining visual trait is its high inherent contrast (G-bar = 0.71, straight-line gamma = 0.83 on the Ilford Dec 2018 datasheet) paired with a short, crisp toe and luminous high-contrast highlight shoulder. Pan F+ produces rich, graphic, exhibition-print tonality with dense blacks and sculpted micro-contrast — demanding careful exposure in harsh light just like the real ISO 50 film.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Ilford Multigrade fiber Grade 1.85–2.0 (Q = 1.05)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Ilford Pan F Plus 50 Transfer Curve](../../renders/films/06-ilford-pan-f-plus-50/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  1.5` | ` +1.5` |
| ` 12.0` | `  4.1` | ` -7.9` |
| ` 26.0` | ` 13.7` | `-12.3` |
| ` 46.0` | ` 34.5` | `-11.5` |
| ` 72.0` | ` 63.0` | ` -9.0` |
| `102.0` | `102.5` | ` +0.5` |
| `134.0` | `154.5` | `+20.5` |
| `166.0` | `211.0` | `+45.0` |
| `194.0` | `241.5` | `+47.5` |
| `214.0` | `249.8` | `+35.8` |
| `236.0` | `253.0` | `+17.0` |
| `255.0` | `255.0` | ` +0.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Ilford Pan F Plus 50 6-Scene Lighting Contact Sheet](../../renders/films/06-ilford-pan-f-plus-50/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `2` (`3`) | `8` (`19`) | `64` (`73`) | `251` (`221`) | `139` (`110`) | `0.47%` |
| Harsh Desert Sun (ISO 160) | `4` (`11`) | `26` (`38`) | `57` (`67`) | `177` (`146`) | `68` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `3` (`7`) | `14` (`26`) | `73` (`79`) | `203` (`160`) | `151` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`0`) | `2` (`3`) | `20` (`33`) | `224` (`174`) | `115` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `2` (`2`) | `9` (`20`) | `65` (`73`) | `255` (`255`) | `147` (`114`) | `5.74%` |
| Subway Platform (ISO 1250) | `2` (`3`) | `6` (`15`) | `22` (`35`) | `250` (`214`) | `44` (`46`) | `0.72%` |
| Night Neon Puddle (ISO 12800) | `1` (`0`) | `2` (`0`) | `2` (`4`) | `254` (`247`) | `7` (`20`) | `1.55%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Ilford Pan F Plus 50 Real 35mm Scans and 100% Native Crops](../../renders/films/06-ilford-pan-f-plus-50/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 140283531@N02 | `Flickr public feed (reference only)` | `48` / `94` / `178` / `229` | `111` | [Source](https://www.flickr.com/photos/piotrjeczen/55482567954/) |
| 2 | `wikimedia` | Jay DeFehr | `CC BY-SA 4.0` | `18` / `26` / `37` / `217` | `26` | [Source](https://commons.wikimedia.org/wiki/File:54849692437_-_Flickr_-_Jay_DeFehr.jpg) |
| 3 | `flickr` | 199836353@N02 | `Flickr public feed (reference only)` | `13` / `59` / `123` / `230` | `129` | [Source](https://www.flickr.com/photos/199836353@N02/55464505927/) |
| 4 | `flickr` | 35143787@N04 | `Flickr public feed (reference only)` | `13` / `32` / `55` / `228` | `122` | [Source](https://www.flickr.com/photos/lakatua/55280789848/) |
| 5 | `flickr` | 204424269@N06 | `Flickr public feed (reference only)` | `30` / `61` / `97` / `178` | `69` | [Source](https://www.flickr.com/photos/telperion__glow/55274922819/) |
| 6 | `flickr` | 7726011@N07 | `Flickr public feed (reference only)` | `52` / `95` / `132` / `255` | `110` | [Source](https://www.flickr.com/photos/7726011@N07/55602214241/) |
| 7 | `flickr` | 145766955@N03 | `Flickr public feed (reference only)` | `12` / `60` / `99` / `229` | `90` | [Source](https://www.flickr.com/photos/camshaw/55551635131/) |
| 8 | `flickr` | 198785833@N03 | `Flickr public feed (reference only)` | `14` / `68` / `127` / `230` | `92` | [Source](https://www.flickr.com/photos/t_mcfarlane/55658860636/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Rich, authoritative slow-speed contrast, deep ink blacks, gleaming highlight peaks, crisp micro-acutance, and ultra-fine grain (Z5 RMS 3.89/255).
- **Best subjects on GR IV Monochrome:** Sculptural still life, overcast landscapes needing bite, architectural geometry, bright daylight portraiture.
- **Contrast vs family peers:** Punchiest, most graphic slow-speed stock in the collection — noticeably higher contrast than FP4+ 125, T-Max 100, and Acros 100 II.
