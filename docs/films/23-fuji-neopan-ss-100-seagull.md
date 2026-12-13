# 23. Fuji Neopan SS 100 (Seagull G-4)

**Preset file:** [`presets/23-fuji-neopan-ss-100-seagull.json`](../../presets/23-fuji-neopan-ss-100-seagull.json)
**RapidRAW Folder:** `B&W — 5. High-Contrast Japanese Hard Print`  |  **Family:** Japanese Street & High-Contrast  |  **Era:** 1960s-2000s (classic Tokyo street & Oriental Seagull G-4 silver-gelatin printing)
**Family peers:** [Fujifilm Neopan 400 Presto](./16-fuji-neopan-400.md), [Fuji Neopan 400 (Shinjuku Hard G-4.5)](./24-fuji-neopan-400-shinjuku-hard.md), [Fuji Acros 100 II (Hard Print G-4)](./25-fuji-acros-100-hard-print.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | ISO 100/125 classic cubic sensitometry + ISO 6846 Grade 3.9 Oriental Seagull G-4 model |
| **Emulsion / Grain Architecture** | Fine Japanese cubic silver halide (clean midtone bite, low granularity) |
| **Reference Chemistry** | Fujidol / Kodak D-76 (20 °C, 6.5 min, CI ~0.62) printed on Oriental Seagull G-4 Fiber |
| **Darkroom Print Model** | Oriental New Seagull G-4 glossy fiber (Grade 3.9, semi-condenser Q = 1.09) |
| **Datasheet RMS Granularity** | `10` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `55 / 125 lines/mm (TOC 1.6:1 / 1000:1)` |
| **Measured Simulation Z5 Grain** | `4.50 / 255` RMS, `4.00 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `8` · Structure `11` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `18` · Size `30` · Roughness `42` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.786, 0.45, 0.436, 0.421]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Before the Provoke movement pushed 400-speed emulsions to brutal grain, Tokyo street masters like Shomei Tomatsu, Ikko Narahara, and classic Showa-era reportage photographers frequently paired medium-speed Fuji Neopan emulsions with Oriental New Seagull glossy fiber paper and semi-condenser enlargers (Callier Q = 1.09). Cascading the digitized Fujifilm Neopan D-log H curve through an Oriental Seagull G-4 (Grade 3.9) paper model with ICC Black-Point Compensation produces bold, obsidian-leaning Zone II-III blacks (`Z3 ~ 18`), an assertive ~70 sRGB/EV midtone slope, and luminous pearl highlights — all while keeping grain tight and refined (Z5 RMS 4.50/255) so the Ricoh GR IV Monochrome lens's micro-acutance shines unhindered.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Oriental New Seagull G-4 glossy fiber (Grade 3.9, semi-condenser Q = 1.09)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Fuji Neopan SS 100 (Seagull G-4) Transfer Curve](../../renders/films/23-fuji-neopan-ss-100-seagull/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  0.5` | ` +0.5` |
| ` 12.0` | `  1.4` | `-10.6` |
| ` 26.0` | `  3.1` | `-22.9` |
| ` 46.0` | ` 11.4` | `-34.6` |
| ` 72.0` | ` 41.3` | `-30.7` |
| `102.0` | ` 82.6` | `-19.4` |
| `134.0` | `126.6` | ` -7.4` |
| `166.0` | `177.4` | `+11.4` |
| `194.0` | `227.4` | `+33.4` |
| `214.0` | `236.4` | `+22.4` |
| `236.0` | `246.0` | `+10.0` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Fuji Neopan SS 100 (Seagull G-4) 6-Scene Lighting Contact Sheet](../../renders/films/23-fuji-neopan-ss-100-seagull/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `1` (`5`) | `2` (`21`) | `33` (`66`) | `242` (`226`) | `121` (`110`) | `0.19%` |
| Harsh Desert Sun (ISO 160) | `1` (`13`) | `6` (`35`) | `27` (`60`) | `152` (`150`) | `61` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `1` (`9`) | `3` (`26`) | `44` (`72`) | `180` (`166`) | `138` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `0` (`1`) | `1` (`5`) | `4` (`30`) | `213` (`182`) | `88` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `1` (`4`) | `2` (`21`) | `32` (`65`) | `253` (`252`) | `130` (`116`) | `3.26%` |
| Subway Platform (ISO 1250) | `1` (`5`) | `2` (`16`) | `5` (`32`) | `240` (`220`) | `20` (`40`) | `0.46%` |
| Night Neon Puddle (ISO 12800) | `0` (`0`) | `1` (`1`) | `1` (`6`) | `253` (`252`) | `1` (`21`) | `1.16%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fuji Neopan SS 100 (Seagull G-4) Real 35mm Scans and 100% Native Crops](../../renders/films/23-fuji-neopan-ss-100-seagull/03-grain-and-detail-100pct.png)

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

- **Signature look:** Clean, authoritative Tokyo street print — deep ink-black shadows, energetic ~70/EV midtone snap, clean luminous highlights, and fine controlled silver texture (`grainAmount=18`, Z5 RMS 4.50/255).
- **Best subjects on GR IV Monochrome:** Everyday high-contrast street photography, sunlit alleyways, crisp architectural geometry, candid urban portraits.
- **Contrast vs family peers:** Noticeably punchier and darker in the shadows than standard Fuji Neopan 400 Presto, yet far cleaner and smoother than Tri-X Pushed 1600; the most versatile daily driver among the 5 Japanese hard-print stocks.
