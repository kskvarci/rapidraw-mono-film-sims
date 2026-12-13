# NN. <Film Stock Name>

**Preset file:** [`presets/NN-slug.json`](../../presets/NN-slug.json)
**RapidRAW Folder:** `B&W — X. <Folder Name>`  |  **Family:** <Emulsion Family>  |  **Era:** <Era>
**Family peers:** <Links to 3 peer dossiers>

---

## 1. Quick-Reference Specification

| Property | Value |
|---|---|
| **Official Datasheet** | Manufacturer publication code & revision |
| **Emulsion / Grain Architecture** | Polydisperse cubic / Tabular T-Grain / Core-Shell / Chromogenic / Microfilm |
| **Reference Chemistry** | Standard developer, dilution, temperature, time, and CI / gamma |
| **Darkroom Print Model** | Paper grade, enlarger Callier Q factor (or direct-positive slide transmittance) |
| **Datasheet RMS Granularity** | Published diffuse RMS (48 µm aperture, net D = 1.0) |
| **Datasheet Resolving Power** | Low / High contrast lines/mm (TOC 1.6:1 / 1000:1) |
| **Measured Simulation Z5 Grain** | GPU-measured Zone V RMS (`/255`) and 2D FFT scale (`px/cycle` at 6K) |
| **RapidRAW Micro-Contrast & Glow** | Clarity · Structure · Glow |
| **RapidRAW Grain Parameters** | Amount · Size · Roughness |
| **Highlight Shoulder Slopes (`x >= 166`)** | 4 segment slopes (strictly concave-down) |
| **Real 35mm Reference Corpus** | Independent scans & unique photographers across Flickr and Wikimedia Commons |

---

## 2. Historical Context & Emulsion Physics

Concise scientific summary of why this stock mattered, its silver-halide crystal architecture, D–log H curve geometry, Callier scattering, and darkroom print behavior.

---

## 3. Sensitometry & Post-AgX Transfer Curve

Derivation through the Jones-diagram paper model with ICC Black-Point Compensation and analytical inversion against RapidRAW v1.7.2's darktable-AgX tone mapper (`toneMapper: "agx"`).

![Transfer Curve](../../renders/films/NN-slug/01-transfer-curve.png)

### RapidRAW v1.7.2 Luma Curve Knots (Fritsch-Carlson Hermite)

| Input `x` (Post-AgX sRGB) | Output `y` (Film sRGB) | Delta (`y - x`) |
|---:|---:|---:|
| `0.0` .. `255.0` | `...` | `...` |

---

## 4. Empirical Multi-Lighting Validation (Ricoh GR IV Monochrome)

Evaluated directly through RapidRAW v1.7.2's headless Vulkan GPU pipeline (`baselineExposure: true`) across 7 diverse-lighting DPReview Ricoh GR IV Monochrome 14-bit LinearRaw DNGs (ISO 160 to ISO 12,800) vs Default RapidRAW v1.7.2 AgX baseline.

![6-Scene Lighting Contact Sheet](../../renders/films/NN-slug/02-lighting-contact-sheet.png)

| DPReview GR IV Monochrome Scene | `p5` (AgX) | `p25` (AgX) | `p50` (AgX) | `p99` (AgX) | `IQR` (AgX) | Clip White `>=253` |
|---|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) .. Night Neon Puddle (ISO 12800) | `...` | `...` | `...` | `...` | `...` | `...` |

---

## 5. Multi-Source Real 35mm Reference Scans & 100% Native 6K Grain Proof

Cross-checked against independent real 35mm negative/slide scans (strictly max 1 scan per photographer per stock) alongside 1:1 native 100% pixel crops from our GR IV Monochrome GPU exports.

![Real 35mm Scans and 100% Native Crops](../../renders/films/NN-slug/03-grain-and-detail-100pct.png)

| # | Platform | Photographer / Attribution | License | Real Scan `p5 / p25 / p50 / p99` | `IQR` | Provenance |
|---:|---|---|---|---|---:|---|
| 1..N | `flickr` / `wikimedia` | Author | License | `...` | `...` | Source URL |

---

## 6. Field Notes for Ricoh GR IV Monochrome

- **Signature look:** Concise tonal, shadow, highlight, and grain character summary.
- **Best subjects on GR IV Monochrome:** Practical shooting guidance and optical filter notes.
- **Contrast vs family peers:** Relative positioning within the 27-film collection.
