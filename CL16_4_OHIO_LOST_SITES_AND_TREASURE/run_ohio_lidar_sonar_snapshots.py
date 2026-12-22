#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Ohio Bare-Earth LiDAR & Lake Erie Bathymetry/Sonar Snapshot Scanner
==================================================================================
Captures real USGS 3DEP 1m-class bare-earth LiDAR DEMs, Esri World Satellite Imagery,
and NOAA NCEI Great Lakes Bathymetry (sonar-style seafloor relief) for 10 top-ranked
Ohio lost sites & treasure corridors from the Cl(16,4) audit.

For every target, generates:
  1. High-resolution 4-panel PNG snapshot (Satellite | Bare-Earth LiDAR / Sonar Hillshade |
     Hypsometric Elevation/Depth DEM | Local Relief Model Pinpoint Anomaly Map)
  2. Exact pinpoint anomaly coordinates (lat, lon, elevation/depth, TPI prominence/incision)
  3. Master 10-target contact sheet PNG
  4. Interactive HTML Photo & Pinpoint Gallery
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
OUT_DIR = HERE / "outputs" / "lidar_sonar_snapshots"
OUT_DIR.mkdir(parents=True, exist_ok=True)

USGS_3DEP_EXPORT = (
    "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
)
NOAA_BATHY_DEM_EXPORT = (
    "https://gis.ngdc.noaa.gov/arcgis/rest/services/DEM_mosaics/DEM_all/ImageServer/exportImage"
)
NOAA_BATHY_HS_EXPORT = (
    "https://gis.ngdc.noaa.gov/arcgis/rest/services/DEM_mosaics/DEM_global_mosaic_hillshade/ImageServer/exportImage"
)
ESRI_IMAGERY_EXPORT = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export"
)

