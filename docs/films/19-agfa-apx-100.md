# 19. Agfa APX 100

**Preset file:** [`presets/19-agfa-apx-100.json`](../../presets/19-agfa-apx-100.json)
**Family:** German & Specialty Classics  |  **Era:** 1989-2005 (original Leverkusen Agfapan APX 100)
**Family peers:** [Agfa APX 25](./18-agfa-apx-25.md), [Ilford FP4 Plus 125](./04-ilford-fp4-plus-125.md), [Kodak Plus-X Pan 125](./07-kodak-plus-x-125.md)

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Agfa Technical Data Sheet F-PF-E3 (p. 6 vector curve) |
| **Emulsion / Grain Architecture** | Classic Leverkusen medium-speed cubic silver halide |
| **Reference Chemistry** | Agfa Refinal / Rodinal 1+25 (6 min @ 20 C, gamma = 0.71) |
| **Darkroom Print Model** | Agfa Multicontrast Classic fiber Grade 2.15 (Q = 1.06) |
| **Datasheet RMS Granularity** | `9` (48 um diffuse aperture) |
| **Datasheet Resolving Power** | `50 / 150 lines/mm` |
| **Measured Simulation Z5 Grain** | `6.28 / 255` RMS, `4.35 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `5` · Structure `9` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `25` · Size `36` · Roughness `46` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.311, 0.815, 0.268, 0.089]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **4 independent scans** from **4 unique photographers** (flickr: 4) |

---

## 2. Historical Context & Emulsion Physics

The original Leverkusen-coated Agfa APX 100 (distinct from later Kentmere-coated rebadges) was Europe's beloved 100-speed portrait, fashion, and travel film — famed for its classic tonal richness when paired with Rodinal 1+25 or Refinal. Exact PDF vector extraction from Agfa Technical Data Sheet F-PF-E3 (p. 6) reveals a noticeably more open, forgiving shadow toe than APX 25 (`p25=13` vs `9`), a smooth, authoritative midtone curve (`gamma = 0.71`), luminous Zone VIII highlights, and crisp classic cubic grain (RMS 9.0, 50/150 lpmm) with palpable silver texture.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Agfa Multicontrast Classic fiber Grade 2.15 (Q = 1.06)`), applying ICC Black Point Compensation (paper `D-max = 2.05` -> display `0.008–0.045`), and inverting against RapidRAW v1.7.0's AgX tone mapper with the Ricoh GR IV Monochrome sensor baseline (`-0.5115 EV`).

![Agfa APX 100 Transfer Curve](../../renders/films/19-agfa-apx-100/01-transfer-curve.png)

### RapidRAW v1.7.0 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  3.5` | ` +3.5` |
| ` 12.0` | `  9.1` | ` -2.9` |
| ` 26.0` | ` 17.4` | ` -8.6` |
| ` 46.0` | ` 32.7` | `-13.3` |
| ` 72.0` | ` 55.0` | `-17.0` |
| `102.0` | ` 90.1` | `-11.9` |
| `134.0` | `138.4` | ` +4.4` |
| `166.0` | `192.9` | `+26.9` |
| `194.0` | `229.6` | `+35.6` |
| `214.0` | `245.9` | `+31.9` |
| `236.0` | `251.8` | `+15.8` |
| `255.0` | `253.5` | ` -1.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated via the exact RapidRAW v1.7.0 GPU shader simulation (`scripts/rapidraw_sim.py`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW AgX** baseline for direct comparison.

![Agfa APX 100 6-Scene Lighting Contact Sheet](../../renders/films/19-agfa-apx-100/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `5` (`3`) | `13` (`19`) | `56` (`73`) | `249` (`221`) | `119` (`110`) | `0.36%` |
| Harsh Desert Sun (ISO 160) | `8` (`11`) | `26` (`38`) | `50` (`67`) | `160` (`146`) | `56` (`58`) | `0.00%` |
| River & Rock (ISO 160) | `7` (`7`) | `18` (`26`) | `63` (`79`) | `185` (`160`) | `131` (`114`) | `0.00%` |
| Architectural Louvers (ISO 320) | `3` (`0`) | `5` (`3`) | `22` (`33`) | `207` (`174`) | `98` (`108`) | `0.00%` |
| Studio High-DR (ISO 500) | `5` (`2`) | `13` (`20`) | `57` (`73`) | `254` (`255`) | `127` (`114`) | `5.22%` |
| Subway Platform (ISO 1250) | `5` (`3`) | `11` (`15`) | `24` (`35`) | `246` (`214`) | `34` (`46`) | `0.56%` |
| Night Neon Puddle (ISO 12800) | `3` (`0`) | `4` (`0`) | `5` (`4`) | `253` (`247`) | `10` (`20`) | `1.41%` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6224px Grain Proof

To eliminate single-photographer or single-scanner bias, this preset is cross-checked against **4 real 35mm negative scans** shot and scanned by **4 independent photographers** across Flickr and Wikimedia Commons (enforcing a strict maximum of one scan per photographer). The bottom row shows native 1:1 100% pixel crops from our 6224×4160 GR IV Monochrome simulation.

![Agfa APX 100 Real 35mm Scans and 100% Native Crops](../../renders/films/19-agfa-apx-100/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1 | `flickr` | 46344429@N02 | `Flickr public feed (reference only)` | `10` / `83` / `174` / `255` | `127` | [Source](https://www.flickr.com/photos/bokey_shutter/55526158288/) |
| 2 | `flickr` | 199836353@N02 | `Flickr public feed (reference only)` | `16` / `39` / `70` / `237` | `171` | [Source](https://www.flickr.com/photos/199836353@N02/55479345383/) |
| 3 | `flickr` | 204624423@N05 | `Flickr public feed (reference only)` | `3` / `29` / `97` / `251` | `135` | [Source](https://www.flickr.com/photos/204624423@N05/55431720927/) |
| 4 | `flickr` | 205119945@N05 | `Flickr public feed (reference only)` | `21` / `47` / `113` / `253` | `166` | [Source](https://www.flickr.com/photos/kameraostalgie/55658787538/) |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Classic European medium-speed poise — open expressive shadows (`p25=13`), balanced sculptural midtones, luminous highlights, and crisp RMS 9 cubic grain (Z5 RMS 6.28/255).
- **Best subjects on GR IV Monochrome:** Natural-light portraits, European street and travel photography, daylight landscapes.
- **Contrast vs family peers:** More open shadows and gentler contrast than Agfa APX 25; slightly crisper edge bite than Ilford FP4+ 125; warmer, more organic grain than Kodak T-Max 100.
