# 07. Kodak Plus-X Pan 125

**Preset file:** [`presets/07-kodak-plus-x-125.json`](../../presets/07-kodak-plus-x-125.json)
**Family:** Fine & Medium-Speed Daylight  |  **Era:** 1938-2011 (125PX classic daylight standard)
**Family peers:** [Ilford FP4 Plus 125](./04-ilford-fp4-plus-125.md), [Kodak T-Max 100](./05-kodak-tmax-100.md), [Kodak Tri-X 400](./01-kodak-tri-x-400.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication F-4018 (2007, p. 7 vector) |
| **Emulsion / Grain Architecture** | Classic medium-speed cubic silver halide |
| **Reference Chemistry** | Kodak D-76 (stock, 5.5 min @ 20 C, gamma = 0.65) |
| **Darkroom Print Model** | Kodak Polymax Fine Art Grade 2.25 fiber, semi-condenser (Q = 1.09) |
| **Datasheet RMS Granularity** | `10` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 125 lines/mm` |
| **Measured Simulation Z5 Grain** | `7.47 / 255` RMS, `4.61 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `5` · Structure `8` · Glow `4` |
| **RapidRAW Grain Parameters** | Amount `30` · Size `40` · Roughness `54` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.171, 0.73, 0.245, 0.226]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 8) |

---

## 2. Historical Context & Emulsion Physics

Before its discontinuation in 2011, Kodak Plus-X Pan 125 (125PX) was Tri-X's refined daylight sibling — the quintessential American editorial, fashion, and studio portrait stock from the 1960s through the 2000s. Exact PDF vector extraction from Kodak Publication F-4018 reveals a gentler, slightly longer toe than T-Max 100 (protecting Zone II-III shadows smoothly) coupled with a luminous, classic S-curve midtone lift and a creamy condenser highlight glow. Its RMS 10 granularity and 50/125 lpmm resolution sit right beside FP4+, but with Kodak's signature livelier upper-midtone sparkle.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Fine Art Grade 2.25 fiber, semi-condenser (Q = 1.09)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Kodak Plus-X Pan 125 Transfer Curve](../../renders/films/07-kodak-plus-x-125/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  3.5` | ` +3.5` |
| ` 12.0` | ` 10.3` | ` -1.7` |
| ` 26.0` | ` 22.2` | ` -3.8` |
| ` 46.0` | ` 42.8` | ` -3.2` |
| ` 72.0` | ` 70.0` | ` -2.0` |
| `102.0` | `104.7` | ` +2.7` |
| `134.0` | `147.4` | `+13.4` |
| `166.0` | `195.4` | `+29.4` |
| `194.0` | `228.2` | `+34.2` |
| `214.0` | `242.8` | `+28.8` |
| `236.0` | `248.2` | `+12.2` |
| `255.0` | `252.5` | ` -2.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Kodak Plus-X Pan 125 6-Scene Lighting Contact Sheet](../../renders/films/07-kodak-plus-x-125/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `5` (`3`) | `16` (`19`) | `71` (`73`) | `246` (`221`) | `126` (`110`) | `0.11%` |
| Harsh Desert Sun (ISO 160) | `9` (`11`) | `34` (`38`) | `65` (`67`) | `166` (`146`) | `63` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `7` (`7`) | `23` (`26`) | `78` (`79`) | `189` (`160`) | `133` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `3` (`0`) | `5` (`3`) | `29` (`33`) | `209` (`174`) | `112` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `5` (`2`) | `17` (`20`) | `72` (`73`) | `253` (`255`) | `132` (`114`) | `2.18%` |
| Subway Platform (ISO 1250) | `5` (`3`) | `12` (`15`) | `31` (`35`) | `243` (`214`) | `46` (`46`) | `0.19%` |
| Night Neon Puddle (ISO 12800) | `3` (`0`) | `4` (`0`) | `5` (`4`) | `251` (`247`) | `13` (`20`) | `0.00%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak Plus-X Pan 125 Real 35mm Scans and 100% Native Crops](../../renders/films/07-kodak-plus-x-125/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 19635908@N00 | `Flickr public feed (reference only)` | `9` / `29` / `54` / `246` | `65` | [Source](https://www.flickr.com/photos/warnerian/55590204597/) |
| 2 | `flickr` | 142428498@N02 | `Flickr public feed (reference only)` | `17` / `34` / `58` / `228` | `70` | [Source](https://www.flickr.com/photos/142428498@N02/55581423250/) |
| 3 | `flickr` | 128940574@N04 | `Flickr public feed (reference only)` | `23` / `34` / `52` / `232` | `50` | [Source](https://www.flickr.com/photos/jgavazza/53738333003/) |
| 4 | `flickr` | 77243361@N07 | `Flickr public feed (reference only)` | `36` / `111` / `184` / `255` | `126` | [Source](https://www.flickr.com/photos/nodding_pig/50707002747/) |
| 5 | `flickr` | 23109393@N08 | `Flickr public feed (reference only)` | `22` / `58` / `113` / `253` | `122` | [Source](https://www.flickr.com/photos/jimhair/55669882914/) |
| 6 | `flickr` | 202941536@N08 | `Flickr public feed (reference only)` | `5` / `10` / `55` / `196` | `90` | [Source](https://www.flickr.com/photos/202941536@N08/55648460640/) |
| 7 | `flickr` | 20172771@N04 | `Flickr public feed (reference only)` | `27` / `80` / `158` / `242` | `107` | [Source](https://www.flickr.com/photos/20172771@N04/55647514964/) |
| 8 | `flickr` | 57042084@N03 | `Flickr public feed (reference only)` | `42` / `63` / `77` / `226` | `60` | [Source](https://www.flickr.com/photos/johanbiilmann/55637019404/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Creamy vintage editorial tonality, open flattering shadows (`p25=16`), sparkling upper-midtone skin luminescence (`p99=246`), and classic fine cubic silver grain.
- **Best subjects on GR IV Monochrome:** Classic daylight portraits, editorial street photography, sunlit architecture, timeless 1960s-90s documentary frames.
- **Contrast vs family peers:** More luminous highlight snap than Ilford FP4+ 125; warmer, softer shadows and richer classic grain than Kodak T-Max 100; much finer and cleaner than Tri-X 400.
