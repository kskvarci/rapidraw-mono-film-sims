# 18. Agfa APX 25

**Preset file:** [`presets/18-agfa-apx-25.json`](../../presets/18-agfa-apx-25.json)
**RapidRAW Folder:** `B&W — 3. Classic Punch & Street`  |  **Family:** German & Specialty Classics  |  **Era:** 1989-2001 (legendary Leverkusen ultra-slow classic)
**Family peers:** [Ilford Pan F Plus 50](./06-ilford-pan-f-plus-50.md), [Agfa APX 100](./19-agfa-apx-100.md), [Kodak Technical Pan 2415](./21-kodak-technical-pan.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Agfa Technical Data Sheet F-PF-E3 (p. 6 vector curve) |
| **Emulsion / Grain Architecture** | Ultra-fine classic Leverkusen cubic silver halide |
| **Reference Chemistry** | Agfa Refinal / Rodinal (6 min @ 20 C, gamma = 0.68) |
| **Darkroom Print Model** | Agfa Multicontrast Classic fiber Grade 2.30 (Q = 1.08) |
| **Datasheet RMS Granularity** | `7` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `65 / 200 lines/mm` |
| **Measured Simulation Z5 Grain** | `3.49 / 255` RMS, `3.75 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `8` · Structure `12` · Glow `1` |
| **RapidRAW Grain Parameters** | Amount `14` · Size `26` · Roughness `30` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.436, 0.535, 0.464, 0.447]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (wikimedia: 5, flickr: 3) |

---

## 2. Historical Context & Emulsion Physics

Before Agfa-Gevaert ceased coating APX 25 in Leverkusen in 2001, Agfapan APX 25 was revered across Europe as the pinnacle of slow-speed classic cubic silver emulsions — the quintessential partner for Agfa Rodinal. Exact PDF vector extraction from Agfa Technical Data Sheet F-PF-E3 (p. 6) reveals a deep, sculptural shadow toe (`y@0=1.0`) paired with extraordinary upper-midtone brilliance (`x=166 -> y=184.4`, `x=194 -> y=224.6`) and razor-sharp micro-acutance (65/200 lpmm, RMS 7.0). Unlike flat modern tabular films, APX 25 produces a glowing, architectural silver sheen with chiseled edge contrast.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Agfa Multicontrast Classic fiber Grade 2.30 (Q = 1.08)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Agfa APX 25 Transfer Curve](../../renders/films/18-agfa-apx-25/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  1.0` | ` +1.0` |
| ` 12.0` | `  3.9` | ` -8.1` |
| ` 26.0` | `  7.4` | `-18.6` |
| ` 46.0` | ` 21.2` | `-24.8` |
| ` 72.0` | ` 49.0` | `-23.0` |
| `102.0` | ` 81.2` | `-20.8` |
| `134.0` | `126.1` | ` -7.9` |
| `166.0` | `184.4` | `+18.4` |
| `194.0` | `224.6` | `+30.6` |
| `214.0` | `235.3` | `+21.3` |
| `236.0` | `245.5` | ` +9.5` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Agfa APX 25 6-Scene Lighting Contact Sheet](../../renders/films/18-agfa-apx-25/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `2` (`5`) | `6` (`21`) | `42` (`66`) | `241` (`226`) | `117` (`110`) | `0.18%` |
| Harsh Desert Sun (ISO 160) | `4` (`13`) | `13` (`35`) | `37` (`60`) | `156` (`150`) | `55` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `3` (`9`) | `7` (`26`) | `51` (`72`) | `187` (`166`) | `136` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `1` (`1`) | `2` (`5`) | `10` (`30`) | `213` (`182`) | `86` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `2` (`4`) | `6` (`21`) | `41` (`65`) | `253` (`252`) | `126` (`116`) | `2.80%` |
| Subway Platform (ISO 1250) | `2` (`5`) | `5` (`16`) | `11` (`32`) | `239` (`220`) | `27` (`40`) | `0.45%` |
| Night Neon Puddle (ISO 12800) | `1` (`0`) | `1` (`1`) | `2` (`6`) | `253` (`252`) | `5` (`21`) | `1.09%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Agfa APX 25 Real 35mm Scans and 100% Native Crops](../../renders/films/18-agfa-apx-25/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `wikimedia` | Ralf Roletschek | `GFDL 1.2` | `22` / `94` / `198` / `247` | `138` | [Source](https://commons.wikimedia.org/wiki/File:16-01-11-Wien-Schwarzwei%C3%9Ffilm-25.jpg) |
| 2 | `flickr` | 87544529@N00 | `Flickr public feed (reference only)` | `49` / `112` / `158` / `245` | `94` | [Source](https://www.flickr.com/photos/pdb206/55392361509/) |
| 3 | `wikimedia` | Banffy | `CC BY-SA 4.0` | `26` / `36` / `40` / `219` | `47` | [Source](https://commons.wikimedia.org/wiki/File:AGFA_APX_25_Kleinbildfilm.jpg) |
| 4 | `wikimedia` | Acabashi | `CC BY-SA 4.0` | `1` / `23` / `108` / `251` | `161` | [Source](https://commons.wikimedia.org/wiki/File:Agfa_APX_25_-_DXO_PhotoLab.jpg) |
| 5 | `wikimedia` | VSchagow | `CC BY-SA 4.0` | `34` / `102` / `148` / `249` | `108` | [Source](https://commons.wikimedia.org/wiki/File:Augustusbruecke_sanierung_agfa-apx-400_2019.jpg) |
| 6 | `flickr` | 65149948@N06 | `Flickr public feed (reference only)` | `1` / `36` / `101` / `216` | `121` | [Source](https://www.flickr.com/photos/sigalrm/55622331437/) |
| 7 | `flickr` | 100109191@N06 | `Flickr public feed (reference only)` | `2` / `24` / `97` / `254` | `164` | [Source](https://www.flickr.com/photos/100109191@N06/55489933992/) |
| 8 | `wikimedia` | Santeri Viinamäki | `CC BY-SA 4.0` | `27` / `136` / `165` / `240` | `61` | [Source](https://commons.wikimedia.org/wiki/File:Ideapark_Sein%C3%A4joki_20220125.jpg) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Chiseled Germanic fine-art brilliance — velvety deep blacks, bold sculptural upper-midtones, crisp Rodinal-style edge acutance (`clarity=8, structure=12`), and ultra-fine RMS 7 grain (Z5 RMS 3.53/255).
- **Best subjects on GR IV Monochrome:** Architecture, fine-art landscapes, studio still life, dramatic bright-daylight geometry.
- **Contrast vs family peers:** Brighter, more chiseled upper-midtones than Fuji Acros 100 II and Kodak T-Max 100; slightly cleaner highlight polish than Ilford Pan F Plus 50; slightly more organic grain than Kodak Technical Pan.
