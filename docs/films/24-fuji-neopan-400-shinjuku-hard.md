# 24. Fuji Neopan 400 (Shinjuku Hard G-4.5)

**Preset file:** [`presets/24-fuji-neopan-400-shinjuku-hard.json`](../../presets/24-fuji-neopan-400-shinjuku-hard.json)
**RapidRAW Folder:** `B&W — 5. High-Contrast Japanese Hard Print`  |  **Family:** Japanese Street & High-Contrast  |  **Era:** 1970s-1990s (Shinjuku nocturnal street & Moriyama-era Grade 4.5 silver-gelatin print)
**Family peers:** [Fujifilm Neopan 400 Presto](./16-fuji-neopan-400.md), [Fuji Neopan SS 100 (Seagull G-4)](./23-fuji-neopan-ss-100-seagull.md), [Fuji Minicopy HR II (Hard Print)](./26-fuji-minicopy-hr-ii.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Fujifilm Data Sheet AF3-016E (Neopan 400 Presto) + Grade 4.5 condenser darkroom model |
| **Emulsion / Grain Architecture** | Fine-to-medium Japanese cubic halide (tight graphic silver, zero mush) |
| **Reference Chemistry** | Fujifilm Microfine / D-76 (20 °C, 8.75 min) -> Oriental Seagull G-4.5 Glossy Fiber |
| **Darkroom Print Model** | Oriental New Seagull G-4.5 glossy fiber (condenser Q = 1.11, -1/3 stop shadow anchor) |
| **Datasheet RMS Granularity** | `11` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 120 lines/mm` |
| **Measured Simulation Z5 Grain** | `5.52 / 255` RMS, `4.19 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `10` · Structure `14` · Glow `4` |
| **RapidRAW Grain Parameters** | Amount `22` · Size `33` · Roughness `48` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.439, 0.4, 0.382, 0.368]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Channeling the stark graphic geometry of Showa-era Shinjuku street photography — Daido Moriyama's *Farewell Photography* and Nobuyoshi Araki's hard-printed Tokyo nights — without drowning the GR IV Monochrome's 25.7 MP sensor in heavy grain. Cascading the official Fujifilm Neopan 400 AF3-029E D-log H curve (condenser Q = 1.11, -1/3 stop shadow anchor) through a steep Oriental New Seagull G-4.5 glossy fiber model drives Zone III shadows into velvety obsidian ink (`Z3 ~ 3`) while snapping midtones at ~88 sRGB/EV. Procedural grain stays deliberately restrained (Z5 RMS 5.52/255) with crisp micro-acutance (`clarity=10, structure=14`) and subtle nocturnal specular halation (`glowAmount=4`).

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Oriental New Seagull G-4.5 glossy fiber (condenser Q = 1.11, -1/3 stop shadow anchor)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Fuji Neopan 400 (Shinjuku Hard G-4.5) Transfer Curve](../../renders/films/24-fuji-neopan-400-shinjuku-hard/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  0.0` | ` +0.0` |
| ` 12.0` | `  0.3` | `-11.7` |
| ` 26.0` | `  0.7` | `-25.3` |
| ` 46.0` | `  1.2` | `-44.8` |
| ` 72.0` | ` 13.9` | `-58.1` |
| `102.0` | ` 63.1` | `-38.9` |
| `134.0` | `122.6` | `-11.4` |
| `166.0` | `190.8` | `+24.8` |
| `194.0` | `231.1` | `+37.1` |
| `214.0` | `239.1` | `+25.1` |
| `236.0` | `247.5` | `+11.5` |
| `255.0` | `254.5` | ` -0.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Fuji Neopan 400 (Shinjuku Hard G-4.5) 6-Scene Lighting Contact Sheet](../../renders/films/24-fuji-neopan-400-shinjuku-hard/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `0` (`5`) | `1` (`21`) | `8` (`66`) | `244` (`226`) | `117` (`110`) | `0.26%` |
| Harsh Desert Sun (ISO 160) | `0` (`13`) | `1` (`35`) | `6` (`60`) | `159` (`150`) | `42` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `0` (`9`) | `1` (`26`) | `16` (`72`) | `194` (`166`) | `142` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `0` (`1`) | `0` (`5`) | `1` (`30`) | `221` (`182`) | `72` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `0` (`4`) | `1` (`21`) | `8` (`65`) | `254` (`252`) | `129` (`116`) | `4.50%` |
| Subway Platform (ISO 1250) | `0` (`5`) | `0` (`16`) | `1` (`32`) | `242` (`220`) | `4` (`40`) | `0.51%` |
| Night Neon Puddle (ISO 12800) | `0` (`0`) | `0` (`1`) | `0` (`6`) | `253` (`252`) | `1` (`21`) | `1.35%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fuji Neopan 400 (Shinjuku Hard G-4.5) Real 35mm Scans and 100% Native Crops](../../renders/films/24-fuji-neopan-400-shinjuku-hard/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 8239887@N03 | `Flickr public feed (reference only)` | `11` / `70` / `147` / `254` | `145` | [Source](https://www.flickr.com/photos/mattbell/55548144062/) |
| 2 | `wikimedia` | Marco Pasqualotto | `CC BY 3.0` | `5` / `57` / `119` / `255` | `105` | [Source](https://commons.wikimedia.org/wiki/File:Banner_(28954481).jpeg) |
| 3 | `wikimedia` | Markus Winkler (markuswinkler.de) | `CC BY 4.0` | `9` / `68` / `206` / `249` | `171` | [Source](https://commons.wikimedia.org/wiki/File:Belsener_Kapelle_auf_Neopan.jpg) |
| 4 | `wikimedia` | Jim Fischer from Portland, Oregon, USA | `CC BY 2.0` | `25` / `57` / `78` / `237` | `68` | [Source](https://commons.wikimedia.org/wiki/File:Empty_Bus_in_LA.jpg) |
| 5 | `wikimedia` | Dolly Salazar | `CC BY-SA 4.0` | `13` / `44` / `131` / `247` | `188` | [Source](https://commons.wikimedia.org/wiki/File:Lime_Kiln_Lighthouse_(2).jpg) |
| 6 | `flickr` | 200787716@N02 | `Flickr public feed (reference only)` | `14` / `31` / `66` / `234` | `121` | [Source](https://www.flickr.com/photos/200787716@N02/55071705871/) |
| 7 | `flickr` | 64073503@N05 | `Flickr public feed (reference only)` | `15` / `39` / `97` / `255` | `134` | [Source](https://www.flickr.com/photos/ne_pas_toucher/51751901608/) |
| 8 | `flickr` | 146574773@N08 | `Flickr public feed (reference only)` | `4` / `11` / `40` / `255` | `193` | [Source](https://www.flickr.com/photos/146574773@N08/31874505944/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Dramatic Shinjuku noir print — obsidian blacks (`Z3 ~ 3`), electric ~88/EV midtone bite, gleaming wet-asphalt highlights, and disciplined fine-medium grain (`grainAmount=22`, Z5 RMS 5.52/255).
- **Best subjects on GR IV Monochrome:** Night neon street scenes, hard noon shadows, stark human silhouettes, rainy Tokyo-style urban frames.
- **Contrast vs family peers:** Substantially steeper and darker than Neopan SS 100 Seagull and Tri-X Pushed 1600, with roughly one-third the grain of Tri-X Pushed; slightly less binary than Minicopy HR II.
