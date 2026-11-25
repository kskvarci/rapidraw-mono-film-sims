# 03. Ilford XP2 Super 400

**Preset file:** [`presets/03-ilford-xp2-super-400.json`](../../presets/03-ilford-xp2-super-400.json)
**Family:** 400-Speed Classics  |  **Era:** 1980 (XP1) / 1991 (XP2) / 1998-present (XP2 Super)
**Family peers:** [Kodak Tri-X 400](./01-kodak-tri-x-400.md), [Ilford HP5 Plus 400](./02-ilford-hp5-plus-400.md), [Kodak T-Max 400](./08-kodak-tmax-400.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ilford XP2 Super Technical Information (Nov 2018) |
| **Emulsion / Grain Architecture** | Chromogenic C-41 dye-cloud (silver bleached out completely) |
| **Reference Chemistry** | Standard C-41 color negative process |
| **Darkroom Print Model** | Grade 2.0 pure diffusion (zero Callier scatter, Q = 1.00) |
| **Datasheet RMS Granularity** | `8.5` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 125 lines/mm (dye-cloud diffusion)` |
| **Measured Simulation Z5 Grain** | `5.93 / 255` RMS, `4.25 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `2` · Structure `2` · Glow `8` |
| **RapidRAW Grain Parameters** | Amount `24` · Size `36` · Roughness `32` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[0.946, 0.725, 0.509, 0.411]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 8) |

---

## 2. Historical Context & Emulsion Physics

Ilford XP2 Super 400 is unique among classic monochrome stocks: it is a C-41 chromogenic film in which developed silver is chemically bleached and fixed away, leaving behind an image formed exclusively by translucent organic dye clouds. Because dye clouds scatter far less light than metallic silver crystals, XP2 exhibits virtually no Callier effect (Q = 1.00), extraordinarily fine effective granularity (~8.5 RMS, nearly half that of silver 400-speed stocks), and an iconic, non-clipping highlight shoulder that actually gets finer-grained as exposure increases. Our v1-to-v2 multi-lighting audit confirmed that pairing XP2's steeper lower-midtone C-41 toe with Grade 2.0 diffusion paper yields velvety blacks without crushing Zone II-III shadows.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Grade 2.0 pure diffusion (zero Callier scatter, Q = 1.00)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Ilford XP2 Super 400 Transfer Curve](../../renders/films/03-ilford-xp2-super-400/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  3.5` | ` +3.5` |
| ` 12.0` | ` 10.2` | ` -1.8` |
| ` 26.0` | ` 21.2` | ` -4.8` |
| ` 46.0` | ` 42.2` | ` -3.8` |
| ` 72.0` | ` 71.5` | ` -0.5` |
| `102.0` | `107.8` | ` +5.8` |
| `134.0` | `148.5` | `+14.5` |
| `166.0` | `187.0` | `+21.0` |
| `194.0` | `213.5` | `+19.5` |
| `214.0` | `228.0` | `+14.0` |
| `236.0` | `239.2` | ` +3.2` |
| `255.0` | `247.0` | ` -8.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Ilford XP2 Super 400 6-Scene Lighting Contact Sheet](../../renders/films/03-ilford-xp2-super-400/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `5` (`3`) | `16` (`19`) | `72` (`73`) | `232` (`221`) | `127` (`110`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `9` (`11`) | `33` (`38`) | `66` (`67`) | `164` (`146`) | `67` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `7` (`7`) | `21` (`26`) | `80` (`79`) | `182` (`160`) | `135` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `3` (`0`) | `5` (`3`) | `28` (`33`) | `197` (`174`) | `114` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `5` (`2`) | `16` (`20`) | `73` (`73`) | `247` (`255`) | `133` (`114`) | `0.00%` |
| Subway Platform (ISO 1250) | `5` (`3`) | `12` (`15`) | `30` (`35`) | `228` (`214`) | `47` (`46`) | `0.00%` |
| Night Neon Puddle (ISO 12800) | `3` (`0`) | `4` (`0`) | `5` (`4`) | `244` (`247`) | `12` (`20`) | `0.00%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Ilford XP2 Super 400 Real 35mm Scans and 100% Native Crops](../../renders/films/03-ilford-xp2-super-400/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 154377259@N04 | `Flickr public feed (reference only)` | `19` / `84` / `138` / `233` | `124` | [Source](https://www.flickr.com/photos/154377259@N04/55628381828/) |
| 2 | `flickr` | 192567548@N07 | `Flickr public feed (reference only)` | `20` / `31` / `44` / `238` | `39` | [Source](https://www.flickr.com/photos/behindthebluemotel/55560195880/) |
| 3 | `flickr` | 200085583@N03 | `Flickr public feed (reference only)` | `17` / `61` / `107` / `228` | `140` | [Source](https://www.flickr.com/photos/h_sakurazuka/55550855852/) |
| 4 | `flickr` | 22458569@N04 | `Flickr public feed (reference only)` | `52` / `66` / `80` / `193` | `29` | [Source](https://www.flickr.com/photos/abbsound/55515860137/) |
| 5 | `flickr` | 15251430@N03 | `Flickr public feed (reference only)` | `27` / `42` / `91` / `242` | `139` | [Source](https://www.flickr.com/photos/fs999/55664253101/) |
| 6 | `flickr` | 204999817@N05 | `Flickr public feed (reference only)` | `8` / `70` / `161` / `253` | `145` | [Source](https://www.flickr.com/photos/204999817@N05/55653955311/) |
| 7 | `flickr` | 202475794@N05 | `Flickr public feed (reference only)` | `16` / `28` / `65` / `242` | `102` | [Source](https://www.flickr.com/photos/202475794@N05/55650340077/) |
| 8 | `flickr` | 194117351@N07 | `Flickr public feed (reference only)` | `48` / `104` / `200` / `245` | `125` | [Source](https://www.flickr.com/photos/194117351@N07/55636870329/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Silky, glow-kissed highlights that refuse to clip (0.00% white clip across all 7 test scenes), smooth skin transitions, rich velvety blacks, and ultra-fine organic dye-cloud texture.
- **Best subjects on GR IV Monochrome:** Window-lit portraits, backlit weddings/events, harsh midday sun where silver stocks clip, and minimalist tones.
- **Contrast vs family peers:** Nearly half the grain RMS of Tri-X and HP5+ at 400 speed; smoother, more romantic highlight glow than T-Max 400.
