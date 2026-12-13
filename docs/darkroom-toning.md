# Stackable B&W Darkroom Paper Toners (RapidRAW v1.7.2 OKLab Engine)

In traditional darkroom silver-gelatin printing, film emulsion and paper toning are **two independent stages**: you choose your film stock for its tone curve, latitude, and silver grain, and then choose a chemical toning bath (selenium, sulfide sepia, gold chloride, warmtone chlorobromide paper, or ferric cyanotype) to shift the final print's shadow and highlight hue.

RapidRAW v1.7.2 supports this exact two-stage darkroom workflow natively via **`presetType: "tool"`** presets and its perceptual **OKLab `monochromeToning`** shader (`src-tauri/src/shaders/shader.wgsl`).

![Stackable B&W Darkroom Paper Toners Proof Sheet](../renders/overview/darkroom-toning-sheet.png)

---

## How Stacking Works in RapidRAW v1.7.2

Inspecting RapidRAW's preset engine (`src/components/panel/right/PresetsPanel.tsx`, `applyPresetAdjustments`) confirms:

1. **Apply any of the 27 film stocks** from one of the five shooting-intent **`B&W — 1..5`** folders (`presetType: "style"`). This sets the film's AgX luma curve, micro-contrast, halation glow, and 35mm grain, and resets `monochromeToning` to neutral silver.
2. **Click any of the 6 toners** in the **`B&W — 6. Darkroom Toning (Stackable)`** folder (`presetType: "tool"`). Because each toner JSON writes **only** `monochromeEnabled` and `monochromeToning`, RapidRAW's shallow merge (`{ ...adjustments, ...preset.adjustments }`) overlays the darkroom chemical tint **without altering your active film's curve, clarity, structure, glow, or grain**.
3. **Dial the chemical dilution with RapidRAW's Preset Intensity slider** (`0%–100%`): RapidRAW's `mixAdjustments` smoothly interpolates `shadowSaturation` and `highlightSaturation`, behaving just like diluting a selenium or sepia tray from 1:9 down to 1:30.
4. **Switching film stocks resets toning cleanly back to neutral**, preventing accidental color casts when auditing another emulsion.

---

## The 6 Stackable Darkroom Paper Toners

| ID | Toner Preset | Shadow (`Hue / Sat`) | Highlight (`Hue / Sat`) | Balance | Exact OKLab Neutral Ramp (`L=20% / 50% / 80%`) | Preset File |
|---|---|---|---|---:|---|---|
| `T01` | **Toner: Selenium Fiber** | `305° / 14` | `42° / 4` | `-20` | `RGB(57, 48, 55)` / `RGB(132, 126, 128)` / `RGB(205, 203, 200)` | [`presets/toning/t01-selenium-fiber.json`](../presets/toning/t01-selenium-fiber.json) |
| `T02` | **Toner: Warmtone Chlorobromide Fiber** | `34° / 16` | `44° / 18` | `+10` | `RGB(59, 49, 41)` / `RGB(135, 127, 114)` / `RGB(210, 202, 188)` | [`presets/toning/t02-warmtone-chlorobromide.json`](../presets/toning/t02-warmtone-chlorobromide.json) |
| `T03` | **Toner: Classic Archival Sepia** | `30° / 30` | `40° / 34` | `+5` | `RGB(67, 46, 32)` / `RGB(144, 124, 102)` / `RGB(219, 200, 175)` | [`presets/toning/t03-classic-archival-sepia.json`](../presets/toning/t03-classic-archival-sepia.json) |
| `T04` | **Toner: Split-Tone Selenium + Warm Fiber** | `295° / 20` | `42° / 20` | `+0` | `RGB(58, 48, 57)` / `RGB(136, 126, 118)` / `RGB(212, 201, 186)` | [`presets/toning/t04-split-selenium-warmtone.json`](../presets/toning/t04-split-selenium-warmtone.json) |
| `T05` | **Toner: Gold Chloride Blue-Black** | `218° / 18` | `212° / 10` | `-15` | `RGB(45, 52, 63)` / `RGB(122, 128, 138)` / `RGB(198, 203, 211)` | [`presets/toning/t05-gold-chloride-blue-black.json`](../presets/toning/t05-gold-chloride-blue-black.json) |
| `T06` | **Toner: Cyanotype Prussian Blue** | `214° / 68` | `206° / 28` | `-12` | `RGB(24, 50, 93)` / `RGB(107, 130, 160)` / `RGB(188, 205, 224)` | [`presets/toning/t06-cyanotype-prussian-blue.json`](../presets/toning/t06-cyanotype-prussian-blue.json) |

