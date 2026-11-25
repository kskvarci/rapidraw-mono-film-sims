# Film #NN — <Manufacturer> <Film Name> (<Code>)

| Field | Value |
|---|---|
| **Preset ID / File** | `presets/NN-slug.json` |
| **Emulsion Era & Type** | e.g., 1954–present · Polydisperse cubic silver bromo-iodide (or Tabular T-grain / C-41 chromogenic) |
| **Box ISO / Modeled Rating** | ISO XXX (Standard development: e.g., D-76 1:0, 20 °C, CI = 0.XX) |
| **Published Diffuse RMS Granularity** | RMS XX (48 µm aperture, net D = 1.0) |
| **Published Resolving Power / MTF** | XXX l/mm (1000:1) · MTF50 ≈ XX cy/mm · Adjacency overshoot +X% |
| **Darkroom Print Model** | Kodak Polymax Fine Art Grade X.X · Callier Q = X.XX · Enlarger flare = 0.00X |
| **Calibration Target** | Ricoh GR IV Monochrome (14-bit LinearRaw DNG) · RapidRAW v1.7.0 (`agx`) |

---

## 1. Historical Context & Visual Identity

Concise 1–2 paragraph summary of why this stock mattered in 1960s–2000s photography and what defines its unmistakable look in prints and scans.

---

## 2. Emulsion Physics & Sensitometry

- **Grain crystal architecture & D–log H shape:** Base + fog, $H_m$, toe geometry, straight-line gamma ($\gamma$ / CI), and highlight shoulder compression.
- **Optical & chemical behavior:** Callier scattering ($Q$), Eberhard chemical adjacency / MTF curve, and antihalation / turbidity characteristics.
- **Jones-diagram paper cascade:** Why this paper grade and enlarger illumination match authentic darkroom prints of this emulsion.

![Transfer Curve](../../renders/films/NN-slug/01-transfer-curve.png)

---

## 3. Multi-Source Real 35mm Negative Scan Reference Corpus

Every film is benchmarked against independent real-world 35mm scans from **multiple photographers, cameras, and archives** (full URLs and hashes in `samples/MANIFEST.md`):

| Sample | Photographer / Source | Platform / Archive | Camera / Dev / Scanner (if stated) | Tonal Metrics (`p1 / p5 / p25 / p50 / p75 / p99`, `IQR`) | Grain (`RMS`, `Px/Cyc@6K`, `Clump`) |
|---|---|---|---|---|---|
| ... | ... | ... | ... | ... | ... |

**Cross-source consensus findings:** What remained invariant across independent photographers and scanners, and what outliers (e.g., denoised scans or extreme darkroom dodging) were excluded from grain calibration.

---

## 4. RapidRAW v1.7.0 Calibration & Parameter Mapping

### Exact Tone Transfer Table (GR IV Monochrome, `BaselineExposure = -0.51 EV`, `Exposure = 0`)

| Scene EV | Zone | Default AgX | This Preset | Delta | Visual Role |
|---:|:---:|---:|---:|---:|---|
| -5.0 EV | Z0 | ... | ... | ... | ... |
| ... | ... | ... | ... | ... | ... |

### RapidRAW Preset Parameters

| Parameter | Value | Physical Mechanism Emulated |
|---|---:|---|
| `toneMapper` | `"agx"` | Scene-referred log base |
| `monochromeEnabled` | `true` | Pure monochrome luminance & glow neutralization |
| `curves.luma` | 12-point spline | Exact Jones-diagram cascade (shoulder slopes strictly decreasing) |
| `clarity` / `structure` / `sharpness` | `...` | Macro-contrast / MTF adjacency / zero halo sharpening |
| `glowAmount` | `...` | Emulsion turbidity & specular bloom |
| `grainAmount` / `grainSize` / `grainRoughness` | `...` | Calibrated diffused-print 35mm granularity (`Z5 RMS`, `Px/Cyc@6K`, `Clump`) |

---

## 5. Multi-Lighting GR IV Monochrome Validation & 100% Grain Audit

Tested across 7 real Ricoh GR IV Monochrome DNGs spanning ISO 160 to ISO 12,800:

| Scene (ISO) | `p1` | `p5` | `p25` | `p50` | `p75` | `p99` | `IQR` | Clip `hi%` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Portrait / Window (ISO 320) | ... | ... | ... | ... | ... | ... | ... | ... |
| Desert Sun (ISO 160) | ... | ... | ... | ... | ... | ... | ... | ... |
| River Landscape (ISO 160) | ... | ... | ... | ... | ... | ... | ... | ... |
| Street Clouds (ISO 320) | ... | ... | ... | ... | ... | ... | ... | ... |
| Studio High-DR (ISO 500) | ... | ... | ... | ... | ... | ... | ... | ... |
| Subway Platform (ISO 1250) | ... | ... | ... | ... | ... | ... | ... | ... |
| Night Neon Puddle (ISO 12800) | ... | ... | ... | ... | ... | ... | ... | ... |

![Multi-Lighting Contact Sheet](../../renders/films/NN-slug/02-lighting-contact-sheet.png)

![100% Native Pixel Grain & Detail Comparison](../../renders/films/NN-slug/03-grain-and-detail-100pct.png)

---

## 6. Primary References

- Official manufacturer technical datasheet (publication code, revision, date).
- Digitized sensitometry sources & multi-source real scan citations (see `samples/MANIFEST.md`).
