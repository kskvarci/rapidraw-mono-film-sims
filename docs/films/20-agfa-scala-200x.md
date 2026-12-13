# 20. Agfa Scala 200x

**Preset file:** [`presets/20-agfa-scala-200x.json`](../../presets/20-agfa-scala-200x.json)
**RapidRAW Folder:** `B&W — 4. High-Speed, Pushed & Gritty`  |  **Family:** German & Specialty Classics  |  **Era:** 1995-2005 (only commercial B&W reversal slide transparency)
**Family peers:** [Agfa APX 25](./18-agfa-apx-25.md), [Kodak Eastman Double-X 5222](./12-kodak-double-x-5222.md), [Agfa APX 100](./19-agfa-apx-100.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Agfa Technical Data Sheet F-PF-E14 (p. 6 direct-positive reversal vector) |
| **Emulsion / Grain Architecture** | Direct-positive B&W silver-halide reversal transparency (clear PET base) |
| **Reference Chemistry** | Dedicated Agfa Scala 200x Reversal Process (D_max = 3.01, D_min = 0.067, gamma = -2.30) |
| **Darkroom Print Model** | Direct-positive slide transmittance (no negative-paper cascade; D_max 3.01) |
| **Datasheet RMS Granularity** | `11` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 120 lines/mm` |
| **Measured Simulation Z5 Grain** | `7.29 / 255` RMS, `4.39 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `8` · Structure `10` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `29` · Size `38` · Roughness `42` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.354, 0.975, 0.677, 0.663]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 4, wikimedia: 4) |

---

## 2. Historical Context & Emulsion Physics

Agfa Scala 200x occupies a category entirely of its own in photographic history: it was the only commercially processed black-and-white **reversal slide film**. Rather than cascading a negative onto reflective paper (`D_max ~ 2.1`), Scala creates a direct positive transparency on crystal-clear PET film with an astonishing transmissive density range from `D_min = 0.067` (pure clear highlights) down to **`D_max = 3.01`** (bottomless projector blacks — nearly 10× deeper optical density than fiber paper!). Exact PDF vector extraction of the descending reversal curve from Agfa Technical Data Sheet F-PF-E14 (p. 6, `gamma = -2.30`), mapped directly through slide transmittance `T = 10^-D`, reproduces Scala's unmistakable three-dimensional transparency pop: jet-black shadows (`y@0=0.0`, `p25=1`), dramatic sculpted midtones, razor-clean specular whites (`255.0`), and tight RMS 11 slide grain.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Direct-positive slide transmittance (no negative-paper cascade; D_max 3.01)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Agfa Scala 200x Transfer Curve](../../renders/films/20-agfa-scala-200x/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  0.0` | ` +0.0` |
| ` 12.0` | `  0.8` | `-11.2` |
| ` 26.0` | `  1.7` | `-24.3` |
| ` 46.0` | ` 15.4` | `-30.6` |
| ` 72.0` | ` 41.4` | `-30.6` |
| `102.0` | ` 80.2` | `-21.8` |
| `134.0` | `125.0` | ` -9.0` |
| `166.0` | `169.6` | ` +3.6` |
| `194.0` | `207.5` | `+13.5` |
| `214.0` | `227.0` | `+13.0` |
| `236.0` | `241.9` | ` +5.9` |
| `255.0` | `254.5` | ` -0.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Agfa Scala 200x 6-Scene Lighting Contact Sheet](../../renders/films/20-agfa-scala-200x/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `0` (`5`) | `1` (`21`) | `34` (`66`) | `237` (`226`) | `121` (`110`) | `0.14%` |
| Harsh Desert Sun (ISO 160) | `1` (`13`) | `7` (`35`) | `29` (`60`) | `150` (`150`) | `58` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `0` (`9`) | `2` (`26`) | `43` (`72`) | `175` (`166`) | `136` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `0` (`1`) | `0` (`5`) | `4` (`30`) | `197` (`182`) | `87` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `0` (`4`) | `1` (`21`) | `33` (`65`) | `253` (`252`) | `129` (`116`) | `2.27%` |
| Subway Platform (ISO 1250) | `0` (`5`) | `1` (`16`) | `5` (`32`) | `233` (`220`) | `24` (`40`) | `0.39%` |
| Night Neon Puddle (ISO 12800) | `0` (`0`) | `0` (`1`) | `0` (`6`) | `252` (`252`) | `1` (`21`) | `0.96%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Agfa Scala 200x Real 35mm Scans and 100% Native Crops](../../renders/films/20-agfa-scala-200x/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 84693156@N03 | `Flickr public feed (reference only)` | `22` / `62` / `109` / `196` | `88` | [Source](https://www.flickr.com/photos/pointfivepastlightspeed/55504693291/) |
| 2 | `flickr` | 41364129@N04 | `Flickr public feed (reference only)` | `25` / `75` / `143` / `254` | `104` | [Source](https://www.flickr.com/photos/41364129@N04/55457837153/) |
| 3 | `wikimedia` | Acabashi | `CC BY-SA 4.0` | `0` / `22` / `88` / `239` | `131` | [Source](https://commons.wikimedia.org/wiki/File:Agfa_Scala_200x_-_DXO_PhotoLab.jpg) |
| 4 | `flickr` | 73141084@N08 | `Flickr public feed (reference only)` | `11` / `41` / `84` / `180` | `88` | [Source](https://www.flickr.com/photos/tphazard/55259286910/) |
| 5 | `wikimedia` | brando from TX | `CC BY 2.0` | `1` / `57` / `185` / `255` | `182` | [Source](https://commons.wikimedia.org/wiki/File:Chair_-_Flickr_-_BPPrice.jpg) |
| 6 | `wikimedia` | Godot13 | `CC BY-SA 4.0` | `12` / `58` / `136` / `248` | `120` | [Source](https://commons.wikimedia.org/wiki/File:Mountain_Peak,_Alaska_(1999).jpg) |
| 7 | `flickr` | 8360124@N06 | `Flickr public feed (reference only)` | `14` / `109` / `183` / `236` | `102` | [Source](https://www.flickr.com/photos/gwpics/55066885086/) |
| 8 | `wikimedia` | Northernviber | `CC BY-SA 4.0` | `27` / `34` / `54` / `254` | `123` | [Source](https://commons.wikimedia.org/wiki/File:Northern_Viber.jpg) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Unmistakable B&W slide transparency depth — bottomless `D_max 3.01` projector blacks (`p25=1`), vivid direct-positive midtone presence (`IQR=121–129`), sparkling clear-base whites, and crisp RMS 11 grain (Z5 RMS 7.30/255).
- **Best subjects on GR IV Monochrome:** High-impact street photography, sunlit architecture, dramatic portraiture, overcast scenes that come alive with slide-film punch. Meter carefully for highlights, just as with real slide film.
- **Contrast vs family peers:** Deepest optical blacks among the 22 classic stocks — cleaner and sharper than Tri-X Pushed +2, with a unique direct-positive transparency presence distinct from negative-paper cascades.
