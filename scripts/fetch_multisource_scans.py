#!/usr/bin/env python3
"""Harvest independent multi-source real 35mm film scans for all 12 film stocks.

Queries three independent public APIs with strict per-photographer diversity caps:
  1. Openverse API (aggregates Flickr CC, Wikimedia, WordPress with creator attribution)
  2. Flickr Public Feed API (independent film photographers with exact stock tags)
  3. Wikimedia Commons API (stratified by distinct Artist/uploader)

Validates every downloaded image:
  - Minimum resolution (>= 800px on longest edge)
  - True monochrome / near-monochrome (mean RGB channel spread <= 18/255, rejecting color frames,
    film boxes, cameras, and screenshots)
  - Deduplicated by SHA-256 and capped at max 1 image per photographer per source per stock

Writes full provenance (source platform, author, URL, license, dimensions, SHA-256) to
samples/real-film-scans/sources.json.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import ssl
import sys
import time
import urllib.parse
import urllib.request
from io import BytesIO
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
SCANS_DIR = REPO / "samples" / "real-film-scans"
MANIFEST_PATH = SCANS_DIR / "sources.json"
CA_FILE = "/etc/ssl/certs/ca-certificates.crt" if os.path.exists("/etc/ssl/certs/ca-certificates.crt") else "/etc/ssl/certs/ca-bundle.crt"

SSL_CTX = ssl.create_default_context(cafile=CA_FILE) if os.path.exists(CA_FILE) else ssl.create_default_context()
UA = "rapidraw-mono-film-sims/1.0 (https://github.com/kskvarci/rapidraw-mono-film-sims; scientific-film-calibration)"

# Per-stock search specifications across Openverse, Flickr tags, and Wikimedia Commons
STOCKS: dict[str, dict[str, Any]] = {
    "01-kodak-trix-400": {
        "name": "Kodak Tri-X 400",
        "openverse": ["kodak tri-x 400 35mm", "tri-x 400 film black and white"],
        "flickr_tags": ["trix400,35mm", "trix,35mm,bw"],
        "wikimedia_cats": ["Category:Photographs taken with Kodak Tri-X 400"],
        "wikimedia_search": ["Tri-X 400 35mm film"],
    },
    "02-ilford-hp5-plus-400": {
        "name": "Ilford HP5 Plus 400",
        "openverse": ["ilford hp5 plus 35mm", "ilford hp5 400 film"],
        "flickr_tags": ["hp5plus,35mm", "ilfordhp5,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Ilford HP5 Plus"],
        "wikimedia_search": ["Ilford HP5 Plus 35mm"],
    },
    "03-ilford-xp2-super-400": {
        "name": "Ilford XP2 Super 400",
        "openverse": ["ilford xp2 super 35mm", "ilford xp2 400 film"],
        "flickr_tags": ["xp2super,35mm", "ilfordxp2,35mm", "xp2,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Ilford XP2 Super"],
        "wikimedia_search": ["Ilford XP2 Super 35mm"],
    },
    "04-ilford-fp4-plus-125": {
        "name": "Ilford FP4 Plus 125",
        "openverse": ["ilford fp4 plus 35mm", "ilford fp4 125 film"],
        "flickr_tags": ["fp4plus,35mm", "ilfordfp4,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Ilford FP4 Plus"],
        "wikimedia_search": ["Ilford FP4 Plus 35mm"],
    },
    "05-kodak-tmax-100": {
        "name": "Kodak T-Max 100",
        "openverse": ["kodak tmax 100 35mm", "kodak t-max 100 film"],
        "flickr_tags": ["tmax100,35mm", "100tmx,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Kodak T-Max 100"],
        "wikimedia_search": ["Kodak T-Max 100 35mm"],
    },
    "06-ilford-pan-f-plus-50": {
        "name": "Ilford Pan F Plus 50",
        "openverse": ["ilford pan f plus 35mm", "ilford pan f 50 film"],
        "flickr_tags": ["panfplus,35mm", "panf50,35mm", "panf,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Ilford Pan F Plus"],
        "wikimedia_search": ["Ilford Pan F Plus 35mm"],
    },
    "07-kodak-plus-x-125": {
        "name": "Kodak Plus-X Pan 125",
        "openverse": ["kodak plus-x 125 35mm", "kodak plus-x pan film"],
        "flickr_tags": ["plusx,35mm", "plusx125,35mm", "kodakplusx"],
        "wikimedia_cats": ["Category:Photographs taken with Kodak Plus-X"],
        "wikimedia_search": ["Kodak Plus-X 125 35mm"],
    },
    "08-kodak-tmax-400": {
        "name": "Kodak T-Max 400",
        "openverse": ["kodak tmax 400 35mm", "kodak t-max 400 film"],
        "flickr_tags": ["tmax400,35mm", "400tmy,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Kodak T-Max 400"],
        "wikimedia_search": ["Kodak T-Max 400 35mm"],
    },
    "09-ilford-delta-3200": {
        "name": "Ilford Delta 3200",
        "openverse": ["ilford delta 3200 35mm", "ilford delta 3200 film"],
        "flickr_tags": ["delta3200,35mm", "ilforddelta3200"],
        "wikimedia_cats": ["Category:Photographs taken with Ilford Delta 3200"],
        "wikimedia_search": ["Ilford Delta 3200 35mm"],
    },
    "10-kodak-trix-400-pushed-1600": {
        "name": "Kodak Tri-X 400 Pushed +2 (EI 1600)",
        "openverse": ["tri-x 1600 35mm", "tri-x pushed 1600 film"],
        "flickr_tags": ["trix1600,35mm", "trix400,1600", "trix,pushed,1600"],
        "wikimedia_cats": [],
        "wikimedia_search": ["Tri-X 1600", "Tri-X pushed"],
    },
    "11-fuji-acros-100": {
        "name": "Fujifilm Neopan Acros 100",
        "openverse": ["fuji acros 100 35mm", "neopan acros 100 film"],
        "flickr_tags": ["acros100,35mm", "neopanacros100,35mm", "acros100ii,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Fujifilm Neopan 100 Acros"],
        "wikimedia_search": ["Neopan Acros 100 35mm"],
    },
    "12-kodak-double-x-5222": {
        "name": "Kodak Eastman Double-X 5222",
        "openverse": ["eastman double-x 5222", "kodak 5222 film 35mm"],
        "flickr_tags": ["doublex5222", "5222,35mm", "eastmandoublex"],
        "wikimedia_cats": [],
        "wikimedia_search": ["Eastman Double-X 5222", "Kodak 5222"],
    },
    "13-ilford-delta-100": {
        "name": "Ilford Delta 100",
        "openverse": ["ilford delta 100 35mm", "ilford delta 100 film"],
        "flickr_tags": ["delta100,35mm", "ilforddelta100"],
        "wikimedia_cats": ["Category:Photographs taken with Ilford Delta 100"],
        "wikimedia_search": ["Ilford Delta 100 35mm"],
    },
    "14-ilford-delta-400": {
        "name": "Ilford Delta 400",
        "openverse": ["ilford delta 400 35mm", "ilford delta 400 film"],
        "flickr_tags": ["delta400,35mm", "ilforddelta400"],
        "wikimedia_cats": ["Category:Photographs taken with Ilford Delta 400"],
        "wikimedia_search": ["Ilford Delta 400 35mm"],
    },
    "15-kodak-tmax-p3200": {
        "name": "Kodak T-Max P3200",
        "openverse": ["kodak tmax p3200 35mm", "tmax 3200 film black and white"],
        "flickr_tags": ["tmaxp3200", "tmax3200,35mm", "p3200,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Kodak T-Max P3200"],
        "wikimedia_search": ["Kodak T-Max P3200", "T-Max 3200"],
    },
    "16-fuji-neopan-400": {
        "name": "Fujifilm Neopan 400 Presto",
        "openverse": ["neopan 400 35mm", "fuji neopan 400 presto"],
        "flickr_tags": ["neopan400,35mm", "neopan400presto", "fujineopan400"],
        "wikimedia_cats": ["Category:Photographs taken with Fujifilm Neopan 400"],
        "wikimedia_search": ["Neopan 400 35mm", "Fujifilm Neopan 400"],
    },
    "17-fuji-neopan-1600": {
        "name": "Fujifilm Neopan 1600 Super Presto",
        "openverse": ["neopan 1600 35mm", "fuji neopan 1600 film"],
        "flickr_tags": ["neopan1600", "fujineopan1600", "neopan1600,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Fujifilm Neopan 1600"],
        "wikimedia_search": ["Neopan 1600", "Fujifilm Neopan 1600"],
    },
    "18-agfa-apx-25": {
        "name": "Agfa APX 25",
        "openverse": ["agfa apx 25 35mm", "agfapan apx 25 film"],
        "flickr_tags": ["apx25", "agfaapx25", "agfapan25"],
        "wikimedia_cats": ["Category:Photographs taken with Agfapan APX 25"],
        "wikimedia_search": ["Agfa APX 25", "Agfapan 25"],
    },
    "19-agfa-apx-100": {
        "name": "Agfa APX 100",
        "openverse": ["agfa apx 100 35mm", "agfapan apx 100 film"],
        "flickr_tags": ["apx100,35mm", "agfaapx100"],
        "wikimedia_cats": ["Category:Photographs taken with Agfa APX 100"],
        "wikimedia_search": ["Agfa APX 100 35mm"],
    },
    "20-agfa-scala-200x": {
        "name": "Agfa Scala 200x",
        "openverse": ["agfa scala 200x", "agfa scala 200 slide film"],
        "flickr_tags": ["agfascala", "scala200x", "scala200"],
        "wikimedia_cats": ["Category:Photographs taken with Agfa Scala 200x"],
        "wikimedia_search": ["Agfa Scala 200", "Scala 200x"],
    },
    "21-kodak-technical-pan": {
        "name": "Kodak Technical Pan 2415",
        "openverse": ["kodak technical pan 35mm", "tech pan 2415 film"],
        "flickr_tags": ["technicalpan", "techpan", "kodaktechpan"],
        "wikimedia_cats": ["Category:Photographs taken with Kodak Technical Pan"],
        "wikimedia_search": ["Kodak Technical Pan", "Tech Pan 2415"],
    },
    "22-fomapan-400-action": {
        "name": "Fomapan 400 Action",
        "openverse": ["fomapan 400 35mm", "fomapan 400 action film"],
        "flickr_tags": ["fomapan400,35mm", "fomapan400action", "foma400,35mm"],
        "wikimedia_cats": ["Category:Photographs taken with Fomapan 400"],
        "wikimedia_search": ["Fomapan 400 35mm"],
    },
}

REJECT_WORDS = re.compile(
    r"\b(box|cartridge|canister|cassette|roll of|camera|lens|unopened|packaging|datasheet|chart|test strip|contact sheet|expired|brick|spool)\b",
    re.I,
)


def http_get_json(url: str, timeout: int = 20) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, context=SSL_CTX, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def http_get_bytes(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, context=SSL_CTX, timeout=timeout) as resp:
        return resp.read()


def validate_bw_photo(raw_bytes: bytes) -> dict[str, Any] | None:
    """Verify image is a genuine B&W photograph >= 800px wide/tall, not a color photo or product shot."""
    try:
        im = Image.open(BytesIO(raw_bytes))
        im.load()
    except Exception:
        return None
    w, h = im.size
    if max(w, h) < 800 or min(w, h) < 480:
        return None
    arr = np.asarray(im.convert("RGB"), dtype=np.float32)
    # Check monochrome neutrality (allow slight warm/selenium toning up to ~18/255 mean channel spread)
    spread = np.max(arr, axis=2) - np.min(arr, axis=2)
    mean_spread = float(spread.mean())
    p95_spread = float(np.percentile(spread, 95))
    if mean_spread > 16.0 or p95_spread > 42.0:
        return None
    # Reject flat graphics / blank images / white-background product cutouts
    luma = 0.2126 * arr[:, :, 0] + 0.7152 * arr[:, :, 1] + 0.0722 * arr[:, :, 2]
    std = float(luma.std())
    pct_pure_white = float((luma > 250).mean())
    if std < 22.0 or pct_pure_white > 0.35:
        return None
    # Compute basic tonal statistics on the center 85% (excluding film rebates/borders)
    y0, y1 = int(h * 0.08), int(h * 0.92)
    x0, x1 = int(w * 0.08), int(w * 0.92)
    crop = luma[y0:y1, x0:x1]
    p5, p25, p50, p75, p95, p99 = [float(np.percentile(crop, q)) for q in (5, 25, 50, 75, 95, 99)]
    # High-frequency local noise estimate on smooth-ish midtone blocks (rough grain indicator)
    # 3x3 high-pass residual on midtone pixels [70..190]
    hp = crop[1:-1, 1:-1] - 0.25 * (crop[:-2, 1:-1] + crop[2:, 1:-1] + crop[1:-1, :-2] + crop[1:-1, 2:])
    mid_mask = (crop[1:-1, 1:-1] >= 75) & (crop[1:-1, 1:-1] <= 185)
    hp_rms = float(np.std(hp[mid_mask])) if mid_mask.sum() > 1000 else float(np.std(hp))
    return {
        "width": w,
        "height": h,
        "mean_chroma_spread": round(mean_spread, 2),
        "p5": round(p5, 1),
        "p25": round(p25, 1),
        "p50": round(p50, 1),
        "p75": round(p75, 1),
        "p95": round(p95, 1),
        "p99": round(p99, 1),
        "iqr": round(p75 - p25, 1),
        "hp_mid_rms": round(hp_rms, 2),
    }


def query_flickr_feed(tag_spec: str) -> list[dict[str, Any]]:
    url = (
        "https://api.flickr.com/services/feeds/photos_public.gne?"
        + urllib.parse.urlencode({"tags": tag_spec, "tagmode": "all", "format": "json", "nojsoncallback": "1"})
    )
    out = []
    try:
        data = http_get_json(url)
    except Exception:
        return out
    for item in data.get("items", []):
        title = item.get("title", "") or ""
        if REJECT_WORDS.search(title):
            continue
        m_url = (item.get("media") or {}).get("m", "")
        if not m_url:
            continue
        # Upgrade Flickr thumbnail _m.jpg to large _b.jpg (1024px)
        img_url = re.sub(r"_m\.jpg$", "_b.jpg", m_url)
        author = item.get("author_id") or item.get("author") or "unknown"
        out.append({
            "platform": "flickr",
            "author": str(author).strip(),
            "title": title[:120],
            "page_url": item.get("link", ""),
            "image_url": img_url,
            "license": "Flickr public feed (reference only)",
        })
    return out


def query_openverse(q: str) -> list[dict[str, Any]]:
    url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "page_size": 25})
    out = []
    try:
        data = http_get_json(url)
    except Exception:
        return out
    for item in data.get("results", []):
        title = item.get("title", "") or ""
        if REJECT_WORDS.search(title):
            continue
        img_url = item.get("url") or ""
        if not img_url:
            continue
        w = item.get("width") or 0
        h = item.get("height") or 0
        if w and h and max(w, h) < 800:
            continue
        src = item.get("source") or "openverse"
        creator = item.get("creator") or "unknown"
        out.append({
            "platform": f"openverse:{src}",
            "author": str(creator).strip(),
            "title": title[:120],
            "page_url": item.get("foreign_landing_url", img_url),
            "image_url": img_url,
            "license": f"{item.get('license', '')} {item.get('license_version', '')}".strip(),
        })
    return out


def query_wikimedia(cats: list[str], searches: list[str]) -> list[dict[str, Any]]:
    titles: list[str] = []
    for cat in cats:
        url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query",
            "list": "categorymembers",
            "cmtitle": cat,
            "cmtype": "file",
            "cmlimit": "30",
            "format": "json",
        })
        try:
            data = http_get_json(url)
            for m in data.get("query", {}).get("categorymembers", []):
                t = m.get("title", "")
                if t.lower().endswith((".jpg", ".jpeg", ".png")) and not REJECT_WORDS.search(t):
                    titles.append(t)
        except Exception:
            pass
        time.sleep(0.6)

    for s in searches:
        url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query",
            "list": "search",
            "srsearch": s,
            "srnamespace": "6",
            "srlimit": "20",
            "format": "json",
        })
        try:
            data = http_get_json(url)
            for m in data.get("query", {}).get("search", []):
                t = m.get("title", "")
                if t.lower().endswith((".jpg", ".jpeg", ".png")) and not REJECT_WORDS.search(t):
                    titles.append(t)
        except Exception:
            pass
        time.sleep(0.6)

    # Deduplicate titles, fetch imageinfo in batches of 15
    seen_t = set()
    uniq_titles = []
    for t in titles:
        if t not in seen_t:
            seen_t.add(t)
            uniq_titles.append(t)

    out = []
    for i in range(0, min(len(uniq_titles), 30), 15):
        batch = uniq_titles[i : i + 15]
        url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query",
            "titles": "|".join(batch),
            "prop": "imageinfo",
            "iiprop": "url|size|user|extmetadata",
            "iiurlwidth": "1600",
            "format": "json",
        })
        try:
            data = http_get_json(url)
        except Exception:
            continue
        for page in (data.get("query", {}).get("pages") or {}).values():
            iis = page.get("imageinfo") or []
            if not iis:
                continue
            ii = iis[0]
            meta = ii.get("extmetadata") or {}
            artist = (meta.get("Artist") or {}).get("value") or ii.get("user") or "unknown"
            artist_clean = re.sub(r"<[^>]+>", "", str(artist)).strip()[:60]
            lic = (meta.get("LicenseShortName") or {}).get("value") or "Wikimedia Commons"
            # Use 1600px thumburl if available to keep downloads polite and fast, else full url
            img_url = ii.get("thumburl") or ii.get("url") or ""
            if not img_url:
                continue
            out.append({
                "platform": "wikimedia",
                "author": artist_clean or (ii.get("user") or "unknown"),
                "title": page.get("title", "")[:120],
                "page_url": ii.get("descriptionurl", img_url),
                "image_url": img_url,
                "license": str(lic),
            })
        time.sleep(0.8)
    return out


def harvest_stock(slug: str, spec: dict[str, Any], target_count: int = 8) -> list[dict[str, Any]]:
    stock_dir = SCANS_DIR / slug
    stock_dir.mkdir(parents=True, exist_ok=True)

    # Gather candidate pools from all 3 independent channels
    pools: list[list[dict[str, Any]]] = []
    flickr_cands = []
    for tag in spec["flickr_tags"]:
        flickr_cands.extend(query_flickr_feed(tag))
        time.sleep(0.4)
    pools.append(flickr_cands)

    ov_cands = []
    for q in spec["openverse"]:
        ov_cands.extend(query_openverse(q))
        time.sleep(0.5)
    pools.append(ov_cands)

    wm_cands = query_wikimedia(spec["wikimedia_cats"], spec["wikimedia_search"])
    pools.append(wm_cands)

    # Round-robin interleave across platforms so every stock draws from multiple sources
    interleaved: list[dict[str, Any]] = []
    max_len = max((len(p) for p in pools), default=0)
    for i in range(max_len):
        for p in pools:
            if i < len(p):
                interleaved.append(p[i])

    saved: list[dict[str, Any]] = []
    seen_hashes: set[str] = set()
    author_counts: dict[str, int] = {}
    platform_counts: dict[str, int] = {}

    for cand in interleaved:
        if len(saved) >= target_count:
            break
        author_key = cand["author"].lower().strip()
        # Enforce strict diversity: max 1 photo per author per stock
        if author_counts.get(author_key, 0) >= 1:
            continue
        # Cap any single platform at 4 when target is 8 so we get true multi-source mix
        plat_base = cand["platform"].split(":")[0]
        if platform_counts.get(plat_base, 0) >= 4 and len(saved) < target_count - 1:
            continue
        try:
            raw = http_get_bytes(cand["image_url"])
        except Exception:
            continue
        sha = hashlib.sha256(raw).hexdigest()
        if sha in seen_hashes:
            continue
        stats = validate_bw_photo(raw)
        if stats is None:
            continue

        idx = len(saved) + 1
        fname = f"{idx:02d}_{plat_base}_{sha[:8]}.jpg"
        out_path = stock_dir / fname
        # Re-save cleanly as high-quality RGB JPEG (strip huge metadata blobs, ensure valid JPEG)
        im = Image.open(BytesIO(raw)).convert("RGB")
        im.save(out_path, format="JPEG", quality=94)

        seen_hashes.add(sha)
        author_counts[author_key] = author_counts.get(author_key, 0) + 1
        platform_counts[plat_base] = platform_counts.get(plat_base, 0) + 1

        rec = {
            "file": str(out_path.relative_to(REPO)),
            "platform": cand["platform"],
            "author": cand["author"],
            "title": cand["title"],
            "page_url": cand["page_url"],
            "image_url": cand["image_url"],
            "license": cand["license"],
            "sha256": sha[:16],
            "stats": stats,
        }
        saved.append(rec)
        time.sleep(0.35)

    return saved


def main() -> None:
    selected = sys.argv[1:] if len(sys.argv) > 1 else list(STOCKS.keys())
    existing: dict[str, Any] = {}
    if MANIFEST_PATH.exists():
        existing = json.loads(MANIFEST_PATH.read_text())

    for slug in selected:
        if slug not in STOCKS:
            print(f"Unknown stock: {slug}", file=sys.stderr)
            continue
        spec = STOCKS[slug]
        print(f"\n[{slug}] Harvesting multi-source real 35mm scans for {spec['name']}...", flush=True)
        recs = harvest_stock(slug, spec, target_count=8)
        plats = {}
        for r in recs:
            plats[r["platform"]] = plats.get(r["platform"], 0) + 1
        print(f"  -> Saved {len(recs)} validated B&W scans from {len(set(r['author'] for r in recs))} distinct authors | platforms={plats}", flush=True)
        if recs:
            med_p5 = np.median([r["stats"]["p5"] for r in recs])
            med_p25 = np.median([r["stats"]["p25"] for r in recs])
            med_p50 = np.median([r["stats"]["p50"] for r in recs])
            med_p99 = np.median([r["stats"]["p99"] for r in recs])
            med_iqr = np.median([r["stats"]["iqr"] for r in recs])
            print(f"  -> Median tonal stats: p5={med_p5:.1f}, p25={med_p25:.1f}, p50={med_p50:.1f}, p99={med_p99:.1f}, IQR={med_iqr:.1f}", flush=True)
        existing[slug] = {
            "name": spec["name"],
            "count": len(recs),
            "unique_authors": len(set(r["author"] for r in recs)),
            "platforms": plats,
            "scans": recs,
        }
        MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
        MANIFEST_PATH.write_text(json.dumps(existing, indent=2))


if __name__ == "__main__":
    main()
