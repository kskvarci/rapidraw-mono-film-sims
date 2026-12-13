# 19. Agfa APX 100

**Preset file:** [`presets/19-agfa-apx-100.json`](../../presets/19-agfa-apx-100.json)
**RapidRAW Folder:** `B&W — 1. Wide Latitude & Smooth`  |  **Family:** German & Specialty Classics  |  **Era:** 1989-2005 (original Leverkusen Agfapan APX 100)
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
| **Measured Simulation Z5 Grain** | `6.28 / 255` RMS, `4.32 px/cycle` at 6224 px |
| **RapidRAW Micro-Contrast & Glow** | Clarity `5` · Structure `9` · Glow `2` |
| **RapidRAW Grain Parameters** | Amount `25` · Size `36` · Roughness `46` |
| **Highlight Shoulder Slopes (`x >= 166`)** | `[1.157, 1.14, 0.709, 0.553]` (strictly concave-down) |
| **Real 35mm Reference Corpus** | **4 independent scans** from **4 unique photographers** (flickr: 4) |

---

## 2. Historical Context & Emulsion Physics

The original Leverkusen-coated Agfa APX 100 (distinct from later Kentmere-coated rebadges) was Europe's beloved 100-speed portrait, fashion, and travel film — famed for its classic tonal richness when paired with Rodinal 1+25 or Refinal. Exact PDF vector extraction from Agfa Technical Data Sheet F-PF-E3 (p. 6) reveals a noticeably more open, forgiving shadow toe than APX 25 (`p25=12` vs `6`), a smooth, authoritative midtone curve (`gamma = 0.71`), luminous Zone VIII highlights, and crisp classic cubic grain (RMS 9.0, 50/150 lpmm) with palpable silver texture.

---

## 3. Sensitometry & Post-AgX Transfer Curve

The tone curve is derived by cascading the digitized manufacturer D–log H negative curve through the darkroom print model (`Agfa Multicontrast Classic fiber Grade 2.15 (Q = 1.06)`), applying relative-colorimetric ICC Black-Point Compensation so paper `D-max` maps cleanly to deep display blacks, and inverting against RapidRAW v1.7.2's darktable-AgX tone mapper with strictly unimodal S-curve slope continuity.

![Agfa APX 100 Transfer Curve](../../renders/films/19-agfa-apx-100/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `  0.0` | `  2.0` | ` +2.0` |
| ` 12.0` | `  7.6` | ` -4.4` |
| ` 26.0` | ` 14.2` | `-11.8` |
| ` 46.0` | ` 28.2` | `-17.8` |
| ` 72.0` | ` 54.1` | `-17.9` |
| `102.0` | ` 88.9` | `-13.1` |
| `134.0` | `126.1` | ` -7.9` |
| `166.0` | `172.2` | ` +6.2` |
| `194.0` | `204.6` | `+10.6` |
| `214.0` | `227.4` | `+13.4` |
| `236.0` | `243.0` | ` +7.0` |
| `255.0` | `253.5` | ` -1.5` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through **RapidRAW v1.7.2's headless Vulkan GPU pipeline** (`baselineExposure: true`, matching the interactive GUI) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800), honoring each frame's native `BlackLevel`, `WhiteLevel`, and `BaselineExposure`. Values in parentheses show **Default RapidRAW v1.7.2 AgX** baseline for direct comparison.

![Agfa APX 100 6-Scene Lighting Contact Sheet](../../renders/films/19-agfa-apx-100/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | `5` (`5`) | `12` (`21`) | `47` (`66`) | `238` (`226`) | `111` (`110`) | `0.03%` |
| Harsh Desert Sun (ISO 160) | `8` (`13`) | `20` (`35`) | `42` (`60`) | `151` (`150`) | `56` (`56`) | `0.00%` |
| River & Rock (ISO 160) | `6` (`9`) | `14` (`26`) | `56` (`72`) | `177` (`166`) | `126` (`118`) | `0.00%` |
| Architectural Louvers (ISO 320) | `2` (`1`) | `4` (`5`) | `17` (`30`) | `196` (`182`) | `91` (`102`) | `0.00%` |
| Studio High-DR (ISO 500) | `4` (`4`) | `12` (`21`) | `46` (`65`) | `252` (`252`) | `119` (`116`) | `0.49%` |
| Subway Platform (ISO 1250) | `4` (`5`) | `10` (`16`) | `18` (`32`) | `233` (`220`) | `28` (`40`) | `0.16%` |
| Night Neon Puddle (ISO 12800) | `2` (`0`) | `2` (`1`) | `5` (`6`) | `252` (`252`) | `10` (`21`) | `0.25%` |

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

- **Signature look:** Classic European medium-speed poise — open expressive shadows (`p25=12`), balanced sculptural midtones, luminous highlights, and crisp RMS 9 cubic grain (Z5 RMS 6.32/255).
- **Best subjects on GR IV Monochrome:** Natural-light portraits, European street and travel photography, daylight landscapes.
- **Contrast vs family peers:** More open shadows and gentler contrast than Agfa APX 25; slightly crisper edge bite than Ilford FP4+ 125; warmer, more organic grain than Kodak T-Max 100.
