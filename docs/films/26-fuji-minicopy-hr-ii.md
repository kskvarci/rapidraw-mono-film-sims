# 26. Fuji Minicopy HR II (Hard Print)

**Preset file:** [`presets/26-fuji-minicopy-hr-ii.json`](../../presets/26-fuji-minicopy-hr-ii.json)
**RapidRAW Folder:** `B&W — 5. High-Contrast Japanese Hard Print`  |  **Family:** Japanese Street & High-Contrast  |  **Era:** 1970s-2000s (Japanese avant-garde high-contrast document microfilm & Provoke-era hard print)
**Family peers:** [Fuji Neopan 400 (Shinjuku Hard G-4.5)](./24-fuji-neopan-400-shinjuku-hard.md), [Kodak Technical Pan (HC-110 Hard)](./27-kodak-techpan-hc110-hard.md), [Kodak Tri-X 400 Pushed +2 (EI 1600)](./10-kodak-trix-400-pushed-1600.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ultra-fine microfilm sensitometry (Kodak P-255 / Fuji HR II class) + ISO 6846 Grade 4.75 print |
| **Emulsion / Grain Architecture** | Ultra-fine orthopanchromatic document microfilm (near-grainless high acutance) |
| **Reference Chemistry** | Compensating POTA / dilute D-76 -> Oriental New Seagull G-5 / Grade 4.75 Paper |
| **Darkroom Print Model** | Oriental New Seagull G-5 / Grade 4.75 condenser graphic print (Q = 1.07) |
| **Datasheet RMS Granularity** | `5.5` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `100 / 300+ lines/mm (microfilm resolution class)` |
| **Measured Simulation Z5 Grain** | `1.53 / 255` RMS, `3.47 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `12` · Structure `15` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `6` · Size `20` · Roughness `18` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.468, 0.37, 0.359, 0.342]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (wikimedia: 4, flickr: 4) |

---

## 2. Historical Context & Emulsion Physics

Fujifilm Neopan Minicopy HR II — prized by Japanese graphic artists and experimental street photographers alongside Kodak Kodalith and High Contrast Copy — is an ultra-fine-grain document microfilm emulsion (300+ lpmm) with virtually zero visible grain and an extraordinarily steep characteristic curve. Modeled with an aggressive high-acutance graphic cascade (Oriental New Seagull G-5 / Grade 4.75, Callier Q = 1.07, ICC Black-Point Compensation), shadows collapse decisively into sumi-ink black below Zone III (`Z3 ~ 1`) while midtones surge at ~98 sRGB/EV into chalk-bright concrete highlights — yet our strictly unimodal S-curve solver preserves silky continuous gradation across Zone IV-VI without digital posterization.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Oriental New Seagull G-5 / Grade 4.75 condenser graphic print (Q = 1.07)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Fuji Minicopy HR II (Hard Print) Transfer Curve](../../renders/films/26-fuji-minicopy-hr-ii/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  0.0` | ` +0.0` |
| ` 12.0` | `  0.3` | `-11.7` |
| ` 26.0` | `  0.6` | `-25.4` |
| ` 46.0` | `  1.2` | `-44.8` |
| ` 72.0` | `  1.8` | `-70.2` |
| `102.0` | ` 42.2` | `-59.8` |
| `134.0` | `121.9` | `-12.1` |
| `166.0` | `192.1` | `+26.1` |
| `194.0` | `233.2` | `+39.2` |
| `214.0` | `240.6` | `+26.6` |
| `236.0` | `248.5` | `+12.5` |
| `255.0` | `255.0` | ` +0.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Fuji Minicopy HR II (Hard Print) 6-Scene Lighting Contact Sheet](../../renders/films/26-fuji-minicopy-hr-ii/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `0` (`5`) | `1` (`21`) | `2` (`66`) | `245` (`226`) | `116` (`110`) | `0.29%` |
| Harsh Desert Sun (ISO 160) | `0` (`13`) | `1` (`35`) | `1` (`60`) | `160` (`150`) | `22` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `0` (`9`) | `1` (`26`) | `4` (`72`) | `194` (`166`) | `144` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `0` (`1`) | `0` (`5`) | `1` (`30`) | `223` (`182`) | `53` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `0` (`4`) | `1` (`21`) | `2` (`65`) | `254` (`252`) | `130` (`116`) | `4.65%` |
| Subway Platform (ISO 1250) | `0` (`5`) | `0` (`16`) | `1` (`32`) | `244` (`220`) | `1` (`40`) | `0.53%` |
| Night Neon Puddle (ISO 12800) | `0` (`0`) | `0` (`1`) | `0` (`6`) | `254` (`252`) | `1` (`21`) | `1.40%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fuji Minicopy HR II (Hard Print) Real 35mm Scans and 100% Native Crops](../../renders/films/26-fuji-minicopy-hr-ii/03-grain-and-detail-100pct.png)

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

- **Signature look:** Stark ink-on-baryta Japanese graphic print — jet-black shadows (`Z3 ~ 1`), razor-steep ~98/EV midtones, surgical sharpness (`clarity=12, structure=15`), and near-zero grain (`grainAmount=6`, Z5 RMS 1.53/255).
- **Best subjects on GR IV Monochrome:** High-key minimalist geometry, harsh midday shadows, silhouetted street figures, stark signage and architectural abstractions.
- **Contrast vs family peers:** The boldest, steepest contrast stock in the entire 27-film catalog, while remaining nearly grainless — pure graphic monochrome power.