# 10 High-Priority Ohio Cl(16,4) Targets with tight micro-LiDAR / Bathymetry bounding boxes
SCAN_TARGETS: List[Dict[str, Any]] = [
    {
        "id": "OH-05_hopewell_scioto",
        "cl_id": "OH-05",
        "Q": 15.4702,
        "title": "Scioto Valley Hopewell Earthworks (Mound City & Hopeton)",
        "subtitle": "Ross County, OH — Bare-Earth LiDAR Exposes Geometric Enclosures & Mounds",
        "mode": "lidar",
        "center": (39.3765, -83.0035),
        "bbox": [-83.025, 39.358, -82.978, 39.394],
        "size": (640, 520),
    },
    {
        "id": "OH-18_ashtabula_gorge",
        "cl_id": "OH-18",
        "Q": 12.3428,
        "title": "Ashtabula River Gorge 1876 Train Disaster (OHIO-AU-TRAIN-01)",
        "subtitle": "Ashtabula County, OH — 76-ft Shale Gorge, Bridge Abutments & Scour Pocket",
        "mode": "lidar",
        "center": (41.8653, -80.7892),
        "bbox": [-80.802, 41.856, -80.776, 41.874],
        "size": (640, 520),
    },
    {
        "id": "OH-08_san_toy_ghost_town",
        "cl_id": "OH-08",
        "Q": 14.3189,
        "title": "San Toy Forested Coal-Boom Ghost Town (1902–1928)",
        "subtitle": "Perry County, OH — Canopy-Stripped Bare-Earth LiDAR of Vanished Town & Mine Cuts",
        "mode": "lidar",
        "center": (39.6280, -82.0620),
        "bbox": [-82.082, 39.613, -82.042, 39.643],
        "size": (640, 520),
    },
    {
        "id": "OH-06_tappan_submerged_town",
        "cl_id": "OH-06",
        "Q": 14.7487,
        "title": "Submerged Tappan Lake Ghost Town (Original Tappan Village)",
        "subtitle": "Harrison County, OH — Drowned 1938 Valley Basin, Road Approaches & Dam Relief",
        "mode": "lidar",
        "center": (40.3560, -81.2150),
        "bbox": [-81.242, 40.338, -81.188, 40.374],
        "size": (640, 520),
    },
    {
        "id": "OH-12_hanging_rock_vesuvius",
        "cl_id": "OH-12",
        "Q": 14.4262,
        "title": "Hanging Rock Iron Region — Vesuvius Furnace Gorge",
        "subtitle": "Lawrence County, OH — 1833 Stone Blast Furnace Basin & Appalachian Canopy Strip",
        "mode": "lidar",
        "center": (38.6105, -82.6305),
        "bbox": [-82.652, 38.594, -82.608, 38.627],
        "size": (640, 520),
    },
    {
        "id": "OH-04_ohio_erie_canal_roscoe",
        "cl_id": "OH-04",
        "Q": 14.2480,
        "title": "Ohio & Erie Canal Locks & Roscoe Basin (Coshocton)",
        "subtitle": "Coshocton County, OH — Bare-Earth Canal Prism, Turning Basins & Muskingum Fork",
        "mode": "lidar",
        "center": (40.2780, -81.8720),
        "bbox": [-81.894, 40.262, -81.850, 40.294],
        "size": (640, 520),
    },
    {
        "id": "OH-09_boston_mills_helltown",
        "cl_id": "OH-09",
        "Q": 13.7185,
        "title": "Boston Mills ('Helltown') & Cuyahoga Valley Estates",
        "subtitle": "Summit County, OH — Evacuated 1974 Village, Canal Locks & Ravine Terraces",
        "mode": "lidar",
        "center": (41.2620, -81.5580),
        "bbox": [-81.578, 41.247, -81.538, 41.277],
        "size": (640, 520),
    },
    {
        "id": "OH-11_fort_recovery_1791",
        "cl_id": "OH-11",
        "Q": 13.8830,
        "title": "Fort Recovery / 1791 St. Clair's Defeat Wabash Crossing",
        "subtitle": "Mercer County, OH — Wabash River Ford & 1791 Retreat Corridor Micro-DEM",
        "mode": "lidar",
        "center": (40.4120, -84.7790),
        "bbox": [-84.800, 40.397, -84.758, 40.427],
        "size": (640, 520),
    },
    {
        "id": "OH-10_buffington_island_1863",
        "cl_id": "OH-10",
        "Q": 13.4241,
        "title": "Buffington Island 1863 Morgan's Raid Ford & Bluffs",
        "subtitle": "Meigs County, OH — Civil War Cavalry Crossing, Island Shoals & Retreat Ravines",
        "mode": "lidar",
        "center": (38.9950, -81.7720),
        "bbox": [-81.800, 38.976, -81.744, 39.014],
        "size": (640, 520),
    },
    {
        "id": "OH-01_lake_erie_shipwreck_sonar",
        "cl_id": "OH-01",
        "Q": 15.0229,
        "title": "Lake Erie 'Shipwreck Alley' Bathymetry & Sonar Relief",
        "subtitle": "Erie / Ottawa Offshore, OH — NOAA Bathymetric Seafloor Relief (Vermilion–Bass Islands)",
        "mode": "sonar",
        "center": (41.5850, -82.3200),
        "bbox": [-82.950, 41.360, -81.850, 41.880],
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


def fetch_dem(bbox: List[float], size: Tuple[int, int], mode: str) -> Tuple[np.ndarray, str]:
    """Fetch real USGS 3DEP F32 DEM (land LiDAR) or NOAA NCEI Bathymetry F32 DEM (Lake Erie sonar) with retries."""
    endpoints = (
        [
            (NOAA_BATHY_DEM_EXPORT, "NOAA NCEI Bathymetry DEM", size),
            (NOAA_BATHY_DEM_EXPORT, "NOAA NCEI Bathymetry DEM", (512, 416)),
            (USGS_3DEP_EXPORT, "USGS 3DEP Elevation", (512, 416)),
        ]
        if mode == "sonar"
        else [
            (USGS_3DEP_EXPORT, "USGS 3DEP Bare-Earth LiDAR", size),
            (USGS_3DEP_EXPORT, "USGS 3DEP Bare-Earth LiDAR", (512, 416)),
            (USGS_3DEP_EXPORT, "USGS 3DEP Bare-Earth LiDAR", (448, 364)),
            (NOAA_BATHY_DEM_EXPORT, "NOAA NCEI DEM Mosaic", (512, 416)),
        ]
    )
    last_err: Exception | None = None
    for attempt_idx, (url, source, req_size) in enumerate(endpoints):
        params = {
            "bbox": f"{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}",
            "bboxSR": "4326",
            "imageSR": "4326",
            "size": f"{req_size[0]},{req_size[1]}",
            "format": "tiff",
            "pixelType": "F32",
            "noData": "-9999",
            "f": "image",
        }
        try:
            r = requests.get(url, params=params, timeout=65)
            r.raise_for_status()
            img = Image.open(io.BytesIO(r.content))
            if img.size != size:
                img = img.resize(size, Image.Resampling.BILINEAR)
            arr = np.array(img, dtype=np.float32)
            arr = np.where((arr < -500) | (arr > 5000) | ~np.isfinite(arr), np.nan, arr)
            if np.isfinite(arr).sum() > 100:
                return arr, source
        except Exception as e:
            last_err = e
            print(f"  [retry {attempt_idx + 1}/{len(endpoints)}] {source} failed ({type(e).__name__}); retrying...")
            time.sleep(2.0 * (attempt_idx + 1))

    raise RuntimeError(f"All DEM endpoints failed for bbox {bbox}: {last_err}")


def fetch_esri_satellite(bbox: List[float], size: Tuple[int, int]) -> Image.Image:
    params = {
        "bbox": f"{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}",
        "bboxSR": "4326",
        "imageSR": "4326",
        "size": f"{size[0]},{size[1]}",
        "format": "png",
        "f": "image",
    }
    r = requests.get(ESRI_IMAGERY_EXPORT, params=params, timeout=60)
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
    blur_xy = (csum_y[win:, :] - csum_y[:-win, :]) / win
    return blur_xy.astype(np.float32)


def compute_multidir_hillshade(dem: np.ndarray, bbox: List[float], mode: str) -> Image.Image:
    """Compute crisp 4-azimuth multi-directional hillshade (amber-cyan sonar palette for Lake Erie, grayscale for LiDAR)."""
    min_lon, min_lat, max_lon, max_lat = bbox
    h, w = dem.shape
    mid_lat = 0.5 * (min_lat + max_lat)
    dx_m = ((max_lon - min_lon) * 111320.0 * math.cos(math.radians(mid_lat))) / max(w - 1, 1)
    dy_m = ((max_lat - min_lat) * 110540.0) / max(h - 1, 1)
    filled = np.where(np.isfinite(dem), dem, np.nanmedian(dem))

    # Stronger vertical exaggeration for subtle Ohio micro-relief & flat Lake Erie bathymetry
    z_factor = 45.0 if mode == "sonar" else max(2.8, min(6.5, dx_m / 2.2))
    gy, gx = np.gradient(filled * z_factor, dy_m, dx_m)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)

    hs_total = np.zeros_like(filled, dtype=np.float32)
    for az_deg, alt_deg, weight in [(225, 32, 0.25), (270, 32, 0.25), (315, 32, 0.30), (360, 32, 0.20)]:
        az = math.radians(az_deg)
        alt = math.radians(alt_deg)
        hs = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
        hs_total += weight * np.clip(hs, 0.0, 1.0)

    # Stretch contrast slightly for micro-features
    lo, hi = float(np.percentile(hs_total, 2)), float(np.percentile(hs_total, 98))
    norm = np.clip((hs_total - lo) / max(hi - lo, 1e-4), 0.0, 1.0)

    if mode == "sonar":
        # Side-scan sonar amber/gold-on-deep-navy acoustic backscatter aesthetic
        r = np.clip(norm * 245.0, 0, 255).astype(np.uint8)
        g = np.clip((norm ** 1.15) * 195.0, 0, 255).astype(np.uint8)
        b = np.clip(28.0 + (1.0 - norm) * 45.0, 0, 255).astype(np.uint8)
        return Image.fromarray(np.stack([r, g, b], axis=-1), mode="RGB")

    gray = np.clip(norm * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(np.stack([gray, gray, gray], axis=-1), mode="RGB")


def compute_hypsometric_panel(dem: np.ndarray, hs_img: Image.Image, mode: str) -> Image.Image:
    filled = np.where(np.isfinite(dem), dem, np.nanmedian(dem))
    lo, hi = float(np.percentile(filled, 2)), float(np.percentile(filled, 98))
    t = np.clip((filled - lo) / max(hi - lo, 0.5), 0.0, 1.0)

    if mode == "sonar":
        # Deep bathymetry indigo -> cyan -> emerald -> coastal sand
        stops = np.array([0.0, 0.25, 0.55, 0.80, 1.0])
        cr = np.array([8, 16, 26, 95, 220], dtype=np.float32)
        cg = np.array([24, 72, 148, 195, 210], dtype=np.float32)
        cb = np.array([78, 148, 196, 168, 160], dtype=np.float32)
    else:
        # Terrain ramp: deep valley teal -> green -> gold -> terracotta -> peak cream
        stops = np.array([0.0, 0.25, 0.50, 0.75, 1.0])
        cr = np.array([22, 58, 174, 214, 248], dtype=np.float32)
        cg = np.array([74, 142, 168, 118, 240], dtype=np.float32)
        cb = np.array([112, 102, 82, 72, 228], dtype=np.float32)

    r = np.interp(t, stops, cr).astype(np.uint8)
    g = np.interp(t, stops, cg).astype(np.uint8)
    b = np.interp(t, stops, cb).astype(np.uint8)
    tint = Image.fromarray(np.stack([r, g, b], axis=-1), mode="RGB")
    return Image.blend(hs_img, tint, alpha=0.56)


def compute_lrm_and_anomalies(
    dem: np.ndarray, bbox: List[float], mode: str
) -> Tuple[Image.Image, List[Dict[str, Any]], Dict[str, float]]:
    """Compute Local Relief Model (LRM / TPI) heatmap and pinpoint top 3 high + top 3 low anomalies."""
    min_lon, min_lat, max_lon, max_lat = bbox
    h, w = dem.shape
    filled = np.where(np.isfinite(dem), dem, np.nanmedian(dem))

    # Multi-scale Local Relief Model (reveals foundations, mounds, trenches, scour pockets)
    smooth_fine = box_blur_2d(filled, radius=max(5, min(h, w) // 32))
    smooth_med = box_blur_2d(filled, radius=max(12, min(h, w) // 14))
    lrm = 0.65 * (filled - smooth_fine) + 0.35 * (filled - smooth_med)

    scale = max(float(np.percentile(np.abs(lrm), 97)), 0.35)
    norm = np.clip(lrm / scale, -1.0, 1.0)

    # Diverging colormap: deep cyan/blue (depressions/scours/canals) -> dark slate (flat) -> bright gold/red (mounds/walls/ridges)
    r = np.where(norm >= 0, 24 + norm * 231, 24 + (1.0 + norm) * 0).astype(np.uint8)
    g = np.where(norm >= 0, 30 + (1.0 - norm * 0.4) * norm * 185, 30 + (-norm) * 175).astype(np.uint8)
    b = np.where(norm >= 0, 42 * (1.0 - norm), 42 + (-norm) * 213).astype(np.uint8)
    lrm_img = Image.fromarray(np.stack([r, g, b], axis=-1), mode="RGB")

    # Pick top 3 positive (mounds/ridges/shoals) and top 3 negative (scours/pits/canals/basins)
    anomalies: List[Dict[str, Any]] = []
    min_sep = max(24, min(h, w) // 8)
    margin = max(16, min(h, w) // 16)

    def pick(kind: str, count: int = 3) -> None:
        work = lrm.copy()
        sentinel = -1e9 if kind == "HIGH" else 1e9
        work[:margin, :] = sentinel
        work[-margin:, :] = sentinel
        work[:, :margin] = sentinel
        work[:, -margin:] = sentinel
        for rank in range(1, count + 1):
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
                "kind": ("SHOAL / RIDGE" if mode == "sonar" else "MOUND / WALL / RIDGE")
                if kind == "HIGH"
                else ("SCOUR / BASIN" if mode == "sonar" else "PIT / CANAL / GORGE"),
                "lat": round(lat, 5),
                "lon": round(lon, 5),
                "row": int(row),
                "col": int(col),
                "elev_m": round(elev_m, 2),
                "elev_ft": round(elev_m * 3.28084, 1),
                "lrm_m": round(val, 2),
            })
            r0, r1 = max(0, row - min_sep), min(h, row + min_sep + 1)
            c0, c1 = max(0, col - min_sep), min(w, col + min_sep + 1)
            work[r0:r1, c0:c1] = sentinel

    pick("HIGH", 3)
    pick("LOW", 3)

    stats = {
        "min_elev_m": round(float(np.nanmin(filled)), 2),
        "max_elev_m": round(float(np.nanmax(filled)), 2),
        "relief_m": round(float(np.nanmax(filled) - np.nanmin(filled)), 2),
        "lrm_p97_m": round(scale, 2),
    }
    return lrm_img, anomalies, stats


def draw_pinpoints(
    img: Image.Image,
    bbox: List[float],
    center: Tuple[float, float],
    anomalies: List[Dict[str, Any]],
    show_anomalies: bool = True,
) -> Image.Image:
    out = img.copy()
    draw = ImageDraw.Draw(out)
    font = load_font(12)
    w, h = out.size
    min_lon, min_lat, max_lon, max_lat = bbox

    # Draw primary Cl(16,4) target crosshair
    cx = int(((center[1] - min_lon) / (max_lon - min_lon)) * (w - 1))
    cy = int(((max_lat - center[0]) / (max_lat - min_lat)) * (h - 1))
    if 0 <= cx < w and 0 <= cy < h:
        draw.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), outline=(250, 204, 21), width=2)
        draw.line((cx - 16, cy, cx - 5, cy), fill=(250, 204, 21), width=2)
        draw.line((cx + 5, cy, cx + 16, cy), fill=(250, 204, 21), width=2)
        draw.line((cx, cy - 16, cx, cy - 5), fill=(250, 204, 21), width=2)
        draw.line((cx, cy + 5, cx, cy + 16), fill=(250, 204, 21), width=2)

    if show_anomalies:
        for a in anomalies:
            x, y = a["col"], a["row"]
            col = (255, 105, 80) if a["polarity"] == "HIGH" else (56, 220, 255)
            draw.ellipse((x - 6, y - 6, x + 6, y + 6), outline=col, width=2)
            draw.rectangle((x + 8, y - 9, x + 30, y + 7), fill=(10, 15, 25))
            draw.text((x + 10, y - 8), a["label"], fill=col, font=font)
    return out


def compose_4panel_snapshot(
    target: Dict[str, Any],
    sat_img: Image.Image,
    hs_img: Image.Image,
    hyp_img: Image.Image,
    lrm_img: Image.Image,
    anomalies: List[Dict[str, Any]],
    stats: Dict[str, float],
    dem_source: str,
) -> Image.Image:
    pw, ph = target["size"]
    pad = 16
    header_h = 74
    footer_h = 84
    panel_label_h = 26

    canvas_w = pw * 2 + pad * 3
    canvas_h = header_h + (ph + panel_label_h) * 2 + pad * 3 + footer_h
    canvas = Image.new("RGB", (canvas_w, canvas_h), (11, 15, 23))
    draw = ImageDraw.Draw(canvas)

    f_title = load_font(20)
    f_sub = load_font(13)
    f_lbl = load_font(13)
    f_foot = load_font(11)

    # Header bar
    draw.rectangle((0, 0, canvas_w, header_h), fill=(15, 23, 42))
    draw.text((pad, 12), f"[{target['cl_id']}] {target['title']}  (Cl(16,4) Q = +{target['Q']:.4f})", fill=(250, 204, 21), font=f_title)
    draw.text(
        (pad, 42),
        f"{target['subtitle']}  |  Center: {target['center'][0]:+.4f}, {target['center'][1]:+.4f}  |  Source: {dem_source}",
        fill=(148, 163, 184),
        font=f_sub,
    )

    sat_marked = draw_pinpoints(sat_img, target["bbox"], target["center"], anomalies, show_anomalies=True)
    hs_marked = draw_pinpoints(hs_img, target["bbox"], target["center"], anomalies, show_anomalies=False)
    hyp_marked = draw_pinpoints(hyp_img, target["bbox"], target["center"], anomalies, show_anomalies=False)
    lrm_marked = draw_pinpoints(lrm_img, target["bbox"], target["center"], anomalies, show_anomalies=True)

    is_sonar = target["mode"] == "sonar"
    panels = [
        ("1. ESRI WORLD SATELLITE + PINPOINTS", sat_marked, pad, header_h + pad),
        (
            "2. LAKE ERIE SONAR-STYLE BATHYMETRIC RELIEF" if is_sonar else "2. BARE-EARTH LiDAR HILLSHADE (CANOPY STRIPPED)",
            hs_marked,
            pw + pad * 2,
            header_h + pad,
        ),
        (
            f"3. BATHYMETRIC DEPTH DEM ({stats['min_elev_m']}m to {stats['max_elev_m']}m)"
            if is_sonar
            else f"3. HYPSOMETRIC BARE-EARTH DEM ({stats['min_elev_m']}m to {stats['max_elev_m']}m | Relief {stats['relief_m']}m)",
            hyp_marked,
            pad,
            header_h + ph + panel_label_h + pad * 2,
        ),
        (
            "4. LOCAL RELIEF ANOMALY MAP (RED=SHOAL/RIDGE, CYAN=SCOUR/BASIN)"
            if is_sonar
            else "4. LOCAL RELIEF ANOMALY MAP (RED=MOUND/WALL, CYAN=PIT/CANAL/GORGE)",
            lrm_marked,
            pw + pad * 2,
            header_h + ph + panel_label_h + pad * 2,
        ),
    ]

    for lbl, im, x, y in panels:
        draw.rectangle((x, y, x + pw, y + panel_label_h), fill=(30, 41, 59))
        draw.text((x + 8, y + 6), lbl, fill=(56, 189, 248), font=f_lbl)
        canvas.paste(im, (x, y + panel_label_h))
        draw.rectangle((x, y, x + pw, y + panel_label_h + ph), outline=(51, 65, 85), width=1)

    # Footer pinpoint coordinates table
    fy = canvas_h - footer_h
    draw.rectangle((0, fy, canvas_w, canvas_h), fill=(15, 23, 42))
    draw.text((pad, fy + 8), "PINPOINT ANOMALY COORDINATES (YELLOW CROSSHAIR = PRIMARY Cl(16,4) TARGET):", fill=(248, 250, 252), font=f_lbl)
    col_w = (canvas_w - pad * 2) // 3
    for i, a in enumerate(anomalies[:6]):
        cx_t = pad + (i % 3) * col_w
        cy_t = fy + 30 + (i // 3) * 22
        txt_col = (255, 130, 100) if a["polarity"] == "HIGH" else (56, 220, 255)
        draw.text(
            (cx_t, cy_t),
            f"{a['label']} ({a['kind']}): {a['lat']:+.5f}, {a['lon']:+.5f} | Elev {a['elev_ft']:.0f}ft | LRM {a['lrm_m']:+.2f}m",
            fill=txt_col,
            font=f_foot,
        )

    return canvas


def build_contact_sheet(thumb_entries: List[Tuple[str, pathlib.Path]]) -> pathlib.Path:
    cols = 2
    rows = math.ceil(len(thumb_entries) / cols)
    tw, th = 720, 560
    pad = 18
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad + 60), (9, 13, 20))
    draw = ImageDraw.Draw(sheet)
    draw.text((pad, 18), "DAXDA Cl(16,4) OHIO BARE-EARTH LiDAR & LAKE ERIE SONAR — 10-TARGET MASTER CONTACT SHEET", fill=(250, 204, 21), font=load_font(22))
    for i, (_, p) in enumerate(thumb_entries):
        im = Image.open(p).resize((tw, th), Image.Resampling.LANCZOS)
        r, c = divmod(i, cols)
        sheet.paste(im, (pad + c * (tw + pad), 60 + pad + r * (th + pad)))
    out_p = OUT_DIR / "ohio_master_contact_sheet.png"
    sheet.save(out_p, optimize=True)
    return out_p


def build_html_gallery(results: List[Dict[str, Any]]) -> pathlib.Path:
    cards = []
    for r in results:
        anom_rows = "".join(
            f"<tr><td><b>{a['label']}</b></td><td>{a['kind']}</td><td><code>{a['lat']:+.5f}, {a['lon']:+.5f}</code></td><td>{a['elev_ft']:.0f} ft ({a['elev_m']} m)</td><td>{a['lrm_m']:+.2f} m</td></tr>"
            for a in r["anomalies"]
        )
        cards.append(f"""
        <section class="card" id="{r['id']}">
          <div class="card-head">
            <div>
              <span class="tag">{r['cl_id']} &middot; Cl(16,4) Q = +{r['Q']:.4f} &middot; {r['mode'].upper()}</span>
              <h2>{r['title']}</h2>
              <p>{r['subtitle']} &middot; Center: <code>{r['center'][0]:+.4f}, {r['center'][1]:+.4f}</code> &middot; Source: {r['dem_source']}</p>
            </div>
            <a class="btn" href="{r['snapshot_file']}" target="_blank">Open Full-Res PNG</a>
          </div>
          <a href="{r['snapshot_file']}" target="_blank"><img src="{r['snapshot_file']}" alt="{r['title']}" loading="lazy" /></a>
          <table>
            <thead><tr><th>Pin</th><th>Anomaly Class</th><th>Exact Coordinates (Lat, Lon)</th><th>Elevation / Depth</th><th>Local Relief (LRM)</th></tr></thead>
            <tbody>{anom_rows}</tbody>
          </table>
        </section>
        """)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>DAXDA Cl(16,4) Ohio Bare-Earth LiDAR &amp; Sonar Snapshot Gallery</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0b0f17; color: #e2e8f0; padding: 24px; max-width: 1460px; margin: 0 auto; }}
    header {{ margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid #1e293b; }}
    header h1 {{ color: #fbbf24; font-size: 24px; margin-bottom: 6px; }}
    header p {{ color: #94a3b8; font-size: 14px; }}
    .card {{ background: #111827; border: 1px solid #1f2937; border-radius: 12px; padding: 18px; margin-bottom: 26px; }}
    .card-head {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; margin-bottom: 14px; }}
    .tag {{ display: inline-block; background: #1e293b; color: #38bdf8; font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 999px; margin-bottom: 6px; }}
    .card h2 {{ font-size: 18px; color: #f8fafc; margin-bottom: 4px; }}
    .card p {{ font-size: 12px; color: #94a3b8; }}
    .btn {{ background: #f59e0b; color: #0f172a; font-weight: 700; font-size: 12px; padding: 8px 14px; border-radius: 8px; text-decoration: none; white-space: nowrap; }}
    img {{ width: 100%; border-radius: 8px; border: 1px solid #334155; display: block; margin-bottom: 12px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 12px; }}
    th, td {{ text-align: left; padding: 6px 10px; border-bottom: 1px solid #1f2937; }}
    th {{ color: #94a3b8; font-weight: 600; background: #0f172a; }}
    code {{ color: #fbbf24; }}
  </style>
</head>
<body>
  <header>
    <h1>DAXDA Cl(16,4) Ohio Bare-Earth LiDAR &amp; Lake Erie Sonar Snapshot Gallery</h1>
    <p>10 real USGS 3DEP bare-earth LiDAR &amp; NOAA Lake Erie bathymetric 4-panel scans with Local Relief Model (LRM) pinpoint anomaly coordinates.</p>
  </header>
  {''.join(cards)}
</body>
</html>
"""
    out_p = OUT_DIR / "ohio_lidar_sonar_gallery.html"
    out_p.write_text(html, encoding="utf-8")
    return out_p


def main() -> None:
    t0 = time.time()
    results: List[Dict[str, Any]] = []
    thumbs: List[Tuple[str, pathlib.Path]] = []

    for idx, target in enumerate(SCAN_TARGETS, start=1):
        print(f"[{idx:2d}/{len(SCAN_TARGETS)}] Scanning {target['cl_id']} — {target['title']} ({target['mode']})...")
        dem, dem_source = fetch_dem(target["bbox"], target["size"], target["mode"])
        sat = fetch_esri_satellite(target["bbox"], target["size"])
        hs = compute_multidir_hillshade(dem, target["bbox"], target["mode"])
        hyp = compute_hypsometric_panel(dem, hs, target["mode"])
        lrm, anomalies, stats = compute_lrm_and_anomalies(dem, target["bbox"], target["mode"])

        panel = compose_4panel_snapshot(target, sat, hs, hyp, lrm, anomalies, stats, dem_source)
        snap_name = f"{target['id']}_4panel.png"
        snap_path = OUT_DIR / snap_name
        panel.save(snap_path, optimize=True)
        thumbs.append((target["id"], snap_path))

        results.append({
            "id": target["id"],
            "cl_id": target["cl_id"],
            "Q": target["Q"],
            "title": target["title"],
            "subtitle": target["subtitle"],
            "mode": target["mode"],
            "center": list(target["center"]),
            "bbox": target["bbox"],
            "dem_source": dem_source,
            "stats": stats,
            "anomalies": anomalies,
            "snapshot_file": snap_name,
        })
        print(f"       Saved {snap_name} ({len(anomalies)} pinpoints | relief={stats['relief_m']}m)")

    sheet_path = build_contact_sheet(thumbs)
    gallery_path = build_html_gallery(results)

    manifest = {
        "engine": "DAXDA Cl(16,4) Ohio Bare-Earth LiDAR & Sonar Snapshot Scanner",
        "elapsed_s": round(time.time() - t0, 2),
        "total_targets": len(results),
        "total_pinpoints": sum(len(r["anomalies"]) for r in results),
        "contact_sheet": sheet_path.name,
        "gallery_html": gallery_path.name,
        "targets": results,
    }
    manifest_path = OUT_DIR / "ohio_lidar_sonar_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print("=" * 88)
    print(f"COMPLETE in {manifest['elapsed_s']}s | {manifest['total_targets']} 4-Panel PNGs | {manifest['total_pinpoints']} Pinpoints")
    print(f"Contact Sheet: {sheet_path}")
    print(f"HTML Gallery:  {gallery_path}")
    print("=" * 88)


if __name__ == "__main__":
    main()
