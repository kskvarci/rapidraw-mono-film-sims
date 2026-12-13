# Methodology — Physically Grounded B&W Film Simulations for RapidRAW

This document specifies the sensitometric, optical, and software methodology behind every preset in this repository (**27 B&W film stocks** — 22 classic emulsions + 5 subtle-clean Japanese street & hard-print high-contrast stocks — plus **6 stackable OKLab darkroom paper toners**). Every curve, micro-contrast parameter, grain recipe, and darkroom toner setting is traceable to:

1. **Primary manufacturer datasheets** (characteristic $D\text{–}\log H$ curves, MTF curves, and diffuse RMS granularity from Kodak, HARMAN/Ilford, Fujifilm, Agfa-Gevaert, and Foma Bohemia — 19 digitized primary curves in `data/datasheets/`).
2. **Exact reverse-engineering of RapidRAW v1.7.2's GPU pipeline** (`shader.wgsl`, `agx.wgsl` darktable-AgX sigmoid, `uniforms.rs`, `baseline_exposure.rs`, `raw_processing.rs`, and `PresetsPanel.tsx`).
3. **Physical camera characterization of the Ricoh GR IV Monochrome** (14-bit Bayerless `LinearRaw` DNG across ISO 160–25,600).
4. **6-axis ISO/ANSI B&W optical & perceptual benchmarking** (`scripts/benchmark_6axis.py`: synthetic 21-stop Kodak Q-14 step-wedge sensitometry, Zone-stratified grain RMS & 2D Wiener PSD, ISO 12233 slanted-edge MTF50 + halo overshoot, and 1:1 6K visual proof audits).
5. **Multi-source real 35mm film negative and slide scans** across independent photographers, cameras, developers, and scanners (`samples/MANIFEST.md`).
6. **Seven-lighting-condition verification** on real Ricoh GR IV Monochrome DNGs spanning portrait, harsh desert sun, wide landscape, bright cumulus street, blown-window studio high-DR, low-key subway, dusk ISO 16,000, and night neon ISO 12,800.

---

## 1. Why True Monochrome Sensors Need a Different Film Simulation Pipeline

A Bayerless monochrome camera such as the **Ricoh GR IV Monochrome** (`PhotometricInterpretation = 34892 LinearRaw`, `SamplesPerPixel = 1`, `6224×4160` active pixels, 14-bit) records panchromatic luminance directly ($R = G = B$). Because no color filter array exists:

