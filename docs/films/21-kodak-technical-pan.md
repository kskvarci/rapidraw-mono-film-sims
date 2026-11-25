# 21. Kodak Technical Pan 2415

**Preset file:** [`presets/21-kodak-technical-pan.json`](../../presets/21-kodak-technical-pan.json)
**Family:** German & Specialty Classics  |  **Era:** 1977-2004 (TP 2415 extended-red microfilm pictorial legend)
**Family peers:** [Agfa APX 25](./18-agfa-apx-25.md), [Fujifilm Neopan Acros 100 II](./11-fuji-acros-100.md), [Kodak T-Max 100](./05-kodak-tmax-100.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication P-255 (Rev. 2003, p. 11 Technidol vector) |
| **Emulsion / Grain Architecture** | Ultra-microfine extended-red panchromatic silver halide (Estar-AH base) |
| **Reference Chemistry** | Kodak Technidol Liquid Developer (9 min @ 20 C, EI 25, CI = 0.65) |
| **Darkroom Print Model** | Kodak Polymax Grade 2.35 diffusion (virtually zero Callier scatter, Q = 1.02) |
| **Datasheet RMS Granularity** | `4` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `125 / 320 lines/mm (highest resolving power in catalog)` |
| **Measured Simulation Z5 Grain** | `0.98 / 255` RMS, `3.46 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `9` · Structure `13` · Glow `0` |
| **RapidRAW Grain Parameters** | Amount `4` · Size `18` · Roughness `15` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.239, 0.785, 0.368, 0.142]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (wikimedia: 4, flickr: 4) |

---

## 2. Historical Context & Emulsion Physics

Kodak Technical Pan 2415 (TP 2415) was originally designed for solar physics, photomicrography, and high-altitude surveillance — boasting an unmatched **320 lines/mm** resolving power and an RMS granularity **below 4** (so fine Kodak's standard diffuse densitometer could barely measure it!). Photographers discovered that developing Tech Pan at EI 25 in compensating **Kodak Technidol LC** tamed its native lith contrast down to a silky continuous-tone `CI = 0.65` (verified via exact PDF vector extraction from Kodak Publication P-255, p. 11). The result is porcelain-smooth, virtually grainless large-format clarity from a 35mm frame. Note: Tech Pan's extended red sensitivity (to 690 nm, which renders skies dramatic and smooths skin blemishes) can be echoed on the GR IV Monochrome by mounting a physical orange (#21) or light-red (#25) glass filter.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Grade 2.35 diffusion (virtually zero Callier scatter, Q = 1.02)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Kodak Technical Pan 2415 Transfer Curve](../../renders/films/21-kodak-technical-pan/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.0` | ` +2.0` |
| ` 12.0` | `  4.5` | ` -7.5` |
| ` 26.0` | ` 10.7` | `-15.3` |
| ` 46.0` | ` 26.6` | `-19.4` |
| ` 72.0` | ` 58.2` | `-13.8` |
| `102.0` | `102.0` | ` +0.0` |
| `134.0` | `146.1` | `+12.1` |
| `166.0` | `193.3` | `+27.3` |
| `194.0` | `228.0` | `+34.0` |
| `214.0` | `243.7` | `+29.7` |
| `236.0` | `251.8` | `+15.8` |
| `255.0` | `254.5` | ` -0.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Kodak Technical Pan 2415 6-Scene Lighting Contact Sheet](../../renders/films/21-kodak-technical-pan/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `3` (`3`) | `7` (`19`) | `59` (`73`) | `247` (`221`) | `133` (`110`) | `0.39%` |
| Harsh Desert Sun (ISO 160) | `4` (`11`) | `19` (`38`) | `52` (`67`) | `165` (`146`) | `74` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `3` (`7`) | `11` (`26`) | `69` (`79`) | `186` (`160`) | `144` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`0`) | `3` (`3`) | `15` (`33`) | `207` (`174`) | `112` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `2` (`2`) | `7` (`20`) | `61` (`73`) | `255` (`255`) | `140` (`114`) | `5.35%` |
| Subway Platform (ISO 1250) | `3` (`3`) | `5` (`15`) | `17` (`35`) | `245` (`214`) | `39` (`46`) | `0.60%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `2` (`0`) | `3` (`4`) | `254` (`247`) | `6` (`20`) | `1.46%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak Technical Pan 2415 Real 35mm Scans and 100% Native Crops](../../renders/films/21-kodak-technical-pan/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `wikimedia` | Alexandar Vujadinovic | `CC BY-SA 4.0` | `62` / `114` / `182` / `252` | `107` | [Source](https://commons.wikimedia.org/wiki/File:2012_Stockholm_Citybanan_construction_at_Riddarfj%C3%A4rden.jpg) |
| 2 | `flickr` | 143732196@N02 | `Flickr public feed (reference only)` | `30` / `48` / `80` / `226` | `92` | [Source](https://www.flickr.com/photos/jaime_lebre/54960311087/) |
| 3 | `wikimedia` | Alberto Korda | `Public domain` | `22` / `41` / `113` / `243` | `190` | [Source](https://commons.wikimedia.org/wiki/File:Che_Guevara_-_Guerrillero_Heroico_by_Alberto_Korda_-_Original.jpg) |
| 4 | `flickr` | 33182025@N00 | `Flickr public feed (reference only)` | `20` / `51` / `97` / `239` | `125` | [Source](https://www.flickr.com/photos/axle81401/54888063330/) |
| 5 | `wikimedia` | E. Kolmhofer, H. Raab; Johannes-Kepler-Observatory, Linz, Au | `CC BY-SA 3.0` | `5` / `14` / `26` / `247` | `61` | [Source](https://commons.wikimedia.org/wiki/File:Hyakutake.jpg) |
| 6 | `wikimedia` | gianni from Asti, Italy | `CC BY-SA 2.0` | `0` / `0` / `13` / `214` | `120` | [Source](https://commons.wikimedia.org/wiki/File:La_luna_-_Flickr_-_xamad.jpg) |
| 7 | `flickr` | 18387848@N00 | `Flickr public feed (reference only)` | `53` / `108` / `133` / `254` | `60` | [Source](https://www.flickr.com/photos/thereisnocat/54837455447/) |
| 8 | `flickr` | 196874367@N02 | `Flickr public feed (reference only)` | `26` / `112` / `197` / `255` | `112` | [Source](https://www.flickr.com/photos/196874367@N02/53256654769/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Virtually grainless microfilm clarity (Z5 RMS 0.98/255 — lowest in the 22-film catalog!), porcelain-smooth linear continuous tones, deep crisp blacks, and razor-sharp micro-acutance (`clarity=9, structure=13`).
- **Best subjects on GR IV Monochrome:** Fine-art landscapes, ultra-detailed architecture, macro/botanical studies, porcelain-skin portraits (add a physical orange/red lens filter to emulate Tech Pan's 690 nm extended-red response).
- **Contrast vs family peers:** Virtually zero grain even compared to Fuji Acros 100 II and Agfa APX 25; smoother, less exaggerated highlight shoulder than Pan F+ 50 and APX 25.
