# 01. Kodak Tri-X 400

**Preset file:** [`presets/01-kodak-tri-x-400.json`](../../presets/01-kodak-tri-x-400.json)
**Family:** 400-Speed Classics  |  **Era:** 1954-present (modernized 2002 as 400TX)
**Family peers:** [Ilford HP5 Plus 400](./02-ilford-hp5-plus-400.md), [Kodak T-Max 400](./08-kodak-tmax-400.md), [Kodak Tri-X 400 Pushed +2 (EI 1600)](./10-kodak-trix-400-pushed-1600.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication F-4017 (Rev. 2-16) |
| **Emulsion / Grain Architecture** | Classic cubic silver halide (double-coated broad-latitude emulsion) |
| **Reference Chemistry** | Kodak D-76 (stock, 6.75 min @ 20 C, CI = 0.56) |
| **Darkroom Print Model** | Kodak Polymax Fine Art Grade 2.45 fiber, semi-condenser (Q = 1.10) |
| **Datasheet RMS Granularity** | `17` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 100 lines/mm (TOC 1.6:1 / 1000:1)` |
| **Measured Simulation Z5 Grain** | `11.43 / 255` RMS, `5.10 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `5` · Structure `10` · Glow `5` |
| **RapidRAW Grain Parameters** | Amount `46` · Size `48` · Roughness `72` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.161, 0.745, 0.341, 0.284]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 5, wikimedia: 3) |

---

## 2. Historical Context & Emulsion Physics

Kodak Tri-X 400 (400TX) is the defining photojournalistic emulsion of the second half of the 20th century. Its classic cubic silver-halide crystals exhibit a broad grain-size distribution: large sensitive grains carry the toe speed while smaller grains fill out the upper scale. When enlarged through a classic condenser enlarger (Callier Q = 1.15), light scattering off metallic silver clumps adds selective midtone and highlight punch while dropping Zone II-III shadows decisively toward rich paper D-max. Kodak F-4017 lists an RMS granularity of 17 (diffuse, 48 um aperture) and resolving power of 50 lpmm (1.6:1) / 100 lpmm (1000:1) — producing Tri-X's unmistakable tactile, clumped 35mm grit and energetic edge acutance.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Fine Art Grade 2.45 fiber, semi-condenser (Q = 1.10)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Kodak Tri-X 400 Transfer Curve](../../renders/films/01-kodak-tri-x-400/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  3.5` | ` +3.5` |
| ` 12.0` | `  8.0` | ` -4.0` |
| ` 26.0` | ` 17.2` | ` -8.8` |
| ` 46.0` | ` 38.8` | ` -7.2` |
| ` 72.0` | ` 70.0` | ` -2.0` |
| `102.0` | `106.2` | ` +4.2` |
| `134.0` | `147.4` | `+13.4` |
| `166.0` | `193.7` | `+27.7` |
| `194.0` | `226.2` | `+32.2` |
| `214.0` | `241.1` | `+27.1` |
| `236.0` | `248.6` | `+12.6` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Kodak Tri-X 400 6-Scene Lighting Contact Sheet](../../renders/films/01-kodak-tri-x-400/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `5` (`3`) | `12` (`19`) | `70` (`73`) | `245` (`221`) | `130` (`110`) | `0.28%` |
| Harsh Desert Sun (ISO 160) | `7` (`11`) | `29` (`38`) | `64` (`67`) | `167` (`146`) | `70` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `6` (`7`) | `18` (`26`) | `79` (`79`) | `190` (`160`) | `138` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `3` (`0`) | `5` (`3`) | `24` (`33`) | `209` (`174`) | `113` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `4` (`2`) | `13` (`20`) | `72` (`73`) | `254` (`255`) | `136` (`114`) | `4.72%` |
| Subway Platform (ISO 1250) | `5` (`3`) | `10` (`15`) | `26` (`35`) | `242` (`214`) | `47` (`46`) | `0.44%` |
| Night Neon Puddle (ISO 12800) | `3` (`0`) | `4` (`0`) | `5` (`4`) | `252` (`247`) | `9` (`20`) | `0.35%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak Tri-X 400 Real 35mm Scans and 100% Native Crops](../../renders/films/01-kodak-tri-x-400/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 190914630@N02 | `Flickr public feed (reference only)` | `0` / `23` / `88` / `248` | `118` | [Source](https://www.flickr.com/photos/190914630@N02/55651470973/) |
| 2 | `wikimedia` | Leonidas Arvanitis | `CC BY-SA 4.0` | `104` / `163` / `213` / `252` | `77` | [Source](https://commons.wikimedia.org/wiki/File:Along_the_Niger_river.jpg) |
| 3 | `flickr` | 48308113@N04 | `Flickr public feed (reference only)` | `5` / `48` / `107` / `240` | `107` | [Source](https://www.flickr.com/photos/bastiank/55646585268/) |
| 4 | `flickr` | 204999458@N07 | `Flickr public feed (reference only)` | `9` / `24` / `116` / `241` | `176` | [Source](https://www.flickr.com/photos/204999458@N07/55553436703/) |
| 5 | `flickr` | 203038318@N08 | `Flickr public feed (reference only)` | `2` / `31` / `92` / `242` | `116` | [Source](https://www.flickr.com/photos/069oderzo/55553021345/) |
| 6 | `wikimedia` | Toomore Chiang | `CC BY 3.0` | `37` / `62` / `97` / `197` | `75` | [Source](https://commons.wikimedia.org/wiki/File:%E4%B8%B8%E4%B9%8B%E5%85%A7_Tokyo_Japan_Kodak_Tri_X_Nikon_Fm2_(217083955).jpeg) |
| 7 | `wikimedia` | Jesús Eduardo Arteaga Flores | `CC BY-SA 4.0` | `20` / `23` / `89` / `245` | `115` | [Source](https://commons.wikimedia.org/wiki/File:Amanecer_en_la_Secundaria.jpg) |
| 8 | `flickr` | 135302578@N07 | `Flickr public feed (reference only)` | `31` / `113` / `155` / `229` | `74` | [Source](https://www.flickr.com/photos/tomschulz/55358998142/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Punchy midtone micro-contrast, crisp luminous Zone VIII-IX peaks, decisive deep shadows, and tactile 35mm clumped grain.
- **Best subjects on GR IV Monochrome:** Street reportage, environmental portraits, high-contrast sunlight, architectural shadow geometry.
- **Contrast vs family peers:** Punchier midtone IQR and deeper shadows than Ilford HP5 Plus 400; noticeably grittier and more expressive than Kodak T-Max 400; less forgiving in blown speculars than Ilford XP2 Super 400.
