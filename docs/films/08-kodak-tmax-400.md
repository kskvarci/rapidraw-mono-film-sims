# 08. Kodak T-Max 400

**Preset file:** [`presets/08-kodak-tmax-400.json`](../../presets/08-kodak-tmax-400.json)
**RapidRAW Folder:** `B&W — 2. Modern Clean & Fine Grain`  |  **Family:** 400-Speed Classics  |  **Era:** 1986 / redesigned 2007-present (400TMY-2)
**Family peers:** [Kodak Tri-X 400](./01-kodak-tri-x-400.md), [Ilford HP5 Plus 400](./02-ilford-hp5-plus-400.md), [Kodak T-Max 100](./05-kodak-tmax-100.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication F-4043 (Rev. 2016, pp. 7–8 vector) |
| **Emulsion / Grain Architecture** | Second-generation Kodak T-Grain (tabular crystals) |
| **Reference Chemistry** | Kodak D-76 (stock, 8 min @ 20 C, gamma = 0.71) |
| **Darkroom Print Model** | Kodak Polymax Grade 1.95 diffusion (Q = 1.04) |
| **Datasheet RMS Granularity** | `10` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 200 lines/mm (MTF > 120% at 15 cyc/mm)` |
| **Measured Simulation Z5 Grain** | `7.27 / 255` RMS, `4.25 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `6` · Structure `11` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `29` · Size `36` · Roughness `36` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.557, 1.175, 0.568, 0.553]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Kodak T-Max 400 (400TMY-2, redesigned in 2007) is widely regarded as the highest-performing 400-speed silver emulsion ever manufactured. Kodak Publication F-4043 documents an astonishing RMS granularity of 10 (matching classic 125-speed films like FP4+ and Plus-X!), 200 lpmm high-contrast resolving power, and an MTF curve peaking above 120% at 15 cycles/mm from developer edge-adjacency sharpening. Its vector D-log H curve is remarkably linear from deep shadows to bright highlights, yielding open, unmuddied Zone II-III detail and crisp modern silver tonality.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Grade 1.95 diffusion (Q = 1.04)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Kodak T-Max 400 Transfer Curve](../../renders/films/08-kodak-tmax-400/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.0` | ` +2.0` |
| ` 12.0` | `  7.9` | ` -4.1` |
| ` 26.0` | ` 16.7` | ` -9.3` |
| ` 46.0` | ` 37.1` | ` -8.9` |
| ` 72.0` | ` 63.5` | ` -8.5` |
| `102.0` | ` 94.0` | ` -8.0` |
| `134.0` | `126.6` | ` -7.4` |
| `166.0` | `162.9` | ` -3.1` |
| `194.0` | `206.5` | `+12.5` |
| `214.0` | `230.0` | `+16.0` |
| `236.0` | `242.5` | ` +6.5` |
| `255.0` | `253.0` | ` -2.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Kodak T-Max 400 6-Scene Lighting Contact Sheet](../../renders/films/08-kodak-tmax-400/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `5` (`5`) | `13` (`21`) | `57` (`66`) | `239` (`226`) | `111` (`110`) | `0.01%` |
| Harsh Desert Sun (ISO 160) | `8` (`13`) | `25` (`35`) | `52` (`60`) | `146` (`150`) | `58` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `6` (`9`) | `17` (`26`) | `65` (`72`) | `169` (`166`) | `120` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`1`) | `4` (`5`) | `21` (`30`) | `194` (`182`) | `95` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `4` (`4`) | `13` (`21`) | `56` (`65`) | `252` (`252`) | `118` (`116`) | `0.20%` |
| Subway Platform (ISO 1250) | `4` (`5`) | `10` (`16`) | `23` (`32`) | `235` (`220`) | `38` (`40`) | `0.09%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `3` (`1`) | `5` (`6`) | `251` (`252`) | `11` (`21`) | `0.08%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak T-Max 400 Real 35mm Scans and 100% Native Crops](../../renders/films/08-kodak-tmax-400/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 154377259@N04 | `Flickr public feed (reference only)` | `26` / `70` / `95` / `241` | `61` | [Source](https://www.flickr.com/photos/154377259@N04/55640276606/) |
| 2 | `wikimedia` | Alexandar Vujadinovic | `CC BY-SA 4.0` | `28` / `68` / `177` / `244` | `146` | [Source](https://commons.wikimedia.org/wiki/File:2010_T%C3%A4by_Centrum_north-east_side.jpg) |
| 3 | `flickr` | 200118688@N04 | `Flickr public feed (reference only)` | `5` / `76` / `121` / `255` | `84` | [Source](https://www.flickr.com/photos/200118688@N04/55568250126/) |
| 4 | `wikimedia` | Gil Ortiz Jr. | `CC BY-SA 4.0` | `2` / `61` / `102` / `244` | `84` | [Source](https://commons.wikimedia.org/wiki/File:Bahia_Aguadilla_-_Flickr_-_GOJR..jpg) |
| 5 | `wikimedia` | Meshari Alawfi | `CC BY 4.0` | `16` / `19` / `52` / `247` | `69` | [Source](https://commons.wikimedia.org/wiki/File:KodakTMax400.jpg) |
| 6 | `wikimedia` | Jonhy Blaze from Antarctica | `CC BY 2.0` | `20` / `28` / `63` / `234` | `90` | [Source](https://commons.wikimedia.org/wiki/File:O_n_e_w_a_y_s_t_r_e_e_t_-_Flickr_-_jonhyblaze.jpg) |
| 7 | `flickr` | 200106881@N04 | `Flickr public feed (reference only)` | `0` / `24` / `93` / `203` | `133` | [Source](https://www.flickr.com/photos/200106881@N04/55419625068/) |
| 8 | `flickr` | 47298894@N02 | `Flickr public feed (reference only)` | `0` / `1` / `23` / `255` | `192` | [Source](https://www.flickr.com/photos/lxg_photos/55055466743/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Modern, razor-sharp 400-speed precision — tight fine tabular grain (Z5 RMS 7.27/255, matching 125-speed cubic films), open linear shadows (`p25=13`), and clean high-acutance micro-contrast.
- **Best subjects on GR IV Monochrome:** Contemporary street photography, fast-moving reportage, crisp low-light interiors where you want speed without coarse Tri-X clumping.
- **Contrast vs family peers:** Dramatically finer, tighter grain and straighter shadows than Tri-X 400 and HP5+ 400; crisper silver bite than XP2 Super 400.
