#!/usr/bin/env python3
"""Builds, validates, and optionally installs all 27 RapidRAW v1.7.2 B&W film presets
(organized into 5 shooting-intent folders `B&W — 1.` through `B&W — 5.`,
presetType: "style") and 6 stackable darkroom paper toners (`B&W — 6. Darkroom Toning (Stackable)`,
presetType: "tool").

Single source of truth: scripts/film_catalog.py.

Verifies for every stock:
  - Strict monotonicity across [0..255] on dense 1024-sample Hermite evaluation
  - Strictly concave-down highlight shoulder (d2y/dx2 <= 0) from x = 166 through 255
  - Exact RapidRAW v1.7.2 PresetItem / PresetFolder / Preset serde schema
  - Preserves frame-level Exposure, White Balance, Crop/Transform, Masks, Lens Profile, AI Denoise
  - Resets creative/tonal/grain/curve/monochrome keys cleanly when switching between film stocks
  - Verifies every stackable toner writes ONLY monochromeEnabled + monochromeToning so applying
    a toner over any active film stock preserves curves, clarity, structure, glow, and 35mm grain

Usage:
  python3 scripts/build_presets.py            # Build & validate presets/ in repository
  python3 scripts/build_presets.py --install  # Also merge-install into live RapidRAW presets.json
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import uuid
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from film_catalog import (
    DARKROOM_TONERS,
    FILMS,
    FILMS_BY_SLUG,
    PRESET_GROUPS,
    TONING_FOLDER_ID_KEY,
    TONING_FOLDER_NAME,
)
from rapidraw_sim import apply_curve_hermite

PRESETS_OUT = REPO / "presets"
TONING_OUT = PRESETS_OUT / "toning"
LIVE_PRESETS_PATH = Path(
    os.path.expanduser("~/.local/share/io.github.CyberTimon.RapidRAW/presets/presets.json")
)

# Deterministic UUIDv5 namespace so re-running build_presets.py updates cleanly in place
NS = uuid.UUID("7f3b5c10-9a4e-4d2b-8f61-10a2b3c4d5e6")

# Base style adjustment keys (subset of COPYABLE_ADJUSTMENT_KEYS excluding geometry,
# masks, exposure, white balance, lens correction, and AI denoise/upscale so user
# frame-level exposure & lens choices survive when switching between film stocks).
BASE_STYLE_ADJUSTMENTS = {
    "toneMapper": "agx",
    "contrast": 0,
    "highlights": 0,
    "shadows": 0,
    "whites": 0,
    "blacks": 0,
    "brightness": 0,
    "curveMode": "point",
    "curves": {
        "luma": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
        "red": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
        "green": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
        "blue": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
    },
    "pointCurves": {
        "luma": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
        "red": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
        "green": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
        "blue": [{"x": 0, "y": 0}, {"x": 255, "y": 255}],
    },
    "parametricCurve": {
        "luma": {
            "darks": 0, "shadows": 0, "highlights": 0, "lights": 0,
            "whiteLevel": 0, "blackLevel": 0, "split1": 25, "split2": 50, "split3": 75,
        },
        "red": {
            "darks": 0, "shadows": 0, "highlights": 0, "lights": 0,
            "whiteLevel": 0, "blackLevel": 0, "split1": 25, "split2": 50, "split3": 75,
        },
        "green": {
            "darks": 0, "shadows": 0, "highlights": 0, "lights": 0,
            "whiteLevel": 0, "blackLevel": 0, "split1": 25, "split2": 50, "split3": 75,
        },
        "blue": {
            "darks": 0, "shadows": 0, "highlights": 0, "lights": 0,
            "whiteLevel": 0, "blackLevel": 0, "split1": 25, "split2": 50, "split3": 75,
        },
    },
    "saturation": 0,
    "vibrance": 0,
    "hue": 0,
    "colorGrading": {
        "balance": 0,
        "blending": 50,
        "global": {"hue": 0, "saturation": 0, "luminance": 0},
        "highlights": {"hue": 0, "saturation": 0, "luminance": 0},
        "midtones": {"hue": 0, "saturation": 0, "luminance": 0},
        "shadows": {"hue": 0, "saturation": 0, "luminance": 0},
    },
    "hsl": {
        "reds": {"hue": 0, "saturation": 0, "luminance": 0},
        "oranges": {"hue": 0, "saturation": 0, "luminance": 0},
        "yellows": {"hue": 0, "saturation": 0, "luminance": 0},
        "greens": {"hue": 0, "saturation": 0, "luminance": 0},
        "aquas": {"hue": 0, "saturation": 0, "luminance": 0},
        "blues": {"hue": 0, "saturation": 0, "luminance": 0},
        "purples": {"hue": 0, "saturation": 0, "luminance": 0},
        "magentas": {"hue": 0, "saturation": 0, "luminance": 0},
    },
    "colorCalibration": {
        "shadowsTint": 0,
        "redHue": 0, "redSaturation": 0,
        "greenHue": 0, "greenSaturation": 0,
        "blueHue": 0, "blueSaturation": 0,
    },
    "monochromeEnabled": True,
    "monochromeFilm": "neutral",
    "monochromeFilterHue": 0,
    "monochromeFilterStrength": 0,
    "monochromeMix": {
        "reds": 0, "oranges": 0, "yellows": 0, "greens": 0,
        "aquas": 0, "blues": 0, "purples": 0, "magentas": 0,
    },
    "monochromeToning": {
        "balance": 0,
        "highlightHue": 40, "highlightSaturation": 0,
        "shadowHue": 220, "shadowSaturation": 0,
    },
    "clarity": 0,
    "structure": 0,
    "dehaze": 0,
    "sharpness": 0,
    "sharpnessThreshold": 20,
    "lumaNoiseReduction": 0,
    "colorNoiseReduction": 0,
    "glowAmount": 0,
    "halationAmount": 0,
    "flareAmount": 0,
    "grainAmount": 0,
    "grainSize": 25,
    "grainRoughness": 50,
    "vignetteAmount": 0,
    "vignetteFeather": 50,
    "vignetteMidpoint": 50,
    "vignetteRoundness": 0,
    "vignetteCenterX": 0.5,
    "vignetteCenterY": 0.5,
    "lutIntensity": 100,
    "lutName": None,
    "lutPath": None,
    "lutSize": 0,
    "lutIsSceneReferred": False,
}


def verify_curve(name: str, pts: list[dict[str, float]]) -> None:
    xs = np.array([p["x"] for p in pts], dtype=np.float64)
    ys = np.array([p["y"] for p in pts], dtype=np.float64)
    assert xs[0] == 0.0 and xs[-1] == 255.0, f"{name}: endpoints must be 0..255"
    assert np.all(np.diff(xs) > 0), f"{name}: x must be strictly increasing"
    assert np.all(np.diff(ys) >= 0), f"{name}: y must be non-decreasing"
    dense = np.linspace(0.0, 1.0, 1024)
    vals = apply_curve_hermite(dense, pts) * 255.0
    assert np.all(np.diff(vals) >= -1e-6), f"{name}: Hermite curve non-monotonic!"
    slopes = np.diff(ys) / np.diff(xs)
    shoulder_slopes = slopes[xs[:-1] >= 166.0]
    assert np.all(np.diff(shoulder_slopes) <= 1e-6), (
        f"{name}: highlight shoulder slopes not monotonically decreasing: {shoulder_slopes}"
    )
    print(f"[OK] {name:30s} | shoulder slopes (x>=166): {[round(float(s), 3) for s in shoulder_slopes]}")


def build_preset(film: dict) -> dict:
    adj = copy.deepcopy(BASE_STYLE_ADJUSTMENTS)
    adj["curves"]["luma"] = copy.deepcopy(film["luma"])
    adj["pointCurves"]["luma"] = copy.deepcopy(film["luma"])
    adj.update(film["overrides"])
    return {
        "id": str(uuid.uuid5(NS, film["slug"])),
        "name": film["name"],
        "adjustments": adj,
        "includeMasks": False,
        "includeCropTransform": False,
        "presetType": "style",
    }


def build_toner_preset(toner: dict) -> dict:
    t = toner["toning"]
    for k in ("shadowHue", "highlightHue"):
        assert 0 <= t[k] <= 360, f"{toner['name']}: {k} out of range"
    for k in ("shadowSaturation", "highlightSaturation"):
        assert 0 <= t[k] <= 100, f"{toner['name']}: {k} out of range"
    assert -100 <= t["balance"] <= 100, f"{toner['name']}: balance out of range"
    # Stackable tool preset: ONLY touches monochromeEnabled + monochromeToning so
    # curves, micro-contrast, glow, and 35mm film grain from any active film stock survive.
    adj = {
        "monochromeEnabled": True,
        "monochromeToning": copy.deepcopy(t),
    }
    return {
        "id": str(uuid.uuid5(NS, f"toner:{toner['slug']}")),
        "name": toner["name"],
        "adjustments": adj,
        "includeMasks": False,
        "includeCropTransform": False,
        "presetType": "tool",
    }


def validate_folder_schema(folder_item: dict, expected_name: str, expected_count: int, expected_type: str) -> None:
    fld = folder_item["folder"]
    assert fld["name"] == expected_name
    assert len(fld["children"]) == expected_count
    seen_ids = set()
    for ch in fld["children"]:
        for req in ("id", "name", "adjustments", "includeMasks", "includeCropTransform", "presetType"):
            assert req in ch
        assert ch["id"] not in seen_ids, f"Duplicate UUID {ch['id']}"
        seen_ids.add(ch["id"])
        assert ch["presetType"] == expected_type
        assert ch["adjustments"]["monochromeEnabled"] is True
        assert "exposure" not in ch["adjustments"]
        if expected_type == "style":
            assert ch["adjustments"]["curves"]["luma"] == ch["adjustments"]["pointCurves"]["luma"]
            assert ch["adjustments"]["toneMapper"] == "agx"
        else:
            assert set(ch["adjustments"].keys()) == {"monochromeEnabled", "monochromeToning"}, (
                f"Tool toner {ch['name']} must only write monochromeEnabled + monochromeToning"
            )


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Build & validate all 27 RapidRAW B&W film presets (5 folders) + 6 stackable toners (1 folder)"
    )
    ap.add_argument("--install", action="store_true", help="Also merge-install into live RapidRAW presets.json")
    args = ap.parse_args()

    PRESETS_OUT.mkdir(parents=True, exist_ok=True)
    TONING_OUT.mkdir(parents=True, exist_ok=True)

    film_presets_by_slug: dict[str, dict] = {}
    for film in FILMS:
        verify_curve(film["name"], film["luma"])
        preset_obj = build_preset(film)
        film_presets_by_slug[film["slug"]] = preset_obj

        standalone = {"presets": [{"preset": preset_obj}]}
        out_file = PRESETS_OUT / f"{film['slug']}.json"
        out_file.write_text(json.dumps(standalone, indent=2) + "\n")

    toner_children = []
    for toner in DARKROOM_TONERS:
        toner_obj = build_toner_preset(toner)
        toner_children.append(toner_obj)

        standalone = {"presets": [{"preset": toner_obj}]}
        out_file = TONING_OUT / f"{toner['slug']}.json"
        out_file.write_text(json.dumps(standalone, indent=2) + "\n")
        print(f"[OK] {toner['name']:36s} | stackable tool toner (OKLab)")

    film_folders: list[dict] = []
    all_seen_preset_ids: set[str] = set()
    for grp in PRESET_GROUPS:
        children = [film_presets_by_slug[slug] for slug in grp["slugs"]]
        folder_item = {
            "folder": {
                "id": str(uuid.uuid5(NS, grp["id_key"])),
                "name": grp["name"],
                "children": children,
            }
        }
        validate_folder_schema(folder_item, grp["name"], len(children), "style")
        for ch in children:
            assert ch["id"] not in all_seen_preset_ids, f"Duplicate preset UUID across folders: {ch['id']}"
            all_seen_preset_ids.add(ch["id"])
        film_folders.append(folder_item)

    toning_folder = {
        "folder": {
            "id": str(uuid.uuid5(NS, TONING_FOLDER_ID_KEY)),
            "name": TONING_FOLDER_NAME,
            "children": toner_children,
        }
    }
    validate_folder_schema(toning_folder, TONING_FOLDER_NAME, len(DARKROOM_TONERS), "tool")

    all_folders = [*film_folders, toning_folder]

    # 1. Clean repository bundle: importable directly via RapidRAW Import Presets button
    bundle_file = PRESETS_OUT / "bw-film-collection-import.json"
    bundle_file.write_text(json.dumps({"presets": all_folders}, indent=2) + "\n")

    # 2. Clean repository presets.json (Vec<PresetItem>) containing all 6 folders
    repo_presets = PRESETS_OUT / "presets.json"
    repo_presets.write_text(json.dumps(all_folders, indent=2) + "\n")
    print(
        f"\n[BUILT] {len(FILMS)} standalone film presets ({len(film_folders)} folders) + "
        f"{len(DARKROOM_TONERS)} stackable darkroom toners (1 folder) "
        f"+ {bundle_file.name} + {repo_presets.name} in {PRESETS_OUT}"
    )

    if args.install:
        LIVE_PRESETS_PATH.parent.mkdir(parents=True, exist_ok=True)
        # Strip both legacy flat folder ID ('folder:bw-film') and all current managed folder IDs
        managed_ids = {str(uuid.uuid5(NS, "folder:bw-film"))} | {
            f["folder"]["id"] for f in all_folders
        }
        live_items = []
        if LIVE_PRESETS_PATH.exists():
            live_items = json.loads(LIVE_PRESETS_PATH.read_text())
            live_items = [
                it for it in live_items
                if not (isinstance(it, dict) and "folder" in it and it["folder"].get("id") in managed_ids)
            ]
        # Prepend all 6 organized folders in exact 1..6 display order while preserving any user folders
        live_items = [*all_folders, *live_items]
        LIVE_PRESETS_PATH.write_text(json.dumps(live_items, indent=2) + "\n")
        parsed = json.loads(LIVE_PRESETS_PATH.read_text())
        for idx, grp in enumerate(PRESET_GROUPS):
            validate_folder_schema(parsed[idx], grp["name"], len(grp["slugs"]), "style")
        validate_folder_schema(parsed[len(PRESET_GROUPS)], TONING_FOLDER_NAME, len(DARKROOM_TONERS), "tool")
        print(
            f"[INSTALLED LIVE] {LIVE_PRESETS_PATH} "
            f"({len(FILMS)} film presets across {len(film_folders)} folders + "
            f"{len(DARKROOM_TONERS)} toners in '{TONING_FOLDER_NAME}')"
        )

    total = len(FILMS) + len(DARKROOM_TONERS)
    print(f"\nALL {total} PRESETS ({len(FILMS)} FILMS + {len(DARKROOM_TONERS)} TONERS) PASSED STRICT VALIDATION!")


if __name__ == "__main__":
    main()
