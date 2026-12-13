# 02. Ilford HP5 Plus 400

**Preset file:** [`presets/02-ilford-hp5-plus-400.json`](../../presets/02-ilford-hp5-plus-400.json)
**RapidRAW Folder:** `B&W — 1. Wide Latitude & Smooth`  |  **Family:** 400-Speed Classics  |  **Era:** 1976 (HP5) / 1989-present (HP5 Plus)
**Family peers:** [Kodak Tri-X 400](./01-kodak-tri-x-400.md), [Ilford XP2 Super 400](./03-ilford-xp2-super-400.md), [Ilford FP4 Plus 125](./04-ilford-fp4-plus-125.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Ilford HP5 Plus Technical Information (Nov 2018) |
| **Emulsion / Grain Architecture** | Classic cubic silver halide (wide-latitude twin-emulsion) |
| **Reference Chemistry** | Ilford ID-11 / Ilfotec HC (stock, G-bar = 0.62) |
| **Darkroom Print Model** | Ilford Multigrade / Polymax Grade 2.0 diffusion (Q = 1.04) |
| **Datasheet RMS Granularity** | `16` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `45 / 100 lines/mm (estimated equivalent)` |
| **Measured Simulation Z5 Grain** | `10.60 / 255` RMS, `4.85 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `2` · Structure `5` · Glow `3` |
| **RapidRAW Grain Parameters** | Amount `42` · Size `46` · Roughness `58` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.164, 1.15, 0.895, 0.658]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (flickr: 3, wikimedia: 5) |

---

## 2. Historical Context & Emulsion Physics

Ilford HP5 Plus 400 is the quintessential open-shadow, malleable 400-speed reportage stock. Compared with Tri-X, its official Ilford characteristic curve exhibits a gentler midtone gradient (G-bar = 0.62) and a longer, more gradual straight line extending deep into both shadow toe and highlight shoulder. Printed on Ilford Multigrade Grade 2.0 diffusion paper (Q = 1.00), HP5+ preserves generous shadow texture in Zone II-III and compresses bright speculars smoothly without hard clipping. Its grain (RMS ~16) is slightly more uniform salt-and-pepper than Tri-X's clumpier silver aggregates.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Ilford Multigrade / Polymax Grade 2.0 diffusion (Q = 1.04)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Ilford HP5 Plus 400 Transfer Curve](../../renders/films/02-ilford-hp5-plus-400/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  4.0` | ` +4.0` |
| ` 12.0` | ` 12.5` | ` +0.5` |
| ` 26.0` | ` 22.5` | ` -3.5` |
| ` 46.0` | ` 41.7` | ` -4.3` |
| ` 72.0` | ` 66.8` | ` -5.2` |
| `102.0` | ` 95.7` | ` -6.3` |
| `134.0` | `126.6` | ` -7.4` |
| `166.0` | `163.7` | ` -2.3` |
| `194.0` | `196.3` | ` +2.3` |
| `214.0` | `219.3` | ` +5.3` |
| `236.0` | `239.0` | ` +3.0` |
| `255.0` | `251.5` | ` -3.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Ilford HP5 Plus 400 6-Scene Lighting Contact Sheet](../../renders/films/02-ilford-hp5-plus-400/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `8` (`5`) | `19` (`21`) | `60` (`66`) | `233` (`226`) | `106` (`110`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `13` (`13`) | `31` (`35`) | `56` (`60`) | `149` (`150`) | `54` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `10` (`9`) | `23` (`26`) | `68` (`72`) | `174` (`166`) | `114` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `4` (`1`) | `8` (`5`) | `27` (`30`) | `190` (`182`) | `92` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `7` (`4`) | `19` (`21`) | `60` (`65`) | `250` (`252`) | `112` (`116`) | `0.00%` |
| Subway Platform (ISO 1250) | `7` (`5`) | `16` (`16`) | `28` (`32`) | `226` (`220`) | `36` (`40`) | `0.00%` |
| Night Neon Puddle (ISO 12800) | `4` (`0`) | `5` (`1`) | `8` (`6`) | `249` (`252`) | `15` (`21`) | `0.00%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Ilford HP5 Plus 400 Real 35mm Scans and 100% Native Crops](../../renders/films/02-ilford-hp5-plus-400/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 45971221@N00 | `Flickr public feed (reference only)` | `7` / `44` / `130` / `228` | `134` | [Source](https://www.flickr.com/photos/grownupboy/55642981198/) |
| 2 | `wikimedia` | Kai Burghardt | `CC BY-SA 4.0` | `23` / `43` / `78` / `250` | `107` | [Source](https://commons.wikimedia.org/wiki/File:20180108laatzenStation.png) |
| 3 | `wikimedia` | Ericd at English Wikipedia | `CC BY-SA 3.0` | `8` / `16` / `24` / `255` | `59` | [Source](https://commons.wikimedia.org/wiki/File:DIRTRUCKS-RUI-WIKIPEDIA.jpg) |
| 4 | `flickr` | 53683896@N05 | `Flickr public feed (reference only)` | `5` / `8` / `23` / `251` | `68` | [Source](https://www.flickr.com/photos/53683896@N05/55623935852/) |
| 5 | `wikimedia` | Jakub T. Jankiewicz | `CC BY-SA 4.0` | `7` / `28` / `70` / `253` | `137` | [Source](https://commons.wikimedia.org/wiki/File:Domek_Tkaczki_B%26W.jpg) |
| 6 | `wikimedia` | Nils Erik Mühlfried | `CC BY-SA 3.0` | `24` / `88` / `222` / `243` | `144` | [Source](https://commons.wikimedia.org/wiki/File:Misty_Meadow_(236816349).jpeg) |
| 7 | `flickr` | 35629248@N02 | `Flickr public feed (reference only)` | `13` / `24` / `45` / `208` | `68` | [Source](https://www.flickr.com/photos/micahmccoy/55608031606/) |
| 8 | `wikimedia` | RomanaSytnyk | `CC BY-SA 4.0` | `1` / `42` / `163` / `248` | `157` | [Source](https://commons.wikimedia.org/wiki/File:%D0%91%D1%83%D0%B4%D0%B8%D0%BD%D0%BE%D0%BA,_%D0%B2_%D1%8F%D0%BA%D0%BE%D0%BC%D1%83_%D0%B2_1970%E2%80%941976_%D1%80%D0%BE%D0%BA%D0%B0%D1%85_%D0%B6%D0%B8%D0%B2_%D0%B2%D0%B8%D0%B4%D0%B0%D1%82%D0%BD%D0%B8%D0%B9_%D1%80%D0%B0%D0%B4%D1%8F%D0%BD%D1%81%D1%8C%D0%BA%D0%B8%D0%B9_%D0%B2%D1%87%D0%B5%D0%BD%D0%B8%D0%B9,_%D0%BB%D1%96%D1%81%D0%BE%D0%B2%D0%BE%D0%B4,_%D0%B1%D0%BE%D1%82%D0%B0%D0%BD%D1%96%D0%BA,_%D0%B2%D1%96%D1%86%D0%B5-%D0%BF%D1%80%D0%B5%D0%B7%D0%B8%D0%B4%D0%B5%D0%BD%D1%82_%D0%90%D0%9D_%D0%A3%D0%A0%D0%A1%D0%A0_%D0%9F._%D0%A1._%D0%9F%D0%BE%D0%B3%D1%80%D0%B5%D0%B1%D0%BD%D1%8F%D0%BA,.jpg) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Open, readable Zone II-III shadows, gentle malleable midtones, smooth highlight protection (0.00% clip even on the harsh Studio High-DR window test), and classic 400-speed grain.
- **Best subjects on GR IV Monochrome:** Overcast documentary work, mixed window/interior light, candid portraits where shadow detail matters, or as a forgiving base for custom dodging/burning.
- **Contrast vs family peers:** More open shadows and gentler contrast than Tri-X 400; grittier and more organic than T-Max 400; slightly livelier silver texture than XP2 Super 400.