- Color-channel B&W mixers (`monochromeMix`, `monochromeFilterHue/Strength`) have **zero effect** on a true monochrome DNG (optical glass contrast filters such as Yellow #8, Orange #21, or Red #25 must be mounted on the lens).
- Authentic differentiation between B&W emulsions therefore lives in **five physical axes**:
  1. **Tone reproduction (Jones-diagram cascade):** Film negative toe shape, straight-line gamma ($\gamma$), and highlight shoulder cascaded through darkroom enlarger optics and silver-gelatin printing paper.
  2. **Callier scattering ($Q$ factor):** Metallic silver grains scatter collimated enlarger light ($Q \approx 1.06\text{–}1.18$), boosting midtone-to-highlight printing contrast; chromogenic dye clouds (XP2 Super) do not scatter ($Q = 1.00$).
  3. **Acutance & MTF profile:** Chemical adjacency effects (Eberhard overshoot around 8–15 cy/mm on classic cubic emulsions) vs ultra-flat high-frequency resolution on tabular T-grain / micro-crystal emulsions.
  4. **Granularity structure:** Grain RMS amplitude, spatial particle scale (pixels per cycle at 6224 px 35mm frame width), and multi-scale clumping (gritty polydisperse cubic clusters vs uniform salt-and-pepper vs smooth C-41 dye clouds).
  5. **Optical emulsion turbidity & halation:** Subtle specular highlight bloom (`glowAmount`), neutralized to pure monochrome by RapidRAW's post-glow `monochromeEnabled: true` stage.

---

## 2. Ricoh GR IV Monochrome Sensor Behavior (ISO 160–25,600)

EXIF characterization across the 18 real GR IV Monochrome DNGs in `samples/MANIFEST.md` revealed ISO-dependent raw pedestal/ceiling levels and `BaselineExposure` shifts:

| ISO Band | `BlackLevel` | `WhiteLevel` | Typical `BaselineExposure` | Notes |
|---|---:|---:|---:|---|
| ISO 160 | 64 | 16317 | `-0.506 EV` | Highlight-protected extended base ISO |
| ISO 320 | 64 | 16317 | `+0.494 EV` | Standard native gain (+1.00 EV baseline shift vs ISO 160) |
| ISO 400–500 | 128 | 16253–16255 | `+0.488 EV` (`-0.511 EV` w/ Highlight Correction) | Mid-low gain |
| ISO 1000–1250 | 256 | 16124 | `+0.477 EV` | Mid gain |
| ISO 3200–5000 | 1024 | 15355 | `+0.406 EV` | High gain |
| ISO 12800–25600 | 1024 | 14320–14327 | `+0.306 EV` | Extended high ISO |

RapidRAW v1.7.2 applies the DNG `BaselineExposure` tag automatically in its interactive GUI (`baselineExposure: true`), anchoring 18% middle gray consistently from ISO 160 (`-0.506 EV`) through ISO 12,800 (`+0.306 EV`) before tone mapping. Headless CLI exports pass `"baselineExposure": true` transiently in the export runner (never stored inside saved presets) so every rendered proof image and metric matches the interactive RapidRAW GUI pixel-for-pixel. Because **every preset leaves `exposure`, `contrast`, `highlights`, `shadows`, `whites`, and `blacks` at `0`** and encodes its entire sensitometric transfer in the scene-independent post-AgX `curves.luma` spline calibrated directly against RapidRAW v1.7.2's darktable-AgX output:

- Identical tonal behavior holds across ISO 160 through ISO 25,600.
- Identical behavior holds across high-key, low-key, and normal scenes (avoiding RapidRAW's scene-adaptive `contrast` pivot).
- The photographer keeps full freedom to adjust frame exposure, cropping, lens correction, and local masks without fighting the preset.

---

## 3. Direct Headless GPU Execution & RapidRAW v1.7.2 Pipeline Order (`shader.wgsl`)

All **86 proof images** (`81` per-film + `5` master overview sheets), **1:1 native 6K pixel crops** (`6192×4128` DNG `DefaultCropSize` output from the `6224×4160` active sensor), **Zone V grain RMS / 2D FFT scale measurements**, **OKLab darkroom toning swatches**, and **all telemetry in `data/validation_metrics.json`** are exported **directly through the real installed RapidRAW v1.7.2 Vulkan GPU binary** using its headless CLI:

```bash
rapidraw export <dng_batch_dir> --output <out_dir> --format tiff --tiff-bit-depth 8 --adjustments <preset_adjustments.json>
```

Our Python/NumPy port (`scripts/rapidraw_sim.py`, selectable via `--engine sim` for machines without RapidRAW installed) reproduces RapidRAW v1.7.2's exact WGSL shader order and darktable-AgX sigmoid (`MIN_EV = -10.0`, `MAX_EV = 6.5`, `MIDGREY = 0.18`, `SLOPE = 2.4`, `TOE_POWER = 1.5`, `SHOULDER_POWER = 1.5`, `GAMMA = 2.2`, yielding neutral middle gray `~132/255` sRGB vs v1.7.0's `~105/255`) and is automatically cross-checked against the real GPU binary:

1. **Sharpening & automatic `grain_softness`** — Adding grain triggers `grain_softness = min(grain_amount * 3.75, 1.0) * min(grain_size_u, 1.0) * 0.75`, gently softening sub-pixel digital crispness to mirror emulsion optical turbidity.
2. **Local contrast (`clarity` /125, `structure` /125)** — Guided-filter log2 fine and broad detail layers; models Eberhard chemical adjacency and semi-condenser micro-contrast without unsharp-mask edge halos (`sharpness = 0` on all presets, verified `< 0.3%` ISO 12233 edge overshoot).
3. **Linear exposure + DNG `BaselineExposure`** — Scene-referred scaling (`baselineExposure: true` in GUI and headless GPU verification).
4. **Highlight bloom (`glowAmount` /100)** — Emulates emulsion scatter/halation; neutralized immediately downstream by `monochromeEnabled: true`.
5. **AgX Display Transform (`toneMapper: "agx"`)** — RapidRAW v1.7.2 darktable-AgX piecewise rational sigmoid (`MIN_EV = -10.0`, `MAX_EV = 6.5`, `SLOPE = 2.4`, `TOE/SHOULDER_POWER = 1.5`, `GAMMA = 2.2`).
6. **Sensitometric Tone Curve (`curves.luma` & `pointCurves.luma`)** — 12-point Fritsch–Carlson monotonic cubic Hermite spline mapping AgX display output `[0, 255]` to the target Jones-diagram print sRGB value.
7. **Procedural Film Grain (`film_grain`)** — Two-octave multi-scale cell + clump noise scaled by `min(width, height) / 1080.0` (`3.8519×` on GR IV Monochrome) and applied through RapidRAW's logit-normal luminance envelope:
   $$L' = \frac{L}{L + (1 - L)\exp(-g \cdot a)}$$
   where $a = \text{grainAmount}/250$, $\text{grainSize}_u = 0.243 \cdot 2^{\text{grainSize}/60}$, and $\text{grainRoughness}/100$ controls coarse octave mixing and $4\times$ spatial clumping.
8. **Perceptual OKLab Darkroom Paper Toning (`monochromeToning`)** — Applied at the output of the monochrome stage in OKLab perceptual space:
   - Splits smooth shadow/highlight weights around the `balance` pivot ($b \in [-100, +100]$ mapped to $0.5 - 0.35 \cdot b/100$),
   - Converts `shadowHue`/`highlightHue` ($[0^\circ, 360^\circ]$) and `shadowSaturation`/`highlightSaturation` ($[0, 100]$ scaled by $0.0018$) into OKLab $(a, b)$ chroma vectors modulated by $4 L (1 - L)$ so pure paper-white highlights ($L \to 1$) and pure $D_{\max}$ blacks ($L \to 0$) stay cleanly anchored without clipping artifacts.

---

## 4. Jones-Diagram & Direct-Positive Reversal Modeling (`scripts/film_physics.py`)

### 4.1 Negative-to-Paper Jones Cascade (26 Negative Stocks)

A negative film is never viewed directly; its aesthetic is the **four-quadrant Jones cascade**:

$$\text{Scene EV} \xrightarrow{\text{camera flare}} \log_{10} H_{\text{film}} \xrightarrow{\text{Film } D\text{–}\log H} D_{\text{neg}} \xrightarrow{\text{Callier } Q} D_{\text{eff}} \xrightarrow{\text{enlarger flare}} \log_{10} H_{\text{paper}} \xrightarrow{\text{Paper } D\text{–}\log H} D_{\text{print}} \xrightarrow{\text{ICC BPC + glare}} \text{sRGB}$$

- **ISO Speed Anchoring (ISO 6:1993):** Every film curve is anchored at its exact speed point $H_m$ ($D_{\min} + 0.10$), placing 18% middle gray (Zone V) at $\log_{10} H_m + 1.007$ (+3.345 stops above $H_m$) unless a stock is explicitly modeled as pushed/pulled (e.g., Tri-X Pushed +2 at EI 1600 shifts Zone V down by 2 stops relative to $H_m$ with extended development gamma).
- **Silver-Gelatin Paper Cascade & ICC Black-Point Compensation:** Uses vectorized **Kodak Polymax Fine Art fiber-base** Grades 2 through 4.75 (extending smoothly to hard Japanese Oriental Seagull / Multigrade Grade 3.25–4.75 prints for stocks `23–27`) with relative-colorimetric **ICC Black-Point Compensation** so paper $D_{\max}$ maps cleanly into obsidian display blacks without leaving a flat charcoal shadow shelf.

### 4.2 Direct-Positive B&W Reversal Transmittance (Agfa Scala 200x)

Unlike silver-gelatin negatives, **Agfa Scala 200x** is a true **direct-positive B&W reversal transparency film** whose characteristic curve descends with exposure ($D_{\max} \approx 3.01$ in deep shadows down to clear-base $D_{\min} \approx 0.067$ in specular highlights, $\gamma \approx -2.30$). It bypasses the enlarger/paper cascade completely and maps scene exposure directly to projected/backlit slide transmittance:

$$T_{\text{slide}}(\text{EV}) = 10^{-(D_{\text{slide}}(\text{EV}) - D_{\min})} \xrightarrow{\text{projection flare}} \text{sRGB}$$

This preserves Scala 200x's unmistakable slide-film physics: crisp specular highlights, jet-black $D_{\max}$ shadows (`p25` near black on low-key scenes), high midtone micro-contrast, and narrow exposure latitude compared to negative emulsions.

### 4.3 Unimodal S-Curve AgX Inverse Solver

For each scene stop $\text{EV} \in [-5.5, +3.5]$, we compute both $x = \text{AgX}_{\text{v1.7.2}}(\text{EV})$ and $y = \text{Target}(\text{EV})$, then solve 12 control points $(x_i, y_i)$ on $[0, 255]$ via SLSQP constrained so that:
- Segment slopes are **strictly unimodal** (convex-up toe $m_0 \le m_1 \le \dots \le m_p$, concave-down shoulder $m_p \ge \dots \ge m_{10}$), completely eliminating midtone inflection wiggles from sparse PDF digitization knots while preserving sub-2/255 RMS fidelity to the physical Jones target.

---

## 5. Two-Stage Stackable Darkroom Architecture (`style` + `tool`)

In traditional darkroom practice, **film selection** and **paper/chemical toning** are orthogonal choices. RapidRAW v1.7.2 natively distinguishes `presetType: "style"` (full look replacement) from `presetType: "tool"` (partial overlay via shallow object spread `{ ...adjustments, ...preset.adjustments }`):

- **Five shooting-intent film folders (`B&W — 1.` through `B&W — 5.`, `27` presets total, `presetType: "style"`):** Ordered from softest/widest latitude (`1. Wide Latitude & Smooth`, `2. Modern Clean & Fine Grain`, `3. Classic Punch & Street`, `4. High-Speed, Pushed & Gritty`) to boldest (`5. High-Contrast Japanese Hard Print`, stocks `23–27`). Each encodes the complete emulsion signature (AgX luma curve, clarity/structure, halation glow, 35mm grain) and resets `monochromeToning` to neutral silver (`0/0/0/0/0`) so switching emulsions never inherits a stale tint.
- **`B&W — 6. Darkroom Toning (Stackable)` folder (`6` presets, `presetType: "tool"`):** Contains **exclusively** `monochromeEnabled` and `monochromeToning` (verified by automated gate). Applying any toner stacks cleanly onto whichever of the 27 films is active — giving **27 × 6 = 162 authentic film + darkroom-paper combinations** — while RapidRAW's Preset Intensity slider (`0–100%`) linearly dials chemical dilution. See [`docs/darkroom-toning.md`](docs/darkroom-toning.md).

---

## 6. Multi-Source Real 35mm Film Scan Verification Protocol

Datasheets alone cannot catch paper-grade mismatches, scanning/print conventions, or procedural grain scaling errors. Every film stock in this repository is cross-checked against **real 35mm negative/slide scans from multiple independent sources** (independent photographers, cameras, labs/developers, and scanners — never relying on a single photographer or a single archive):

1. **Tonal Distribution Benchmarking:** For each real scan we compute percentiles (`p1`, `p5`, `p25`, `p50`, `p75`, `p95`, `p99`), interquartile range (`IQR = p75 - p25`), and black/white clipping ratios to verify shadow toe openness, midtone contrast ordering, and highlight shoulder ceiling across peer stocks.
2. **Spatial Grain & RMS Granularity Benchmarking:** On verified un-denoised high-resolution scans (typically 2400–5600 px), uniform sky/wall patches are resampled to **6224 px frame width** (exact Ricoh GR IV Monochrome 35mm-equivalent pixel scale) and measured via:
   - High-pass **RMS granularity** ($\sigma$ in 0–255 sRGB after removing $\sigma = 6\text{ px}$ illumination gradients).
   - 2D FFT radial power-spectrum centroid **particle scale** (`Px/Cyc@6K`, pixels per cycle at 6224 px width).
   - Low-to-high spatial frequency **clumping ratio** (`ClumpLo/Hi`, energy in $8\text{–}32$ cycles vs $32\text{–}96$ cycles).
3. **Diffused Darkroom Print Normalization (Callier Correction):** Collimated 4000-dpi optical film scanners (e.g., Nikon Coolscan) exaggerate grain amplitude by $\sim 1.3\text{–}1.5\times$ compared to diffused darkroom prints and Frontier/Noritsu lab scans. Every preset targets **~70–75% of raw 4000-dpi optical scan RMS** at the **exact measured 35mm particle scale (`Px/Cyc@6K`)** and **clumping signature** of the emulsion.

---

## 7. Standardized Validation Artifacts & Hard Automated Gates

Every film preset and darkroom toner must pass **all five automated gates** in `scripts/build_presets.py` before installation:

1. **Strict Monotonicity:** Dense 1024-sample Fritsch–Carlson Hermite evaluation must have $\Delta y \ge 0$ everywhere on $[0, 255]$ (zero solarization or tonal inversions).
2. **Strictly Concave-Down Highlight Shoulder:** Segment slopes for $x \ge 166$ must be strictly decreasing ($\Delta m \le 0$), guaranteeing smooth filmic highlight compression without kinks.
3. **Exact RapidRAW v1.7.2 Film Schema Integrity:** `presetType == "style"`, `curves.luma == pointCurves.luma`, `toneMapper == "agx"`, `monochromeEnabled == true`, neutral default `monochromeToning`, and user `exposure`/geometry/mask keys excluded so switching stocks never destroys per-frame edits.
4. **Strict Stackable Toner Isolation:** Every `B&W — 6. Darkroom Toning (Stackable)` preset must have `presetType == "tool"` and contain **only** `{monochromeEnabled, monochromeToning}` in its `adjustments` payload — never touching curves, grain, clarity, or tone mapper.
5. **Standardized Proof Artifacts (`86` total rendered PNGs):**
   - `renders/films/<NN>-<slug>/01-transfer-curve.png` — Scene EV $\to$ Display sRGB curve vs Default AgX and peer stocks.
   - `renders/films/<NN>-<slug>/02-lighting-contact-sheet.png` — 6 real GR IV Monochrome lighting scenes (Portrait/Window ISO 320, Harsh Desert Sun ISO 160, River Landscape ISO 160, Street Clouds ISO 320, Studio High-DR ISO 500, Subway ISO 1250) showing Default AgX vs Film side-by-side with per-scene tonal telemetry.
   - `renders/films/<NN>-<slug>/03-grain-and-detail-100pct.png` — 100% native 6224 px pixel crops comparing multi-source real 35mm scans vs our RapidRAW preset plus real GR IV Monochrome Portrait, Sky, and ISO 16,000 Dusk crops.
   - `renders/overview/` — 5 master overview sheets (`all-27-portrait-grid.png`, `all-27-highdr-grid.png`, `all-27-transfer-curves.png`, `all-27-grain-ladder-100pct.png`, and `darkroom-toning-sheet.png`).
