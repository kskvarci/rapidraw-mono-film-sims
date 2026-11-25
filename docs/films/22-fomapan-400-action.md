# 22. Fomapan 400 Action

**Preset file:** [`presets/22-fomapan-400-action.json`](../../presets/22-fomapan-400-action.json)
**Family:** German & Specialty Classics  |  **Era:** 1990s-present (Foma Bohemia, Hradec Králové, Czech Republic)
**Family peers:** [Kodak Tri-X 400](./01-kodak-tri-x-400.md), [Kodak Eastman Double-X 5222](./12-kodak-double-x-5222.md), [Fujifilm Neopan 400 Presto](./16-fuji-neopan-400.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Foma Bohemia Fomapan 400 Action Technical Data Sheet (p. 4 vector) |
| **Emulsion / Grain Architecture** | Traditional thick-coated European cubic silver halide |
| **Reference Chemistry** | Ilford Microphen / Kodak D-76 (9 min @ 20 C, effective EI 250-320) |
| **Darkroom Print Model** | Fomabrom Variant fiber Grade 1.85 semi-condenser (Q = 1.10) |
| **Datasheet RMS Granularity** | `17.5` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `40 / 90 lines/mm` |
| **Measured Simulation Z5 Grain** | `11.95 / 255` RMS, `5.20 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `4` · Structure `7` · Glow `8` |
| **RapidRAW Grain Parameters** | Amount `48` · Size `50` · Roughness `76` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.0, 0.67, 0.405, 0.216]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **4 independent scans** from **4 unique photographers** (flickr: 4) |

---

## 2. Historical Context & Emulsion Physics

Coated in Hradec Králové using traditional mid-century European thick-emulsion silver-halide technology, Fomapan 400 Action is the last surviving affordable classic-recipe 400-speed film with genuine vintage quirks. Exact PDF vector extraction from Foma Bohemia's official Technical Data Sheet (p. 4, Microphen 9 min) reveals why Fomapan 400 looks unmistakably different from Kodak and Ilford: its true shadow speed sits closer to EI 250-320, producing an abrupt, graphic shadow toe that drops deep shadows quickly into dark charcoal (`p25=5`), followed by bold punchy midtones, an early protective highlight roll-off (`0.00%` clip on Studio High-DR!), classic halation bloom (`glowAmount=8`), and gritty, nostalgic RMS 17.5 cubic grain.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Fomabrom Variant fiber Grade 1.85 semi-condenser (Q = 1.10)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Fomapan 400 Action Transfer Curve](../../renders/films/22-fomapan-400-action/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  4.5` | ` +4.5` |
| ` 12.0` | `  4.9` | ` -7.1` |
| ` 26.0` | `  5.8` | `-20.2` |
| ` 46.0` | ` 13.5` | `-32.5` |
| ` 72.0` | ` 52.1` | `-19.9` |
| `102.0` | ` 94.2` | ` -7.8` |
| `134.0` | `146.3` | `+12.3` |
| `166.0` | `196.6` | `+30.6` |
| `194.0` | `224.6` | `+30.6` |
| `214.0` | `238.0` | `+24.0` |
| `236.0` | `246.9` | `+10.9` |
| `255.0` | `251.0` | ` -4.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Fomapan 400 Action 6-Scene Lighting Contact Sheet](../../renders/films/22-fomapan-400-action/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `4` (`3`) | `5` (`19`) | `53` (`73`) | `242` (`221`) | `134` (`110`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `5` (`11`) | `9` (`38`) | `44` (`67`) | `168` (`146`) | `76` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `4` (`7`) | `6` (`26`) | `63` (`79`) | `193` (`160`) | `150` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `4` (`0`) | `5` (`3`) | `7` (`33`) | `210` (`174`) | `104` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `4` (`2`) | `5` (`20`) | `55` (`73`) | `251` (`255`) | `143` (`114`) | `0.00%` |
| Subway Platform (ISO 1250) | `4` (`3`) | `5` (`15`) | `8` (`35`) | `239` (`214`) | `29` (`46`) | `0.00%` |
| Night Neon Puddle (ISO 12800) | `4` (`0`) | `4` (`0`) | `5` (`4`) | `249` (`247`) | `2` (`20`) | `0.00%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **4 real 35mm negative scans** shot and scanned by **4 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Fomapan 400 Action Real 35mm Scans and 100% Native Crops](../../renders/films/22-fomapan-400-action/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 91906228@N05 | `Flickr public feed (reference only)` | `44` / `78` / `117` / `253` | `97` | [Source](https://www.flickr.com/photos/3flyte/55668670490/) |
| 2 | `flickr` | 194457331@N05 | `Flickr public feed (reference only)` | `15` / `18` / `20` / `232` | `8` | [Source](https://www.flickr.com/photos/194457331@N05/55665986862/) |
| 3 | `flickr` | 204859197@N02 | `Flickr public feed (reference only)` | `19` / `28` / `69` / `243` | `98` | [Source](https://www.flickr.com/photos/204859197@N02/55667039563/) |
| 4 | `flickr` | 204919706@N04 | `Flickr public feed (reference only)` | `6` / `21` / `60` / `247` | `125` | [Source](https://www.flickr.com/photos/204919706@N04/55664064511/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Authentic old-world Eastern European film grit — abrupt graphic shadows (`p25=5`), punchy nostalgic midtones, gentle halation-kissed highlights (`0.00%` clip), and chunky RMS 17.5 cubic grain (Z5 RMS 11.95/255).
- **Best subjects on GR IV Monochrome:** Gritty documentary, vintage-mood street frames, overcast industrial/urban textures, atmospheric portraits.
- **Contrast vs family peers:** Heavier shadow drop and grittier texture than HP5+ 400; more vintage halation and gentler highlight ceiling than Kodak Tri-X 400; rougher and less modern than Fuji Neopan 400 Presto.
