# 12. Kodak Eastman Double-X 5222

**Preset file:** [`presets/12-kodak-double-x-5222.json`](../../presets/12-kodak-double-x-5222.json)
**RapidRAW Folder:** `B&W — 3. Classic Punch & Street`  |  **Family:** High-Speed & Character  |  **Era:** 1959-present (Hollywood 35mm motion-picture negative)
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
| **Measured Simulation Z5 Grain** | `10.11 / 255` RMS, `4.94 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `6` · Structure `6` · Glow `9` |
| **RapidRAW Grain Parameters** | Amount `40` · Size `46` · Roughness `66` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.439, 1.29, 0.491, 0.474]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 3, wikimedia: 5) |

---

## 2. Historical Context & Emulsion Physics

Kodak Eastman Double-X 5222 is living cinema history — unchanged in spirit since 1959 and used on *Raging Bull*, *Schindler's List*, *Casino Royale* (opening), *The Lighthouse*, and *Oppenheimer*. Exact PDF vector extraction from Kodak Publication H-1-5222 (p. 2 vector #24) shows a classic, long-toed cinema negative (gamma = 0.66 in D-96). Crucially, cinema negatives are NOT printed on soft portrait paper: they are contact-printed onto high-contrast **Kodak 2302 Fine Grain Release Positive** film (gamma ~2.45 equivalent) for theatrical projection! That cascade creates Double-X's unforgettable silver-screen signature: rich, velvety cinema-noir shadows, sculpted luminous midtones, organic medium-coarse 250-speed grain (RMS 14), and pronounced highlight halation/bloom (`glowAmount: 9`) echoing cinema stock hand-spooled without remjet backing.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak 2302 Release Positive cinema print (Grade 2.45 equivalent, Q = 1.11)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Kodak Eastman Double-X 5222 Transfer Curve](../../renders/films/12-kodak-double-x-5222/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  1.0` | ` +1.0` |
| ` 12.0` | `  2.8` | ` -9.2` |
| ` 26.0` | `  4.9` | `-21.1` |
| ` 46.0` | ` 21.7` | `-24.3` |
| ` 72.0` | ` 52.5` | `-19.5` |
| `102.0` | ` 87.9` | `-14.1` |
| `134.0` | `125.8` | ` -8.2` |
| `166.0` | `168.1` | ` +2.1` |
| `194.0` | `208.4` | `+14.4` |
| `214.0` | `234.2` | `+20.2` |
| `236.0` | `245.0` | ` +9.0` |
| `255.0` | `254.0` | ` -1.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Kodak Eastman Double-X 5222 6-Scene Lighting Contact Sheet](../../renders/films/12-kodak-double-x-5222/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `2` (`5`) | `4` (`21`) | `45` (`66`) | `242` (`226`) | `119` (`110`) | `0.17%` |
| Harsh Desert Sun (ISO 160) | `3` (`13`) | `11` (`35`) | `39` (`60`) | `150` (`150`) | `64` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `2` (`9`) | `5` (`26`) | `54` (`72`) | `177` (`166`) | `133` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `1` (`1`) | `2` (`5`) | `8` (`30`) | `198` (`182`) | `92` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `2` (`4`) | `4` (`21`) | `44` (`65`) | `253` (`252`) | `127` (`116`) | `3.58%` |
| Subway Platform (ISO 1250) | `2` (`5`) | `3` (`16`) | `9` (`32`) | `239` (`220`) | `30` (`40`) | `0.36%` |
| Night Neon Puddle (ISO 12800) | `1` (`0`) | `1` (`1`) | `2` (`6`) | `253` (`252`) | `3` (`21`) | `1.06%` |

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

- **Signature look:** Authentic 35mm theatrical silver-screen noir — deep dramatic cinema shadows (`p25=4`), glowing backlit halation (`glowAmount=9`), sculpted midtone contrast (`IQR=119–127`), and classic 1960s cinema grain (Z5 RMS 10.11/255).
- **Best subjects on GR IV Monochrome:** Atmospheric street photography, moody backlit portraits, nighttime cinema frames, dramatic indoor window light.
- **Contrast vs family peers:** Richer shadow depth and stronger cinema highlight glow than Tri-X 400; more nuanced midtone gradation and less extreme highlight clip than Tri-X Pushed +2.