---

## Darkroom Chemistry Notes

### T01. Toner: Selenium Fiber

- **Darkroom chemistry:** Kodak Rapid Selenium Toner (1:19 dilution, 3–4 min on neutral-tone baryta fiber)
- **Reference paper base:** Ilford Multigrade FB Classic / Oriental Seagull G
- **RapidRAW OKLab parameters:** `shadowHue=305`, `shadowSaturation=14`, `highlightHue=42`, `highlightSaturation=4`, `balance=-20`
- **Visual behavior:** Subtle cool purple-eggplant D_max deepening in the deepest shadows with near-neutral midtones and a whisper-warm ivory baryta paper base. The canonical exhibition darkroom finish.

### T02. Toner: Warmtone Chlorobromide Fiber

- **Darkroom chemistry:** Silver chlorobromide emulsion in warmtone glycin/hydroquinone developer (Ansco 130 / Agfa Neutol WA)
- **Reference paper base:** Ilford Multigrade FB Warmtone / Agfa Portriga-Rapid
- **RapidRAW OKLab parameters:** `shadowHue=34`, `shadowSaturation=16`, `highlightHue=44`, `highlightSaturation=18`, `balance=+10`
- **Visual behavior:** Rich, creamy warm-brown highlights and deep chocolate-umber shadows matching classic gallery chlorobromide fiber papers without drifting into synthetic yellow.

### T03. Toner: Classic Archival Sepia

- **Darkroom chemistry:** Potassium ferricyanide bleach + thiocarbamide/sodium sulfide redevelopment (Ag2S silver sulfide)
- **Reference paper base:** Double-weight fiber-base silver-gelatin paper
- **RapidRAW OKLab parameters:** `shadowHue=30`, `shadowSaturation=30`, `highlightHue=40`, `highlightSaturation=34`, `balance=+5`
- **Visual behavior:** Restrained, archival darkroom sulfide sepia converting metallic silver to warm sepia-brown silver sulfide across midtones and highlights while preserving rich, non-muddy shadows.

### T04. Toner: Split-Tone Selenium + Warm Fiber

- **Darkroom chemistry:** Partial selenium bath (1:15) on warmtone chlorobromide paper, pulled once shadow silver selenide forms
- **Reference paper base:** Ilford Multigrade FB Warmtone / Fomatone MG Classic
- **RapidRAW OKLab parameters:** `shadowHue=295`, `shadowSaturation=20`, `highlightHue=42`, `highlightSaturation=20`, `balance=+0`
- **Visual behavior:** Iconic gallery split-tone: cool eggplant-plum selenium shadows transitioning organically into warm cream-ivory chlorobromide highlights.

### T05. Toner: Gold Chloride Blue-Black

- **Darkroom chemistry:** Kodak GP-1 Gold Protective Toner (1% gold chloride + sodium thiocyanate)
- **Reference paper base:** Cool-tone bromide fiber / chloride contact paper
- **RapidRAW OKLab parameters:** `shadowHue=218`, `shadowSaturation=18`, `highlightHue=212`, `highlightSaturation=10`, `balance=-15`
- **Visual behavior:** Crisp, architectural cool slate-blue metallic sheen across shadows and midtones with clean icy-neutral highlights; historically prized for snow, steel, and archival permanence.

### T06. Toner: Cyanotype Prussian Blue

- **Darkroom chemistry:** Sir John Herschel ferric ammonium citrate + potassium ferricyanide UV contact print (Fe4[Fe(CN)6]3)
- **Reference paper base:** 100% cotton hot-press watercolor rag (Arches Platine)
- **RapidRAW OKLab parameters:** `shadowHue=214`, `shadowSaturation=68`, `highlightHue=206`, `highlightSaturation=28`, `balance=-12`
- **Visual behavior:** Rich historical ferric Prussian blue shadows and luminous cyan midtones tapering cleanly into lightly tinted cotton-rag highlights.

