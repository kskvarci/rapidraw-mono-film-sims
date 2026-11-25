# 15. Kodak T-Max P3200

**Preset file:** [`presets/15-kodak-tmax-p3200.json`](../../presets/15-kodak-tmax-p3200.json)
**Family:** High-Speed & Character  |  **Era:** 1988-2012, relaunched 2018-present (TMZ)
**Family peers:** [Ilford Delta 3200](./09-ilford-delta-3200.md), [Fujifilm Neopan 1600 Super Presto](./17-fuji-neopan-1600.md), [Kodak Tri-X 400 Pushed +2 (EI 1600)](./10-kodak-trix-400-pushed-1600.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Kodak Publication F-4001 (Rev. 2018, p. 12 vector) |
| **Emulsion / Grain Architecture** | Ultra-fast multi-speed Kodak T-Grain tabular silver halide |
| **Reference Chemistry** | Kodak T-Max Developer (1+4, 10 min @ 24 C, EI 3200, CI = 0.72, gamma = 0.82) |
| **Darkroom Print Model** | Kodak Polymax Grade 1.95 semi-condenser (Q = 1.08) |
| **Datasheet RMS Granularity** | `18` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `40 / 125 lines/mm` |
| **Measured Simulation Z5 Grain** | `13.48 / 255` RMS, `5.17 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `4` · Structure `8` · Glow `6` |
| **RapidRAW Grain Parameters** | Amount `54` · Size `54` · Roughness `68` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.104, 0.885, 0.577, 0.216]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **8 independent scans** from **8 unique photographers** (wikimedia: 5, flickr: 3) |

---

## 2. Historical Context & Emulsion Physics

Kodak T-Max P3200 (TMZ) is Kodak's iconic multi-speed nocturnal photojournalism film — a native ISO ~800-1000 tabular T-Grain emulsion engineered explicitly for push processing to EI 1600, 3200, and 6400. Exact PDF vector extraction from Kodak Publication F-4001 (p. 12, T-Max Developer 10 min) shows an elevated high-speed base+fog (`D_min = 0.30`) paired with a surprisingly assertive tabular straight-line gradient (`gamma = 0.82`) and a protective highlight shoulder. Compared to Ilford Delta 3200's soft, huge popcorn grain (RMS 28), T-Max P3200 exhibits markedly crisper, denser RMS 18 tabular grain and noticeably punchier nocturnal contrast.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Kodak Polymax Grade 1.95 semi-condenser (Q = 1.08)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Kodak T-Max P3200 Transfer Curve](../../renders/films/15-kodak-tmax-p3200/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  6.5` | ` +6.5` |
| ` 12.0` | `  9.8` | ` -2.2` |
| ` 26.0` | ` 15.8` | `-10.2` |
| ` 46.0` | ` 30.5` | `-15.5` |
| ` 72.0` | ` 59.7` | `-12.3` |
| `102.0` | ` 96.8` | ` -5.2` |
| `134.0` | `141.6` | ` +7.6` |
| `166.0` | `185.6` | `+19.6` |
| `194.0` | `216.5` | `+22.5` |
| `214.0` | `234.2` | `+20.2` |
| `236.0` | `246.9` | `+10.9` |
| `255.0` | `251.0` | ` -4.0` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Kodak T-Max P3200 6-Scene Lighting Contact Sheet](../../renders/films/15-kodak-tmax-p3200/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `7` (`3`) | `13` (`19`) | `60` (`73`) | `240` (`221`) | `123` (`110`) | `0.00%` |
| Harsh Desert Sun (ISO 160) | `9` (`11`) | `24` (`38`) | `54` (`67`) | `161` (`146`) | `65` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `8` (`7`) | `16` (`26`) | `69` (`79`) | `184` (`160`) | `134` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `6` (`0`) | `8` (`3`) | `20` (`33`) | `201` (`174`) | `102` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `7` (`2`) | `13` (`20`) | `62` (`73`) | `251` (`255`) | `130` (`114`) | `0.00%` |
| Subway Platform (ISO 1250) | `7` (`3`) | `11` (`15`) | `22` (`35`) | `235` (`214`) | `36` (`46`) | `0.00%` |
| Night Neon Puddle (ISO 12800) | `6` (`0`) | `7` (`0`) | `8` (`4`) | `249` (`247`) | `6` (`20`) | `0.00%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **8 real 35mm negative scans** shot and scanned by **8 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Kodak T-Max P3200 Real 35mm Scans and 100% Native Crops](../../renders/films/15-kodak-tmax-p3200/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `wikimedia` | Cadwaladr | `CC BY-SA 3.0` | `29` / `35` / `43` / `248` | `93` | [Source](https://commons.wikimedia.org/wiki/File:Ben_Gallaty.jpg) |
| 2 | `wikimedia` | Acabashi | `CC BY-SA 4.0` | `5` / `34` / `81` / `254` | `126` | [Source](https://commons.wikimedia.org/wiki/File:City_of_London_Cemetery_All_Hallows_Bread_Street_%2B_St_John_the_Evangelist_Watling_Street_reburials_monument_4_DXO_FilmPack_Kodak_T-Max_3200_Photo_1900_preset.jpg) |
| 3 | `flickr` | 77844989@N07 | `Flickr public feed (reference only)` | `17` / `48` / `124` / `247` | `161` | [Source](https://www.flickr.com/photos/77844989@N07/55514884431/) |
| 4 | `flickr` | 47298894@N02 | `Flickr public feed (reference only)` | `20` / `61` / `106` / `245` | `123` | [Source](https://www.flickr.com/photos/lxg_photos/55507760056/) |
| 5 | `flickr` | 155440323@N02 | `Flickr public feed (reference only)` | `12` / `26` / `100` / `237` | `162` | [Source](https://www.flickr.com/photos/jmcguirephotography/55455107692/) |
| 6 | `wikimedia` | incidencematrix | `CC BY 2.0` | `37` / `93` / `142` / `255` | `90` | [Source](https://commons.wikimedia.org/wiki/File:Tracked_-_Flickr_-_incidencematrix.jpg) |
| 7 | `wikimedia` | scorpius73 from Washington, DC, USA | `CC BY-SA 2.0` | `7` / `10` / `13` / `236` | `7` | [Source](https://commons.wikimedia.org/wiki/File:Hugh_Masekela_(1389962687).jpg) |
| 8 | `wikimedia` | Thomas Halfmann | `CC BY-SA 2.0` | `0` / `2` / `25` / `253` | `88` | [Source](https://commons.wikimedia.org/wiki/File:Johnny_Guitar_Watson-1996.jpg) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Crisp, gritty tabular low-light punch — tighter, sharper RMS 18 grain (Z5 RMS 13.48/255) than Delta 3200, subtly lifted charcoal floor (`y@0=6.5`), and zero highlight clip (`0.00%` on Studio High-DR).
- **Best subjects on GR IV Monochrome:** Night street photography, live music/jazz venues, dimly lit transit and interiors at ISO 3200-16000.
- **Contrast vs family peers:** Tighter grain and crisper midtone snap than Ilford Delta 3200; far more shadow retention and highlight safety than Tri-X 400 Pushed +2.
