# 07. Kodak Plus-X Pan 125

**Preset file:** [`presets/07-kodak-plus-x-125.json`](../../presets/07-kodak-plus-x-125.json)
**RapidRAW Folder:** `B&W — 1. Wide Latitude & Smooth`  |  **Family:** Fine & Medium-Speed Daylight  |  **Era:** 1938-2011 (125PX classic daylight standard)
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
| **Measured Simulation Z5 Grain** | `7.57 / 255` RMS, `4.58 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `5` · Structure `8` · Glow `4` |
| **RapidRAW Grain Parameters** | Amount `30` · Size `40` · Roughness `54` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.493, 1.37, 0.568, 0.553]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 8) |

---

## 2. Historical Context & Emulsion Physics

Before its discontinuation in 2011, Kodak Plus-X Pan 125 (125PX) was Tri-X's refined daylight sibling — the quintessential American editorial, fashion, and studio portrait stock from the 1960s through the 2000s. Exact PDF vector extraction from Kodak Publication F-4018 reveals a gentler, slightly longer toe than T-Max 100 (protecting Zone II-III shadows smoothly) coupled with a luminous, classic S-curve midtone lift and a creamy condenser highlight glow. Its RMS 10 granularity and 50/125 lpmm resolution sit right beside FP4+, but with Kodak's signature livelier upper-midtone sparkle.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Fine Art Grade 2.25 fiber, semi-condenser (Q = 1.09)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Kodak Plus-X Pan 125 Transfer Curve](../../renders/films/07-kodak-plus-x-125/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.5` | ` +2.5` |
| ` 12.0` | `  6.4` | ` -5.6` |
| ` 26.0` | ` 11.6` | `-14.4` |
| ` 46.0` | ` 28.5` | `-17.5` |
| ` 72.0` | ` 57.2` | `-14.8` |
| `102.0` | ` 90.2` | `-11.8` |
| `134.0` | `125.5` | ` -8.5` |
| `166.0` | `160.8` | ` -5.2` |
| `194.0` | `202.6` | ` +8.6` |
| `214.0` | `230.0` | `+16.0` |
| `236.0` | `242.5` | ` +6.5` |
| `255.0` | `253.0` | ` -2.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Kodak Plus-X Pan 125 6-Scene Lighting Contact Sheet](../../renders/films/07-kodak-plus-x-125/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `4` (`5`) | `9` (`21`) | `50` (`66`) | `239` (`226`) | `114` (`110`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `6` (`13`) | `18` (`35`) | `45` (`60`) | `145` (`150`) | `60` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `5` (`9`) | `12` (`26`) | `59` (`72`) | `167` (`166`) | `123` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `3` (`1`) | `4` (`5`) | `15` (`30`) | `190` (`182`) | `92` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `4` (`4`) | `9` (`21`) | `49` (`65`) | `252` (`252`) | `120` (`116`) | `0.16%` |
| Subway Platform (ISO 1250) | `4` (`5`) | `8` (`16`) | `16` (`32`) | `235` (`220`) | `31` (`40`) | `0.06%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `3` (`1`) | `4` (`6`) | `251` (`252`) | `7` (`21`) | `0.06%` |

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

- **Signature look:** Creamy vintage editorial tonality, open flattering shadows (`p25=9`), sparkling upper-midtone skin luminescence (`p99=239` on portrait, `252` on High-DR), and classic fine cubic silver grain (Z5 RMS 7.57/255).
- **Best subjects on GR IV Monochrome:** Classic daylight portraits, editorial street photography, sunlit architecture, timeless 1960s-90s documentary frames.
- **Contrast vs family peers:** More luminous highlight snap than Ilford FP4+ 125; warmer, softer shadows and richer classic grain than Kodak T-Max 100; much finer and cleaner than Tri-X 400.
