# 12. Kodak Eastman Double-X 5222

**Preset file:** [`presets/12-kodak-double-x-5222.json`](../../presets/12-kodak-double-x-5222.json)
**Family:** High-Speed & Character  |  **Era:** 1959-present (Hollywood 35mm motion-picture negative)
**Family peers:** [Kodak Tri-X 400](./01-kodak-tri-x-400.md), [Kodak Plus-X Pan 125](./07-kodak-plus-x-125.md), [Kodak Tri-X 400 Pushed +2 (EI 1600)](./10-kodak-trix-400-pushed-1600.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication H-1-5222 (Rev. 7-15, p. 2 vector #24) |
| **Emulsion / Grain Architecture** | Classic cinema cubic silver halide (EI 250 daylight / EI 200 tungsten) |
| **Reference Chemistry** | Kodak D-96 motion-picture developer (6.5 min @ 21 C, gamma = 0.66) -> Kodak 2302 Release Positive print |
| **Darkroom Print Model** | Kodak 2302 Release Positive cinema print (Grade 2.45 equivalent, Q = 1.11) |
| **Datasheet RMS Granularity** | `14` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `32 / 100 lines/mm (classic silver-screen halation)` |
| **Measured Simulation Z5 Grain** | `9.86 / 255` RMS, `4.97 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `6` · Structure `6` · Glow `9` |
| **RapidRAW Grain Parameters** | Amount `40` · Size `46` · Roughness `66` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.1, 0.59, 0.209, 0.174]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 3, wikimedia: 5) |

---

## 2. Historical Context & Emulsion Physics

Kodak Eastman Double-X 5222 is living cinema history — unchanged in spirit since 1959 and used on *Raging Bull*, *Schindler's List*, *Casino Royale* (opening), *The Lighthouse*, and *Oppenheimer*. Exact PDF vector extraction from Kodak Publication H-1-5222 (p. 2 vector #24) shows a classic, long-toed cinema negative (gamma = 0.66 in D-96). Crucially, cinema negatives are NOT printed on soft portrait paper: they are contact-printed onto high-contrast **Kodak 2302 Fine Grain Release Positive** film (gamma ~2.45 equivalent) for theatrical projection! That cascade creates Double-X's unforgettable silver-screen signature: rich, velvety cinema-noir shadows, sculpted luminous midtones, organic medium-coarse 250-speed grain (RMS 14), and pronounced highlight halation/bloom (`glowAmount: 9`) echoing cinema stock hand-spooled without remjet backing.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak 2302 Release Positive cinema print (Grade 2.45 equivalent, Q = 1.11)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Kodak Eastman Double-X 5222 Transfer Curve](../../renders/films/12-kodak-double-x-5222/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.0` | ` +2.0` |
| ` 12.0` | `  3.3` | ` -8.7` |
| ` 26.0` | `  9.9` | `-16.1` |
| ` 46.0` | ` 30.1` | `-15.9` |
| ` 72.0` | ` 64.1` | ` -7.9` |
| `102.0` | `104.2` | ` +2.2` |
| `134.0` | `152.9` | `+18.9` |
| `166.0` | `204.0` | `+38.0` |
| `194.0` | `234.8` | `+40.8` |
| `214.0` | `246.6` | `+32.6` |
| `236.0` | `251.2` | `+15.2` |
| `255.0` | `254.5` | ` -0.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Kodak Eastman Double-X 5222 6-Scene Lighting Contact Sheet](../../renders/films/12-kodak-double-x-5222/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `2` (`3`) | `6` (`19`) | `65` (`73`) | `249` (`221`) | `140` (`110`) | `0.34%` |
| Harsh Desert Sun (ISO 160) | `3` (`11`) | `21` (`38`) | `57` (`67`) | `174` (`146`) | `75` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `2` (`7`) | `10` (`26`) | `74` (`79`) | `198` (`160`) | `153` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`0`) | `2` (`3`) | `16` (`33`) | `217` (`174`) | `116` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `2` (`2`) | `6` (`20`) | `66` (`73`) | `255` (`255`) | `148` (`114`) | `5.13%` |
| Subway Platform (ISO 1250) | `2` (`3`) | `4` (`15`) | `18` (`35`) | `247` (`214`) | `45` (`46`) | `0.53%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `2` (`0`) | `2` (`4`) | `253` (`247`) | `4` (`20`) | `1.38%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak Eastman Double-X 5222 Real 35mm Scans and 100% Native Crops](../../renders/films/12-kodak-double-x-5222/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 90038869@N06 | `Flickr public feed (reference only)` | `0` / `0` / `21` / `244` | `180` | [Source](https://www.flickr.com/photos/krixoff/55660747958/) |
| 2 | `wikimedia` | Jay DeFehr | `CC BY-SA 2.0` | `54` / `95` / `147` / `233` | `86` | [Source](https://commons.wikimedia.org/wiki/File:53689415991_-_Flickr_-_Jay_DeFehr.jpg) |
| 3 | `wikimedia` | Phillip Pessar from Miami, USA | `CC BY 2.0` | `0` / `47` / `189` / `255` | `189` | [Source](https://commons.wikimedia.org/wiki/File:Former_Hatchs,_Belks,_Burdines_Department_Store_(9556913633).jpg) |
| 4 | `wikimedia` | Colin Poellot | `CC BY-SA 2.0` | `38` / `70` / `110` / `243` | `77` | [Source](https://commons.wikimedia.org/wiki/File:Grant%27s_Tomb_-_Flickr_-_colinpoe.jpg) |
| 5 | `flickr` | 7940758@N07 | `Flickr public feed (reference only)` | `15` / `15` / `16` / `234` | `60` | [Source](https://www.flickr.com/photos/mujitra/55659794529/) |
| 6 | `flickr` | 96241185@N03 | `Flickr public feed (reference only)` | `16` / `45` / `107` / `228` | `106` | [Source](https://www.flickr.com/photos/pavellarkin/55523624878/) |
| 7 | `wikimedia` | Earth Science and Remote Sensing Unit, Lyndon B. Johnson Spa | `Public domain` | `45` / `124` / `166` / `227` | `62` | [Source](https://commons.wikimedia.org/wiki/File:ISS015-E-5222_-_View_of_Tajikistan.jpg) |
| 8 | `wikimedia` | Petra Gall | `CC0` | `12` / `17` / `40` / `228` | `112` | [Source](https://commons.wikimedia.org/wiki/File:Petra_Gall_-_Self-portrait,_1985_-_01.jpg) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Authentic 35mm theatrical silver-screen noir — deep dramatic cinema shadows (`p25=6`), glowing backlit halation (`glowAmount=9`), sculpted midtone contrast (`IQR=140`), and classic 1960s cinema grain (Z5 RMS 9.86/255).
- **Best subjects on GR IV Monochrome:** Atmospheric street photography, moody backlit portraits, nighttime cinema frames, dramatic indoor window light.
- **Contrast vs family peers:** Richer shadow depth and stronger cinema highlight glow than Tri-X 400; more nuanced midtone gradation and less extreme highlight clip than Tri-X Pushed +2.
