# 25. Fuji Acros 100 II (Hard Print G-4)

**Preset file:** [`presets/25-fuji-acros-100-hard-print.json`](../../presets/25-fuji-acros-100-hard-print.json)
**RapidRAW Folder:** `B&W — 5. High-Contrast Japanese Hard Print`  |  **Family:** Japanese Street & High-Contrast  |  **Era:** 2000s-present (Fujifilm Super Fine-Sigma tabular emulsion on hard Grade 4.15 paper)
**Family peers:** [Fujifilm Neopan Acros 100 II](./11-fuji-acros-100.md), [Fuji Neopan SS 100 (Seagull G-4)](./23-fuji-neopan-ss-100-seagull.md), [Kodak Technical Pan (HC-110 Hard)](./27-kodak-techpan-hc110-hard.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Fujifilm Neopan 100 Acros II Data Sheet AF3-0225E + ISO 6846 Grade 4.15 print model |
| **Emulsion / Grain Architecture** | Super Fine-Sigma ultra-fine hexagonal tabular grain (datasheet RMS 7) |
| **Reference Chemistry** | Kodak D-76 / Fuji Microfine (20 °C, 7 min) -> Glossy Neutral Fiber Grade 4.15 |
| **Darkroom Print Model** | Glossy neutral-tone fiber Grade 4.15 semi-condenser (Q = 1.04) |
| **Datasheet RMS Granularity** | `7` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `60 / 200 lines/mm (TOC 1.6:1 / 1000:1)` |
| **Measured Simulation Z5 Grain** | `2.50 / 255` RMS, `3.63 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `9` · Structure `13` · Glow `1` |
| **RapidRAW Grain Parameters** | Amount `10` · Size `24` · Roughness `20` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.761, 0.475, 0.464, 0.447]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 7, wikimedia: 1) |

---

## 2. Historical Context & Emulsion Physics

Fujifilm Neopan 100 Acros II's orthopanchromatic Super Fine-Sigma crystals (RMS 7, 200 lpmm) are famed for razor-clean tonality and near-invisible grain. When darkroom printers take an Acros negative onto Grade 4.15 hard glossy silver fiber paper under a semi-condenser enlarger (Callier Q = 1.04), the result marries modern microfilm-adjacent cleanliness with bold graphic contrast: deep shadow blacks (`Z3 ~ 19`), an incisive ~73 sRGB/EV midtone curve, crisp specular sparkle, and whisper-quiet grain (Z5 RMS 2.50/255).

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Glossy neutral-tone fiber Grade 4.15 semi-condenser (Q = 1.04)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Fuji Acros 100 II (Hard Print G-4) Transfer Curve](../../renders/films/25-fuji-acros-100-hard-print/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  0.5` | ` +0.5` |
| ` 12.0` | `  0.9` | `-11.1` |
| ` 26.0` | `  2.1` | `-23.9` |
| ` 46.0` | ` 11.7` | `-34.3` |
| ` 72.0` | ` 40.0` | `-32.0` |
| `102.0` | ` 72.6` | `-29.4` |
| `134.0` | `122.1` | `-11.9` |
| `166.0` | `176.5` | `+10.5` |
| `194.0` | `225.8` | `+31.8` |
| `214.0` | `235.3` | `+21.3` |
| `236.0` | `245.5` | ` +9.5` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Fuji Acros 100 II (Hard Print G-4) 6-Scene Lighting Contact Sheet](../../renders/films/25-fuji-acros-100-hard-print/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `1` (`5`) | `1` (`21`) | `32` (`66`) | `241` (`226`) | `117` (`110`) | `0.18%` |
| Harsh Desert Sun (ISO 160) | `1` (`13`) | `5` (`35`) | `28` (`60`) | `150` (`150`) | `54` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `1` (`9`) | `2` (`26`) | `42` (`72`) | `178` (`166`) | `136` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `0` (`1`) | `1` (`5`) | `3` (`30`) | `212` (`182`) | `78` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `1` (`4`) | `1` (`21`) | `32` (`65`) | `253` (`252`) | `127` (`116`) | `2.83%` |
| Subway Platform (ISO 1250) | `0` (`5`) | `1` (`16`) | `4` (`32`) | `239` (`220`) | `21` (`40`) | `0.46%` |
| Night Neon Puddle (ISO 12800) | `0` (`0`) | `0` (`1`) | `1` (`6`) | `253` (`252`) | `2` (`21`) | `1.10%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fuji Acros 100 II (Hard Print G-4) Real 35mm Scans and 100% Native Crops](../../renders/films/25-fuji-acros-100-hard-print/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 64737335@N00 | `Flickr public feed (reference only)` | `46` / `54` / `79` / `230` | `66` | [Source](https://www.flickr.com/photos/nataliekrovetz/55633055083/) |
| 2 | `wikimedia` | madras91 | `CC BY 2.0` | `19` / `122` / `168` / `240` | `65` | [Source](https://commons.wikimedia.org/wiki/File:Art-lover_(36204633660).jpg) |
| 3 | `flickr` | 205032817@N05 | `Flickr public feed (reference only)` | `8` / `20` / `31` / `254` | `44` | [Source](https://www.flickr.com/photos/205032817@N05/55615875494/) |
| 4 | `flickr` | 203441567@N06 | `Flickr public feed (reference only)` | `44` / `132` / `216` / `247` | `93` | [Source](https://www.flickr.com/photos/203441567@N06/55564719799/) |
| 5 | `flickr` | 126027782@N03 | `Flickr public feed (reference only)` | `19` / `40` / `91` / `245` | `123` | [Source](https://www.flickr.com/photos/126027782@N03/55559098196/) |
| 6 | `flickr` | 193446171@N02 | `Flickr public feed (reference only)` | `26` / `74` / `121` / `242` | `112` | [Source](https://www.flickr.com/photos/193446171@N02/55613038668/) |
| 7 | `flickr` | 63976367@N03 | `Flickr public feed (reference only)` | `19` / `47` / `82` / `255` | `80` | [Source](https://www.flickr.com/photos/63976367@N03/55586882354/) |
| 8 | `flickr` | 67532693@N05 | `Flickr public feed (reference only)` | `43` / `92` / `168` / `245` | `138` | [Source](https://www.flickr.com/photos/alysonbowen/55555806324/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Modern architectural gallery print — razor-clean micro-detail (`clarity=9, structure=13`), deep glossy blacks, punchy ~73/EV midtones, and whisper-fine grain (`grainAmount=10`, Z5 RMS 2.50/255).
- **Best subjects on GR IV Monochrome:** Minimalist street geometry, Brutalist concrete, stark portraits, mist-and-stone landscapes where grain would distract.
- **Contrast vs family peers:** Same ultra-clean Super Fine-Sigma DNA as standard Acros 100 II (`11-fuji-acros-100`), stepped up to Grade 4.15 for immediate graphic punch; cleaner grain than Neopan SS 100 Seagull.
