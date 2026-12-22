#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Dual-Book Treasure Hunt — Live USGS 3DEP Bare-Earth LiDAR Snapshot Scanner
Captures 6 high-resolution 4-panel PNG snapshots (Satellite | Bare-Earth LiDAR Hillshade |
Hypsometric Bare-Earth DEM | Local Relief Pinpoint Anomaly Map) for the Top 6 Active Unfound
targets across "There's Treasure Inside" (2024) and "The Secret" (1982).
"""

from __future__ import annotations

import io
import json
import math
import os
import pathlib
import time
from typing import Any, Dict, List, Tuple

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
OUT_DIR = HERE / "outputs" / "lidar_snapshots"
OUT_DIR.mkdir(parents=True, exist_ok=True)

USGS_3DEP_EXPORT = "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
NOAA_DEM_EXPORT = "https://gis.ngdc.noaa.gov/arcgis/rest/services/DEM_mosaics/DEM_all/ImageServer/exportImage"
ESRI_IMAGERY_EXPORT = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export"

TARGETS: List[Dict[str, Any]] = [
    {
        "id": "TTI-01_little_rock_pond_vt",
        "cl_id": "TTI-01",
        "Q": 14.8247,
        "book": "There's Treasure Inside (2024)",
        "title": "Appalachian Footpath Box — Little Rock Pond Loop (VT)",
        "subtitle": "Green Mountain NF, VT — Bare-Earth LiDAR of Pond Loop, Ridges & Trail Nooks",
        "center": (43.3685, -72.9565),
        "bbox": [-72.976, 43.354, -72.937, 43.383],
        "size": (640, 520),
    },
    {
        "id": "SEC-10_milwaukee_lake_park",
        "cl_id": "SEC-10",
        "Q": 14.0101,
        "book": "The Secret (1982)",
        "title": "Milwaukee Casque — Lake Park (Image 10 / Verse 8)",
        "subtitle": "Milwaukee, WI — North Point Lighthouse, Lion Bridges & Ravine Bluff LiDAR",
        "center": (43.0688, -87.8712),
        "bbox": [-87.884, 43.058, -87.858, 43.079],
        "size": (640, 520),
    },
    {
        "id": "TTI-02_fenn_box_taos_nm",
        "cl_id": "TTI-02",
        "Q": 13.7395,
        "book": "There's Treasure Inside (2024)",
        "title": "Forrest Fenn Box — Northern NM / Sangre de Cristo Corridor",
        "subtitle": "Carson NF, NM (Non-Yellowstone, Non-AR-Adjacent) — High-Relief Bare-Earth LiDAR",
        "center": (36.6850, -105.4250),
        "bbox": [-105.448, 36.668, -105.402, 36.702],
        "size": (640, 520),
    },
    {
        "id": "TTI-03_past_future_tahoe",
        "cl_id": "TTI-03",
        "Q": 13.1990,
        "book": "There's Treasure Inside (2024)",
        "title": "Past & Future Box — North Lake Tahoe / Incline Corridor",
        "subtitle": "Tahoe Basin (NV/CA) — Bare-Earth LiDAR of Rim Trails & Granite Outcrops",
        "center": (39.2420, -119.9520),
        "bbox": [-119.976, 39.224, -119.928, 39.260],
        "size": (640, 520),
    },
    {
        "id": "SEC-08_houston_hermann_park",
        "cl_id": "SEC-08",
        "Q": 12.9791,
        "book": "The Secret (1982)",
        "title": "Houston Casque — Hermann Park (Image 8 / Verse 1)",
        "subtitle": "Houston, TX — Miller Theatre Hill, Reflecting Pool & Miniature Train Micro-DEM",
        "center": (29.7185, -95.3895),
        "bbox": [-95.402, 29.708, -95.377, 29.729],
        "size": (640, 520),
    },
    {
        "id": "SEC-01_sf_golden_gate_park",
        "cl_id": "SEC-01",
        "Q": 12.4991,
        "book": "The Secret (1982)",
        "title": "San Francisco Casque — Golden Gate Park West (Image 1 / Verse 7)",
        "subtitle": "San Francisco, CA — Dutch Windmill, Stone Wall & Ocean Beach Bare-Earth LiDAR",
        "center": (37.7694, -122.4980),
        "bbox": [-122.515, 37.759, -122.481, 37.780],
        "size": (640, 520),
    },
]


def load_font(size: int) -> ImageFont.ImageFont:
    for p in [
        "/System/Library/Fonts/Supplemental/Menlo.ttc",
        "/System/Library/Fonts/SFNSMono.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf",
    ]:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def fetch_dem(bbox: List[float], size: Tuple[int, int]) -> Tuple[np.ndarray, str]:
    endpoints = [
        (USGS_3DEP_EXPORT, "USGS 3DEP Bare-Earth LiDAR", size),
        (USGS_3DEP_EXPORT, "USGS 3DEP Bare-Earth LiDAR", (512, 416)),
        (NOAA_DEM_EXPORT, "NOAA NCEI DEM Mosaic", (512, 416)),
    ]
    last_err: Exception | None = None
    for idx, (url, src, req_sz) in enumerate(endpoints):
        params = {
            "bbox": f"{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}",
            "bboxSR": "4326",
            "imageSR": "4326",
            "size": f"{req_sz[0]},{req_sz[1]}",
            "format": "tiff",
            "pixelType": "F32",
            "noData": "-9999",
            "f": "image",
        }
        try:
            r = requests.get(url, params=params, timeout=65)
            r.raise_for_status()
            im = Image.open(io.BytesIO(r.content))
            if im.size != size:
                im = im.resize(size, Image.Resampling.BILINEAR)
            arr = np.array(im, dtype=np.float32)
            arr = np.where((arr < -500) | (arr > 5500) | ~np.isfinite(arr), np.nan, arr)
            if np.isfinite(arr).sum() > 100:
                return arr, src
        except Exception as e:
            last_err = e
            print(f"  [retry {idx + 1}/{len(endpoints)}] {src} failed ({type(e).__name__}); retrying...")
            time.sleep(2.0 * (idx + 1))
    raise RuntimeError(f"DEM fetch failed: {last_err}")


def fetch_sat(bbox: List[float], size: Tuple[int, int]) -> Image.Image:
    r = requests.get(
        ESRI_IMAGERY_EXPORT,
        params={"bbox": f"{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}", "bboxSR": "4326", "imageSR": "4326", "size": f"{size[0]},{size[1]}", "format": "png", "f": "image"},
        timeout=60,
    )
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content)).convert("RGB")


def box_blur_2d(arr: np.ndarray, radius: int) -> np.ndarray:
    filled = np.where(np.isfinite(arr), arr, np.nanmedian(arr))
    padded = np.pad(filled, radius, mode="edge")
    csum_x = np.cumsum(padded, axis=1, dtype=np.float64)
    csum_x = np.pad(csum_x, ((0, 0), (1, 0)), mode="constant", constant_values=0.0)
    win = 2 * radius + 1
    blur_x = (csum_x[:, win:] - csum_x[:, :-win]) / win
    csum_y = np.cumsum(blur_x, axis=0, dtype=np.float64)
    csum_y = np.pad(csum_y, ((1, 0), (0, 0)), mode="constant", constant_values=0.0)
    return ((csum_y[win:, :] - csum_y[:-win, :]) / win).astype(np.float32)


def compute_panels(dem: np.ndarray, bbox: List[float]) -> Tuple[Image.Image, Image.Image, Image.Image, List[Dict[str, Any]], Dict[str, float]]:
    min_lon, min_lat, max_lon, max_lat = bbox
    h, w = dem.shape
    mid_lat = 0.5 * (min_lat + max_lat)
    dx_m = ((max_lon - min_lon) * 111320.0 * math.cos(math.radians(mid_lat))) / max(w - 1, 1)
    dy_m = ((max_lat - min_lat) * 110540.0) / max(h - 1, 1)
    filled = np.where(np.isfinite(dem), dem, np.nanmedian(dem))

    z_factor = max(2.5, min(6.0, dx_m / 2.2))
    gy, gx = np.gradient(filled * z_factor, dy_m, dx_m)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)
    hs_total = np.zeros_like(filled, dtype=np.float32)
    for az_deg, alt_deg, weight in [(225, 32, 0.25), (270, 32, 0.25), (315, 32, 0.30), (360, 32, 0.20)]:
        az, alt = math.radians(az_deg), math.radians(alt_deg)
        hs_total += weight * np.clip(np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect), 0.0, 1.0)
    lo, hi = float(np.percentile(hs_total, 2)), float(np.percentile(hs_total, 98))
    norm_hs = np.clip((hs_total - lo) / max(hi - lo, 1e-4), 0.0, 1.0)
    gray = np.clip(norm_hs * 255.0, 0, 255).astype(np.uint8)
    hs_img = Image.fromarray(np.stack([gray, gray, gray], axis=-1), mode="RGB")

    # Hypsometric
    elo, ehi = float(np.percentile(filled, 2)), float(np.percentile(filled, 98))
    t = np.clip((filled - elo) / max(ehi - elo, 0.5), 0.0, 1.0)
    stops = np.array([0.0, 0.25, 0.50, 0.75, 1.0])
    r = np.interp(t, stops, [22, 58, 174, 214, 248]).astype(np.uint8)
    g = np.interp(t, stops, [74, 142, 168, 118, 240]).astype(np.uint8)
    b = np.interp(t, stops, [112, 102, 82, 72, 228]).astype(np.uint8)
    hyp_img = Image.blend(hs_img, Image.fromarray(np.stack([r, g, b], axis=-1), mode="RGB"), alpha=0.56)

    # LRM
    lrm = 0.65 * (filled - box_blur_2d(filled, max(5, min(h, w) // 32))) + 0.35 * (filled - box_blur_2d(filled, max(12, min(h, w) // 14)))
    scale = max(float(np.percentile(np.abs(lrm), 97)), 0.30)
    nlrm = np.clip(lrm / scale, -1.0, 1.0)
    lr = np.where(nlrm >= 0, 24 + nlrm * 231, 24).astype(np.uint8)
    lg = np.where(nlrm >= 0, 30 + (1.0 - nlrm * 0.4) * nlrm * 185, 30 + (-nlrm) * 175).astype(np.uint8)
    lb = np.where(nlrm >= 0, 42 * (1.0 - nlrm), 42 + (-nlrm) * 213).astype(np.uint8)
    lrm_img = Image.fromarray(np.stack([lr, lg, lb], axis=-1), mode="RGB")

    anomalies: List[Dict[str, Any]] = []
    min_sep, margin = max(24, min(h, w) // 8), max(16, min(h, w) // 16)
    for kind in ("HIGH", "LOW"):
        work = lrm.copy()
        sent = -1e9 if kind == "HIGH" else 1e9
        work[:margin, :] = sent
        work[-margin:, :] = sent
        work[:, :margin] = sent
        work[:, -margin:] = sent
        for rank in range(1, 4):
            idx = int(np.argmax(work) if kind == "HIGH" else np.argmin(work))
            row, col = divmod(idx, w)
            val = float(work[row, col])
            if abs(val) < 0.15:
                break
            lat = max_lat - (row / max(h - 1, 1)) * (max_lat - min_lat)
            lon = min_lon + (col / max(w - 1, 1)) * (max_lon - min_lon)
            elev_m = float(filled[row, col])
            anomalies.append({
                "label": f"H{rank}" if kind == "HIGH" else f"L{rank}",
                "polarity": kind,
                "kind": "RIDGE/MOUND" if kind == "HIGH" else "BASIN/RAVINE",
                "lat": round(lat, 5),
                "lon": round(lon, 5),
                "row": int(row),
                "col": int(col),
                "elev_ft": round(elev_m * 3.28084, 1),
                "lrm_m": round(val, 2),
            })
            work[max(0, row - min_sep):min(h, row + min_sep + 1), max(0, col - min_sep):min(w, col + min_sep + 1)] = sent

    stats = {
        "min_elev_m": round(float(np.nanmin(filled)), 2),
        "max_elev_m": round(float(np.nanmax(filled)), 2),
        "relief_m": round(float(np.nanmax(filled) - np.nanmin(filled)), 2),
    }
    return hs_img, hyp_img, lrm_img, anomalies, stats


def draw_marks(img: Image.Image, bbox: List[float], center: Tuple[float, float], anomalies: List[Dict[str, Any]], show_a: bool) -> Image.Image:
    out = img.copy()
    d = ImageDraw.Draw(out)
    font = load_font(12)
    w, h = out.size
    min_lon, min_lat, max_lon, max_lat = bbox
    cx = int(((center[1] - min_lon) / (max_lon - min_lon)) * (w - 1))
    cy = int(((max_lat - center[0]) / (max_lat - min_lat)) * (h - 1))
    if 0 <= cx < w and 0 <= cy < h:
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), outline=(250, 204, 21), width=2)
        d.line((cx - 16, cy, cx - 5, cy), fill=(250, 204, 21), width=2)
        d.line((cx + 5, cy, cx + 16, cy), fill=(250, 204, 21), width=2)
        d.line((cx, cy - 16, cx, cy - 5), fill=(250, 204, 21), width=2)
        d.line((cx, cy + 5, cx, cy + 16), fill=(250, 204, 21), width=2)
    if show_a:
        for a in anomalies:
            x, y = a["col"], a["row"]
            col = (255, 105, 80) if a["polarity"] == "HIGH" else (56, 220, 255)
            d.ellipse((x - 6, y - 6, x + 6, y + 6), outline=col, width=2)
            d.rectangle((x + 8, y - 9, x + 30, y + 7), fill=(10, 15, 25))
            d.text((x + 10, y - 8), a["label"], fill=col, font=font)
    return out


def compose(target: Dict[str, Any], sat: Image.Image, hs: Image.Image, hyp: Image.Image, lrm: Image.Image, anomalies: List[Dict[str, Any]], stats: Dict[str, float], src: str) -> Image.Image:
    pw, ph = target["size"]
    pad, header_h, footer_h, lbl_h = 16, 74, 108, 26
    cw, ch = pw * 2 + pad * 3, header_h + (ph + lbl_h) * 2 + pad * 3 + footer_h
    canvas = Image.new("RGB", (cw, ch), (11, 15, 23))
    d = ImageDraw.Draw(canvas)
    d.rectangle((0, 0, cw, header_h), fill=(15, 23, 42))
    d.text((pad, 12), f"[{target['cl_id']}] {target['title']}  (Cl(16,4) Q = +{target['Q']:.4f})", fill=(250, 204, 21), font=load_font(20))
    d.text((pad, 42), f"{target['book']}  |  {target['subtitle']}  |  {src}", fill=(148, 163, 184), font=load_font(12))

    panels = [
        ("1. ESRI WORLD SATELLITE + PINPOINTS", draw_marks(sat, target["bbox"], target["center"], anomalies, True), pad, header_h + pad),
        ("2. BARE-EARTH LiDAR HILLSHADE (CANOPY STRIPPED)", draw_marks(hs, target["bbox"], target["center"], anomalies, False), pw + pad * 2, header_h + pad),
        (f"3. HYPSOMETRIC BARE-EARTH DEM ({stats['min_elev_m']}m to {stats['max_elev_m']}m | Relief {stats['relief_m']}m)", draw_marks(hyp, target["bbox"], target["center"], anomalies, False), pad, header_h + ph + lbl_h + pad * 2),
        ("4. LOCAL RELIEF ANOMALY MAP (RED=RIDGE/MOUND, CYAN=BASIN/RAVINE)", draw_marks(lrm, target["bbox"], target["center"], anomalies, True), pw + pad * 2, header_h + ph + lbl_h + pad * 2),
    ]
    for lbl, im, x, y in panels:
        d.rectangle((x, y, x + pw, y + lbl_h), fill=(30, 41, 59))
        d.text((x + 8, y + 6), lbl, fill=(56, 189, 248), font=load_font(12))
        canvas.paste(im, (x, y + lbl_h))

    # Clean 2-column x 3-row footer (zero overlap!)
    fy = ch - footer_h
    d.rectangle((0, fy, cw, ch), fill=(15, 23, 42))
    d.text((pad, fy + 8), "PINPOINT ANOMALY COORDINATES (YELLOW CROSSHAIR = PRIMARY Cl(16,4) ZONE):", fill=(248, 250, 252), font=load_font(12))
    col_w = (cw - pad * 2) // 2
    for i, a in enumerate(anomalies[:6]):
        col_i = 0 if a["polarity"] == "HIGH" else 1
        row_i = int(a["label"][1]) - 1
        txt_col = (255, 130, 100) if a["polarity"] == "HIGH" else (56, 220, 255)
        d.text(
            (pad + col_i * col_w, fy + 30 + row_i * 22),
            f"{a['label']} ({a['kind']:12s}): {a['lat']:+.5f}, {a['lon']:+.5f} | Elev {a['elev_ft']:6.1f} ft | LRM {a['lrm_m']:+.2f} m",
            fill=txt_col,
            font=load_font(12),
        )
    return canvas


def main() -> None:
    t0 = time.time()
    results, thumbs = [], []
    for idx, tgt in enumerate(TARGETS, start=1):
        print(f"[{idx}/{len(TARGETS)}] Scanning {tgt['cl_id']} — {tgt['title']}...")
        dem, src = fetch_dem(tgt["bbox"], tgt["size"])
        sat = fetch_sat(tgt["bbox"], tgt["size"])
        hs, hyp, lrm, anoms, stats = compute_panels(dem, tgt["bbox"])
        panel = compose(tgt, sat, hs, hyp, lrm, anoms, stats, src)
        fname = f"{tgt['id']}_4panel.png"
        fpath = OUT_DIR / fname
        panel.save(fpath, optimize=True)
        thumbs.append(fpath)
        results.append({**tgt, "dem_source": src, "stats": stats, "anomalies": anoms, "snapshot_file": fname})
        print(f"       Saved {fname} (relief={stats['relief_m']}m)")

    # Contact sheet
    tw, th, pad = 720, 580, 18
    sheet = Image.new("RGB", (2 * tw + 3 * pad, 3 * th + 4 * pad + 60), (9, 13, 20))
    ImageDraw.Draw(sheet).text((pad, 18), "DAXDA Cl(16,4) DUAL-BOOK TREASURE HUNT — TOP 6 ACTIVE UNFOUND LiDAR CONTACT SHEET", fill=(250, 204, 21), font=load_font(20))
    for i, p in enumerate(thumbs):
        r, c = divmod(i, 2)
        sheet.paste(Image.open(p).resize((tw, th), Image.Resampling.LANCZOS), (pad + c * (tw + pad), 60 + pad + r * (th + pad)))
    sheet_p = OUT_DIR / "treasure_books_contact_sheet.png"
    sheet.save(sheet_p, optimize=True)

    # HTML Gallery
    cards = []
    for r in results:
        rows = "".join(f"<tr><td><b>{a['label']}</b></td><td>{a['kind']}</td><td><code>{a['lat']:+.5f}, {a['lon']:+.5f}</code></td><td>{a['elev_ft']:.1f} ft</td><td>{a['lrm_m']:+.2f} m</td></tr>" for a in r["anomalies"])
        cards.append(f"<section class='card'><div class='head'><div><span class='tag'>{r['cl_id']} &middot; {r['book']} &middot; Q=+{r['Q']:.4f}</span><h2>{r['title']}</h2><p>{r['subtitle']}</p></div><a class='btn' href='{r['snapshot_file']}' target='_blank'>Full-Res PNG</a></div><a href='{r['snapshot_file']}' target='_blank'><img src='{r['snapshot_file']}' /></a><table><thead><tr><th>Pin</th><th>Class</th><th>Coordinates</th><th>Elevation</th><th>LRM</th></tr></thead><tbody>{rows}</tbody></table></section>")
    gal_p = OUT_DIR / "treasure_books_lidar_gallery.html"
    gal_p.write_text(
        f"<!DOCTYPE html><html><head><meta charset='utf-8'/><title>DAXDA Cl(16,4) Dual-Book LiDAR Gallery</title><style>body{{font-family:-apple-system,sans-serif;background:#0b0f17;color:#e2e8f0;max-width:1460px;margin:0 auto;padding:24px;}}h1{{color:#fbbf24;margin-bottom:6px;}}.card{{background:#111827;border:1px solid #1f2937;border-radius:12px;padding:18px;margin-bottom:24px;}}.head{{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:12px;}}.tag{{background:#1e293b;color:#38bdf8;font-size:11px;font-weight:700;padding:3px 9px;border-radius:999px;display:inline-block;margin-bottom:6px;}}.btn{{background:#f59e0b;color:#0f172a;font-weight:700;font-size:12px;padding:8px 14px;border-radius:8px;text-decoration:none;}}img{{width:100%;border-radius:8px;border:1px solid #334155;margin-bottom:12px;}}table{{width:100%;border-collapse:collapse;font-size:12px;}}th,td{{padding:6px 10px;border-bottom:1px solid #1f2937;text-align:left;}}code{{color:#fbbf24;}}</style></head><body><h1>DAXDA Cl(16,4) Dual-Book Treasure Hunt — Live Bare-Earth LiDAR Gallery</h1><p style='color:#94a3b8;margin-bottom:20px;'>Top 6 active unfound targets across <i>There's Treasure Inside (2024)</i> and <i>The Secret (1982)</i>.</p>{''.join(cards)}</body></html>",
        encoding="utf-8",
    )
    (OUT_DIR / "treasure_books_lidar_manifest.json").write_text(json.dumps({"elapsed_s": round(time.time() - t0, 2), "targets": results}, indent=2), encoding="utf-8")
    print(f"COMPLETE in {round(time.time() - t0, 2)}s | 6 4-Panel PNGs | Contact Sheet: {sheet_p}")


if __name__ == "__main__":
    main()
