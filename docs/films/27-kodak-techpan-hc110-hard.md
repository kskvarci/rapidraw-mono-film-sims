# 27. Kodak Technical Pan (HC-110 Hard)

**Preset file:** [`presets/27-kodak-techpan-hc110-hard.json`](../../presets/27-kodak-techpan-hc110-hard.json)
**RapidRAW Folder:** `B&W — 5. High-Contrast Japanese Hard Print`  |  **Family:** Japanese Street & High-Contrast  |  **Era:** 1980-2004 (Kodak Technical Pan 2415 pictorial HC-110 high-contrast development)
**Family peers:** [Kodak Technical Pan 2415](./21-kodak-technical-pan.md), [Fuji Acros 100 II (Hard Print G-4)](./25-fuji-acros-100-hard-print.md), [Fuji Minicopy HR II (Hard Print)](./26-fuji-minicopy-hr-ii.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication P-255 (Technical Pan 2415, HC-110 high-contrast development) |
| **Emulsion / Grain Architecture** | Ultra-fine extended-red micro-emulsion (datasheet RMS ~4.5, 320 lpmm) |
| **Reference Chemistry** | Kodak HC-110 Dilution F (CI ~1.15) -> Grade 4.15 Glossy Neutral Fiber Paper |
| **Darkroom Print Model** | Glossy neutral-tone fiber Grade 4.15 semi-condenser (Q = 1.04) |
| **Datasheet RMS Granularity** | `4.5` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `125 / 320 lines/mm (TOC 1.6:1 / 1000:1)` |
| **Measured Simulation Z5 Grain** | `1.29 / 255` RMS, `3.41 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `11` · Structure `15` · Glow `0` |
| **RapidRAW Grain Parameters** | Amount `5` · Size `18` · Roughness `15` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.675, 0.425, 0.409, 0.395]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (wikimedia: 4, flickr: 4) |

---

## 2. Historical Context & Emulsion Physics

Whereas standard Kodak Technical Pan in Technidol LC tames the emulsion down to a gentle pictorial gamma (CI = 0.65), developing Technical Pan 2415 in Kodak HC-110 Dilution F (Kodak P-255, CI ~1.15) unleashes its legendary high-contrast pictorial personality: razor-sharp 320 lpmm resolving power, virtually nonexistent grain (Z5 RMS 1.29/255), obsidian blacks (`Z3 ~ 5`), and a commanding ~80 sRGB/EV midtone sweep printed on Grade 4.15 glossy fiber paper — delivering an unmistakable liquid-mercury gallery print aesthetic with zero halation (`glowAmount=0`).

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Glossy neutral-tone fiber Grade 4.15 semi-condenser (Q = 1.04)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Kodak Technical Pan (HC-110 Hard) Transfer Curve](../../renders/films/27-kodak-techpan-hc110-hard/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  0.5` | ` +0.5` |
| ` 12.0` | `  0.8` | `-11.2` |
| ` 26.0` | `  1.1` | `-24.9` |
| ` 46.0` | `  1.7` | `-44.3` |
| ` 72.0` | ` 19.6` | `-52.4` |
| `102.0` | ` 74.9` | `-27.1` |
| `134.0` | `128.5` | ` -5.5` |
| `166.0` | `182.1` | `+16.1` |
| `194.0` | `229.0` | `+35.0` |
| `214.0` | `237.5` | `+23.5` |
| `236.0` | `246.5` | `+10.5` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Kodak Technical Pan (HC-110 Hard) 6-Scene Lighting Contact Sheet](../../renders/films/27-kodak-techpan-hc110-hard/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `0` (`5`) | `1` (`21`) | `12` (`66`) | `243` (`226`) | `124` (`110`) | `0.22%` |
| Harsh Desert Sun (ISO 160) | `1` (`13`) | `1` (`35`) | `9` (`60`) | `156` (`150`) | `52` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `1` (`9`) | `1` (`26`) | `23` (`72`) | `184` (`166`) | `144` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `0` (`1`) | `1` (`5`) | `1` (`30`) | `216` (`182`) | `82` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `0` (`4`) | `1` (`21`) | `12` (`65`) | `253` (`252`) | `134` (`116`) | `3.40%` |
| Subway Platform (ISO 1250) | `0` (`5`) | `1` (`16`) | `1` (`32`) | `241` (`220`) | `5` (`40`) | `0.49%` |
| Night Neon Puddle (ISO 12800) | `0` (`0`) | `0` (`1`) | `1` (`6`) | `253` (`252`) | `1` (`21`) | `1.22%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak Technical Pan (HC-110 Hard) Real 35mm Scans and 100% Native Crops](../../renders/films/27-kodak-techpan-hc110-hard/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `wikimedia` | Alexandar Vujadinovic | `CC BY-SA 4.0` | `62` / `114` / `182` / `252` | `107` | [Source](https://commons.wikimedia.org/wiki/File:2012_Stockholm_Citybanan_construction_at_Riddarfj%C3%A4rden.jpg) |
| 2 | `flickr` | 143732196@N02 | `Flickr public feed (reference only)` | `30` / `48` / `80` / `226` | `92` | [Source](https://www.flickr.com/photos/jaime_lebre/54960311087/) |
| 3 | `wikimedia` | Alberto Korda | `Public domain` | `22` / `41` / `113` / `243` | `190` | [Source](https://commons.wikimedia.org/wiki/File:Che_Guevara_-_Guerrillero_Heroico_by_Alberto_Korda_-_Original.jpg) |
| 4 | `flickr` | 33182025@N00 | `Flickr public feed (reference only)` | `20` / `51` / `97` / `239` | `125` | [Source](https://www.flickr.com/photos/axle81401/54888063330/) |
| 5 | `wikimedia` | E. Kolmhofer, H. Raab; Johannes-Kepler-Observatory, Linz, Au | `CC BY-SA 3.0` | `5` / `14` / `26` / `247` | `61` | [Source](https://commons.wikimedia.org/wiki/File:Hyakutake.jpg) |
| 6 | `wikimedia` | gianni from Asti, Italy | `CC BY-SA 2.0` | `0` / `0` / `13` / `214` | `120` | [Source](https://commons.wikimedia.org/wiki/File:La_luna_-_Flickr_-_xamad.jpg) |
| 7 | `flickr` | 18387848@N00 | `Flickr public feed (reference only)` | `53` / `108` / `133` / `254` | `60` | [Source](https://www.flickr.com/photos/thereisnocat/54837455447/) |
| 8 | `flickr` | 196874367@N02 | `Flickr public feed (reference only)` | `26` / `112` / `197` / `255` | `112` | [Source](https://www.flickr.com/photos/196874367@N02/53256654769/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Porcelain-clean high-contrast gallery print — virtually grainless (`grainAmount=5`, Z5 RMS 1.29/255), deep obsidian blacks (`Z3 ~ 5`), crisp ~80/EV midtone separation, and exquisite lens micro-acutance (`clarity=11, structure=15`).
- **Best subjects on GR IV Monochrome:** Fine-art architecture, dramatic chiaroscuro street photography, sharp studio/window portraits, graphic urban minimalism.
- **Contrast vs family peers:** Dramatically punchier than standard Technidol Tech Pan (`21-kodak-technical-pan`); smoother and more graduated than Fuji Minicopy HR II (`26-fuji-minicopy-hr-ii`) with even finer grain than Acros Hard Print.
