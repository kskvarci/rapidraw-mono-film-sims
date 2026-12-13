# 11. Fujifilm Neopan Acros 100 II

**Preset file:** [`presets/11-fuji-acros-100.json`](../../presets/11-fuji-acros-100.json)
**RapidRAW Folder:** `B&W — 2. Modern Clean & Fine Grain`  |  **Family:** Fine & Medium-Speed Daylight  |  **Era:** 2000 (Acros 100) / 2019-present (Neopan 100 Acros II)
**Family peers:** [Kodak T-Max 100](./05-kodak-tmax-100.md), [Ilford Pan F Plus 50](./06-ilford-pan-f-plus-50.md), [Ilford FP4 Plus 125](./04-ilford-fp4-plus-125.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Fujifilm Neopan 100 Acros II Data Sheet (2020, p. 3) |
| **Emulsion / Grain Architecture** | Fujifilm Super Fine-SIGMA tabular crystals (orthopanchromatic) |
| **Reference Chemistry** | Kodak D-76 (stock, 7 min @ 20 C, gamma = 0.73, ultra-clear base D_min = 0.06) |
| **Darkroom Print Model** | Grade 1.95 diffusion (near-zero Callier scatter, Q = 1.02) |
| **Datasheet RMS Granularity** | `7` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `60 / 200 lines/mm` |
| **Measured Simulation Z5 Grain** | `3.48 / 255` RMS, `3.71 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `7` · Structure `11` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `14` · Size `26` · Roughness `22` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.436, 1.42, 0.541, 0.526]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 7, wikimedia: 1) |

---

## 2. Historical Context & Emulsion Physics

Fujifilm Neopan 100 Acros II holds the crown for the finest grain of any ISO 100 black-and-white film ever commercialized: an official RMS granularity of just 7 and 60/200 lpmm resolving power, built on Fujifilm's Super Fine-SIGMA crystal architecture and an ultra-clear PET base (D_min = 0.06). Digitizing the Fujifilm 2020 datasheet reveals a clean, deeply anchored toe (silky deep blacks without muddiness), brisk modern midtone separation (gamma = 0.73), and crisp yet graceful highlight roll-off. Note: Acros's famous orthopanchromatic spectral dip in deep red cannot be replicated on a monochrome sensor without a physical cyan/green lens filter — our preset accurately captures its tonal curve, ultra-clear black anchor, and silky micro-grain.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Grade 1.95 diffusion (near-zero Callier scatter, Q = 1.02)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Fujifilm Neopan Acros 100 II Transfer Curve](../../renders/films/11-fuji-acros-100/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  1.5` | ` +1.5` |
| ` 12.0` | `  5.4` | ` -6.6` |
| ` 26.0` | ` 13.0` | `-13.0` |
| ` 46.0` | ` 32.8` | `-13.2` |
| ` 72.0` | ` 58.7` | `-13.3` |
| `102.0` | ` 88.5` | `-13.5` |
| `134.0` | `124.8` | ` -9.2` |
| `166.0` | `163.0` | ` -3.0` |
| `194.0` | `203.2` | ` +9.2` |
| `214.0` | `231.6` | `+17.6` |
| `236.0` | `243.5` | ` +7.5` |
| `255.0` | `253.5` | ` -1.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Fujifilm Neopan Acros 100 II 6-Scene Lighting Contact Sheet](../../renders/films/11-fuji-acros-100/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `3` (`5`) | `10` (`21`) | `52` (`66`) | `240` (`226`) | `112` (`110`) | `0.04%` |
| Harsh Desert Sun (ISO 160) | `6` (`13`) | `21` (`35`) | `48` (`60`) | `144` (`150`) | `56` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `4` (`9`) | `13` (`26`) | `60` (`72`) | `165` (`166`) | `123` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`1`) | `3` (`5`) | `17` (`30`) | `189` (`182`) | `91` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `3` (`4`) | `10` (`21`) | `51` (`65`) | `252` (`252`) | `119` (`116`) | `0.50%` |
| Subway Platform (ISO 1250) | `3` (`5`) | `7` (`16`) | `19` (`32`) | `237` (`220`) | `36` (`40`) | `0.21%` |
| Night Neon Puddle (ISO 12800) | `1` (`0`) | `2` (`1`) | `3` (`6`) | `252` (`252`) | `9` (`21`) | `0.32%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fujifilm Neopan Acros 100 II Real 35mm Scans and 100% Native Crops](../../renders/films/11-fuji-acros-100/03-grain-and-detail-100pct.png)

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

- **Signature look:** Ultra-clean, velvety fine-art precision — the finest grain of any ISO 100 stock in the catalog (Z5 RMS 3.49/255), clean deep blacks, silky highlight gradients, and jewel-like detail.
- **Best subjects on GR IV Monochrome:** Night long exposures (Acros's legendary reciprocity hallmark), minimalist architecture, fine-art landscapes, studio portraits. Pair with a physical green/yellow-green filter on the GR IV Monochrome to echo Acros's orthopanchromatic red-channel darkening.
- **Contrast vs family peers:** Finer grain and silkier highlight roll-off than Kodak T-Max 100; cleaner, deeper blacks and dramatically finer texture than Ilford FP4+ 125; smoother and gentler than its Grade 4 sister stock (`25-fuji-acros-100-hard-print`).
