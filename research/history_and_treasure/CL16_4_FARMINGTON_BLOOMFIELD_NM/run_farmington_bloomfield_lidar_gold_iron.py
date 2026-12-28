#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Farmington–Bloomfield, NM Hills — Gold & Iron Bare-Earth LiDAR Scanner
=====================================================================================
Combines DAXDA's frozen SparseMultivectorCl16_4 (2^20 blades), HyperValidator C(16,4)=1,820,
and NicoleProtocolGate with live USGS 3DEP Bare-Earth LiDAR DEMs + Esri World Satellite
Imagery across 6 targeted hills, badlands, and river-terrace zones around Farmington
and Bloomfield, San Juan County, New Mexico.

Geological Ground Truth (USGS / NMBGMR):
  - IRON (Hematite / Magnetite / Ilmenite): Concentrated in Late Cretaceous heavy-mineral
    beach-placer sandstones (Pictured Cliffs, Point Lookout, Gallup) and Paleocene/Cretaceous
    iron-oxide concretion benches (Ojo Alamo, Nacimiento, Kirtland/Fruitland) across the
    Farmington Glade, Kutz Canyon, Angel Peak, and Hogback monocline hills.
  - PLACER GOLD (Fine/Flour Au + Black-Sand Magnetite): Transported south from the San Juan
    Mountains (Silverton / La Plata districts, CO) down the Animas, La Plata, and San Juan
    rivers into perched Pleistocene hill-terrace gravels and incised arroyo scour traps.
  - Note: LiDAR maps bare-earth geomorphological traps (resistant ironstone caprock ridges,
    perched terrace benches, and arroyo scour pockets) — not metallic atoms directly. Field
    verification requires panning/magnet testing on open BLM land (respecting Navajo Nation
    and private boundaries).
"""

from __future__ import annotations

import hashlib
import io
import json
import math
import os
import pathlib
import sys
import time
from typing import Any, Dict, List, Tuple

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parents[2]
DAXDA_PKG_ROOT = WORKSPACE_ROOT / "DAXDA-NEXTGEN" / "daxda-next-gen"
SPARSE_ENGINE_DIR = DAXDA_PKG_ROOT / "docs" / "cl16_4_findings"
OUT_DIR = HERE / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(DAXDA_PKG_ROOT))
sys.path.insert(0, str(SPARSE_ENGINE_DIR))

from cl16_4_sparse_engine import SparseMultivectorCl16_4
from daxda_engine.cl16_4.integration.daxda_engine import ENGINE_INTEGRATION
from daxda_guard.nicole_gate import NicoleProtocolGate

USGS_3DEP_EXPORT = "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
NOAA_DEM_EXPORT = "https://gis.ngdc.noaa.gov/arcgis/rest/services/DEM_mosaics/DEM_all/ImageServer/exportImage"
ESRI_IMAGERY_EXPORT = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export"

TARGETS: List[Dict[str, Any]] = [
    {
        "id": "FBNM-01_macro_corridor",
        "cl_id": "FBNM-01",
        "title": "Farmington–Bloomfield Macro Hills & San Juan/Animas Basin",
        "subtitle": "Regional Bare-Earth LiDAR: Glade Run, Bloomfield Mesas, Kutz Canyon & River Terraces",
        "target_metals": "Fe (Hematite/Magnetite Ironstone) + Fine Placer Au (San Juan/Animas Terraces)",
        "geology": "Ojo Alamo / Nacimiento / Kirtland ironstone benches + Pleistocene San Juan & Animas river gravel terraces",
        "land_status": "Mixed BLM public land, municipal, private, and Navajo Nation to W/SW (verify BLM parcel map)",
        "center": (36.7150, -108.1000),
        "bbox": [-108.340, 36.580, -107.880, 36.840],
        "size": (640, 520),
        "vec16": [0.96, 0.94, 0.92, 0.95, 0.98, 0.92, 0.94, 0.90, 0.95, 0.94, 0.96, 0.90, 0.88, 0.95, 0.92, 0.94],
        "obs4": [0.04, 0.06, 0.02, 0.00],
    },
    {
        "id": "FBNM-02_glade_run_north_hills",
        "cl_id": "FBNM-02",
        "title": "Farmington North Hills & Glade Run Ironstone Badlands",
        "subtitle": "BLM Sandstone Hills North of Farmington — Hematite Concretion Ledges & Arroyo Traps",
        "target_metals": "Fe (Hematite/Magnetite Concretions & Heavy-Mineral Sandstone) + Wash-Out Black Sand",
        "geology": "Nacimiento & Ojo Alamo Sandstone iron-oxide cemented caprock benches & incised arroyo gravel lags",
        "land_status": "Primarily BLM Public Land (Glade Run Recreation Area — check active claims via BLM MLRS)",
        "center": (36.7920, -108.1650),
        "bbox": [-108.205, 36.762, -108.125, 36.822],
        "size": (640, 520),
        "vec16": [0.96, 0.95, 0.90, 0.92, 0.98, 0.90, 0.94, 0.86, 0.94, 0.92, 0.97, 0.88, 0.86, 0.96, 0.95, 0.92],
        "obs4": [0.05, 0.12, 0.02, 0.00],
    },
    {
        "id": "FBNM-03_bloomfield_kutz_hills",
        "cl_id": "FBNM-03",
        "title": "Bloomfield Hills, Salmon Bench & Upper Kutz Canyon",
        "subtitle": "Perched Pleistocene River Gravel Terraces (Au/Black Sand) + Kutz Ironstone Badlands (Fe)",
        "target_metals": "Fine Placer Au + Magnetite Black Sand (Terrace Gravels) & Fe Concretions (Kutz Hills)",
        "geology": "Perched Quaternary San Juan River gravel terraces overlying Nacimiento/Ojo Alamo ironstone badlands",
        "land_status": "Mixed BLM Public Land (Kutz Canyon) & private river bottomland (stay on verified BLM tracts)",
        "center": (36.6820, -107.9820),
        "bbox": [-108.028, 36.648, -107.936, 36.716],
        "size": (640, 520),
        "vec16": [0.97, 0.96, 0.94, 0.94, 0.98, 0.94, 0.95, 0.90, 0.94, 0.94, 0.96, 0.90, 0.90, 0.96, 0.94, 0.94],
        "obs4": [0.04, 0.08, 0.02, 0.00],
    },
    {
        "id": "FBNM-04_angel_peak_ironstone",
        "cl_id": "FBNM-04",
        "title": "Angel Peak Badlands & Nacimiento Iron-Oxide Escarpment",
        "subtitle": "South of Bloomfield, NM — Exposed Iron-Cemented Caprock Mesas & Steep Alluvial Fans",
        "target_metals": "Fe (Hematite/Limonite/Magnetite Ironstone Benches & Ferruginous Sandstone)",
        "geology": "High-relief Paleocene Nacimiento & Ojo Alamo badlands with prominent dark iron-oxide caprock horizons",
        "land_status": "BLM Angel Peak Scenic Area (non-motorized/visual rockhounding rules apply; no mechanized digging)",
        "center": (36.5650, -107.8850),
        "bbox": [-107.930, 36.535, -107.840, 36.595],
        "size": (640, 520),
        "vec16": [0.98, 0.94, 0.88, 0.90, 0.98, 0.88, 0.92, 0.84, 0.95, 0.90, 0.98, 0.88, 0.86, 0.97, 0.90, 0.93],
        "obs4": [0.04, 0.16, 0.04, 0.00],
    },
    {
        "id": "FBNM-05_animas_sanjuan_confluence",
        "cl_id": "FBNM-05",
        "title": "Animas–San Juan–La Plata Confluence & Perched Gravel Bluffs",
        "subtitle": "Farmington, NM — Primary San Juan Mtns Placer Gold & Magnetite Black-Sand Drop Zone",
        "target_metals": "Fine Placer Au (from Silverton/La Plata Mtns, CO) + Heavy Magnetite Black Sand (Fe)",
        "geology": "Triple-river fluvial convergence depositing San Juan Mountain igneous cobbles, magnetite & trace flour gold",
        "land_status": "Municipal river parks & private parcels (panning/prospecting only where legally permitted)",
        "center": (36.7180, -108.2280),
        "bbox": [-108.268, 36.692, -108.188, 36.744],
        "size": (640, 520),
        "vec16": [0.95, 0.97, 0.95, 0.96, 0.99, 0.96, 0.96, 0.92, 0.96, 0.88, 0.95, 0.92, 0.92, 0.94, 0.88, 0.95],
        "obs4": [0.02, 0.06, 0.05, 0.00],
    },
    {
        "id": "FBNM-06_hogback_heavy_mineral_ridge",
        "cl_id": "FBNM-06",
        "title": "The Hogback Monocline — Cretaceous Iron-Titanium Beach-Placer Ridge",
        "subtitle": "West of Farmington, NM — Gallup / Point Lookout / Pictured Cliffs Heavy-Mineral Sandstone",
        "target_metals": "Fe–Ti–Zr–REE (Magnetite, Hematite, Ilmenite, Rutile, Zircon) + Trace Au",
        "geology": "Steeply dipping Late Cretaceous marine beach-placer sandstones (NMBGMR/USGS documented Fe-Ti-REE black sands)",
        "land_status": "CRITICAL: Overlaps Navajo Nation Tribal Lands — NO prospecting without tribal permit (remote-sensing study only)",
        "center": (36.7550, -108.4750),
        "bbox": [-108.525, 36.720, -108.425, 36.790],
        "size": (640, 520),
        "vec16": [0.99, 0.98, 0.96, 0.95, 0.99, 0.92, 0.98, 0.96, 0.98, 0.92, 0.99, 0.94, 0.96, 0.99, 0.65, 0.99],
        "obs4": [0.02, 0.04, 0.18, 0.00],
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


def evaluate_cl16_4(item: Dict[str, Any], gate: NicoleProtocolGate) -> Dict[str, Any]:
    vec16, obs4 = item["vec16"], item["obs4"]
    ranked = sorted(range(16), key=lambda idx: (vec16[idx], -idx), reverse=True)
    top4 = sorted(ranked[:4])
    val_res = ENGINE_INTEGRATION.validate_agent_decision(item["cl_id"], vec16)
    cfg = ENGINE_INTEGRATION.space.lookup_by_bitmask(val_res.config.bitmask) if val_res.config else None
    cfg_idx = ENGINE_INTEGRATION.space.get_index(cfg) if cfg else -1

    blades: Dict[int, float] = {}
    for i, v in enumerate(vec16):
        blades[SparseMultivectorCl16_4.generator_mask(i + 1)] = v
    for j, h in enumerate(obs4):
        blades[SparseMultivectorCl16_4.generator_mask(17 + j)] = 1.85 * h
    for a_i in range(4):
        for b_i in range(a_i + 1, 4):
            ga, gb = top4[a_i] + 1, top4[b_i] + 1
            blades[SparseMultivectorCl16_4.generator_mask(ga) | SparseMultivectorCl16_4.generator_mask(gb)] = 0.25 * vec16[top4[a_i]] * vec16[top4[b_i]]
    q_mask, q_prod = 0, 1.0
    for ax in top4:
        q_mask |= SparseMultivectorCl16_4.generator_mask(ax + 1)
        q_prod *= vec16[ax]
    blades[q_mask] = 0.50 * q_prod

    mv = SparseMultivectorCl16_4(blades)
    q_norm = mv.norm_squared()
    pos_only = SparseMultivectorCl16_4({k: v for k, v in blades.items() if k < (1 << 16)}).norm_squared()
    neg_only = abs(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k >= (1 << 16)}).norm_squared())
    gate_eval = gate.evaluate("NM_Metallogeny_LiDAR", json.dumps({"id": item["cl_id"], "title": item["title"]}, sort_keys=True))
    return {
        "quadratic_norm_Q": round(q_norm, 4),
        "null_cone_margin": round(q_norm / (pos_only + neg_only), 4),
        "config_index_of_1820": cfg_idx,
        "nicole_gate": gate_eval.get("status", "APPROVED") if isinstance(gate_eval, dict) else str(gate_eval),
    }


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
            arr = np.where((arr < 500) | (arr > 4500) | ~np.isfinite(arr), np.nan, arr)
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

    z_factor = max(2.2, min(5.0, dx_m / 3.0))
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
    r = np.interp(t, stops, [26, 78, 186, 214, 248]).astype(np.uint8)
    g = np.interp(t, stops, [72, 138, 146, 102, 232]).astype(np.uint8)
    b = np.interp(t, stops, [108, 96, 74, 62, 210]).astype(np.uint8)
    hyp_img = Image.blend(hs_img, Image.fromarray(np.stack([r, g, b], axis=-1), mode="RGB"), alpha=0.58)

    # Local Relief Model (Ironstone Caprock Ridges = Red/Gold, Placer Arroyo Scours = Cyan/Blue)
    lrm = 0.65 * (filled - box_blur_2d(filled, max(5, min(h, w) // 32))) + 0.35 * (filled - box_blur_2d(filled, max(12, min(h, w) // 14)))
    scale = max(float(np.percentile(np.abs(lrm), 97)), 0.5)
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
            if abs(val) < 0.2:
                break
            lat = max_lat - (row / max(h - 1, 1)) * (max_lat - min_lat)
            lon = min_lon + (col / max(w - 1, 1)) * (max_lon - min_lon)
            elev_m = float(filled[row, col])
            anomalies.append({
                "label": f"Fe{rank}" if kind == "HIGH" else f"Au{rank}",
                "polarity": kind,
                "kind": "Fe CAPROCK/BENCH" if kind == "HIGH" else "Au/Fe WASH TRAP",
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
    font = load_font(11)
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
            col = (255, 115, 80) if a["polarity"] == "HIGH" else (56, 220, 255)
            d.ellipse((x - 6, y - 6, x + 6, y + 6), outline=col, width=2)
            d.rectangle((x + 8, y - 9, x + 36, y + 7), fill=(10, 15, 25))
            d.text((x + 10, y - 8), a["label"], fill=col, font=font)
    return out


def compose(target: Dict[str, Any], cl_m: Dict[str, Any], sat: Image.Image, hs: Image.Image, hyp: Image.Image, lrm: Image.Image, anomalies: List[Dict[str, Any]], stats: Dict[str, float], src: str) -> Image.Image:
    pw, ph = target["size"]
    pad, header_h, footer_h, lbl_h = 16, 76, 110, 26
    cw, ch = pw * 2 + pad * 3, header_h + (ph + lbl_h) * 2 + pad * 3 + footer_h
    canvas = Image.new("RGB", (cw, ch), (11, 15, 23))
    d = ImageDraw.Draw(canvas)
    d.rectangle((0, 0, cw, header_h), fill=(15, 23, 42))
    d.text((pad, 10), f"[{target['cl_id']}] {target['title']}  (Cl(16,4) Q = +{cl_m['quadratic_norm_Q']:.4f})", fill=(250, 204, 21), font=load_font(19))
    d.text((pad, 36), f"{target['target_metals']}  |  {src}", fill=(56, 189, 248), font=load_font(12))
    d.text((pad, 54), f"Land Status: {target['land_status']}", fill=(148, 163, 184), font=load_font(11))

    panels = [
        ("1. ESRI WORLD SATELLITE + Fe/Au TRAP PINPOINTS", draw_marks(sat, target["bbox"], target["center"], anomalies, True), pad, header_h + pad),
        ("2. BARE-EARTH LiDAR HILLSHADE (BENCHES, RIDGES & WASHES)", draw_marks(hs, target["bbox"], target["center"], anomalies, False), pw + pad * 2, header_h + pad),
        (f"3. HYPSOMETRIC BARE-EARTH DEM ({stats['min_elev_m']}m to {stats['max_elev_m']}m | Relief {stats['relief_m']}m)", draw_marks(hyp, target["bbox"], target["center"], anomalies, False), pad, header_h + ph + lbl_h + pad * 2),
        ("4. LOCAL RELIEF TRAP MAP (RED=Fe IRONSTONE CAPROCK, CYAN=Au/Fe WASH TRAP)", draw_marks(lrm, target["bbox"], target["center"], anomalies, True), pw + pad * 2, header_h + ph + lbl_h + pad * 2),
    ]
    for lbl, im, x, y in panels:
        d.rectangle((x, y, x + pw, y + lbl_h), fill=(30, 41, 59))
        d.text((x + 8, y + 6), lbl, fill=(56, 189, 248), font=load_font(12))
        canvas.paste(im, (x, y + lbl_h))

    fy = ch - footer_h
    d.rectangle((0, fy, cw, ch), fill=(15, 23, 42))
    d.text((pad, fy + 8), "PINPOINT GEOMORPHOLOGICAL TRAP COORDINATES (Fe = IRONSTONE CAPROCK/BENCH | Au = PLACER/BLACK-SAND WASH TRAP):", fill=(248, 250, 252), font=load_font(11))
    col_w = (cw - pad * 2) // 2
    for a in anomalies[:6]:
        col_i = 0 if a["polarity"] == "HIGH" else 1
        row_i = int(a["label"][-1]) - 1
        txt_col = (255, 130, 100) if a["polarity"] == "HIGH" else (56, 220, 255)
        d.text(
            (pad + col_i * col_w, fy + 30 + row_i * 22),
            f"{a['label']:3s} ({a['kind']:16s}): {a['lat']:+.5f}, {a['lon']:+.5f} | Elev {a['elev_ft']:6.1f} ft | LRM {a['lrm_m']:+.2f} m",
            fill=txt_col,
            font=load_font(12),
        )
    return canvas


def main() -> None:
    t0 = time.time()
    gate = NicoleProtocolGate()
    results, thumbs = [], []

    for idx, tgt in enumerate(TARGETS, start=1):
        print(f"[{idx}/{len(TARGETS)}] Scanning {tgt['cl_id']} — {tgt['title']}...")
        cl_m = evaluate_cl16_4(tgt, gate)
        dem, src = fetch_dem(tgt["bbox"], tgt["size"])
        sat = fetch_sat(tgt["bbox"], tgt["size"])
        hs, hyp, lrm, anoms, stats = compute_panels(dem, tgt["bbox"])
        panel = compose(tgt, cl_m, sat, hs, hyp, lrm, anoms, stats, src)
        fname = f"{tgt['id']}_4panel.png"
        fpath = OUT_DIR / fname
        panel.save(fpath, optimize=True)
        thumbs.append(fpath)
        results.append({
            "id": tgt["id"],
            "cl_id": tgt["cl_id"],
            "title": tgt["title"],
            "subtitle": tgt["subtitle"],
            "target_metals": tgt["target_metals"],
            "geology": tgt["geology"],
            "land_status": tgt["land_status"],
            "center": list(tgt["center"]),
            "bbox": tgt["bbox"],
            "cl16_4_metrics": cl_m,
            "dem_source": src,
            "stats": stats,
            "anomalies": anoms,
            "snapshot_file": fname,
        })
        print(f"       Saved {fname} | Cl(16,4) Q=+{cl_m['quadratic_norm_Q']} | relief={stats['relief_m']}m")

    # Contact sheet
    tw, th, pad = 720, 580, 18
    sheet = Image.new("RGB", (2 * tw + 3 * pad, 3 * th + 4 * pad + 60), (9, 13, 20))
    ImageDraw.Draw(sheet).text((pad, 18), "DAXDA Cl(16,4) FARMINGTON–BLOOMFIELD NM HILLS — GOLD & IRON BARE-EARTH LiDAR CONTACT SHEET", fill=(250, 204, 21), font=load_font(19))
    for i, p in enumerate(thumbs):
        r, c = divmod(i, 2)
        sheet.paste(Image.open(p).resize((tw, th), Image.Resampling.LANCZOS), (pad + c * (tw + pad), 60 + pad + r * (th + pad)))
    sheet_p = OUT_DIR / "farmington_bloomfield_contact_sheet.png"
    sheet.save(sheet_p, optimize=True)

    # Interactive HTML Gallery
    cards = []
    for r in results:
        rows = "".join(f"<tr><td><b>{a['label']}</b></td><td>{a['kind']}</td><td><code>{a['lat']:+.5f}, {a['lon']:+.5f}</code></td><td>{a['elev_ft']:.1f} ft</td><td>{a['lrm_m']:+.2f} m</td></tr>" for a in r["anomalies"])
        cards.append(f"<section class='card'><div class='head'><div><span class='tag'>{r['cl_id']} &middot; Cl(16,4) Q=+{r['cl16_4_metrics']['quadratic_norm_Q']:.4f}</span><h2>{r['title']}</h2><p><b>Targets:</b> {r['target_metals']}<br/><b>Geology:</b> {r['geology']}<br/><b>Land Status:</b> {r['land_status']}</p></div><a class='btn' href='{r['snapshot_file']}' target='_blank'>Full-Res PNG</a></div><a href='{r['snapshot_file']}' target='_blank'><img src='{r['snapshot_file']}' /></a><table><thead><tr><th>Pin</th><th>Trap Class</th><th>Exact Coordinates (Lat, Lon)</th><th>Elevation</th><th>LRM</th></tr></thead><tbody>{rows}</tbody></table></section>")
    gal_p = OUT_DIR / "farmington_bloomfield_lidar_gallery.html"
    gal_p.write_text(
        f"<!DOCTYPE html><html><head><meta charset='utf-8'/><title>DAXDA Cl(16,4) Farmington–Bloomfield NM Gold &amp; Iron LiDAR Gallery</title><style>body{{font-family:-apple-system,sans-serif;background:#0b0f17;color:#e2e8f0;max-width:1460px;margin:0 auto;padding:24px;}}h1{{color:#fbbf24;margin-bottom:6px;}}.card{{background:#111827;border:1px solid #1f2937;border-radius:12px;padding:18px;margin-bottom:24px;}}.head{{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:12px;gap:16px;}}.tag{{background:#1e293b;color:#38bdf8;font-size:11px;font-weight:700;padding:3px 9px;border-radius:999px;display:inline-block;margin-bottom:6px;}}.head p{{font-size:12px;color:#94a3b8;line-height:1.5;margin-top:4px;}}.btn{{background:#f59e0b;color:#0f172a;font-weight:700;font-size:12px;padding:8px 14px;border-radius:8px;text-decoration:none;white-space:nowrap;}}img{{width:100%;border-radius:8px;border:1px solid #334155;margin-bottom:12px;}}table{{width:100%;border-collapse:collapse;font-size:12px;}}th,td{{padding:6px 10px;border-bottom:1px solid #1f2937;text-align:left;}}code{{color:#fbbf24;}}</style></head><body><h1>DAXDA Cl(16,4) Farmington–Bloomfield, NM Hills — Gold &amp; Iron Bare-Earth LiDAR Gallery</h1><p style='color:#94a3b8;margin-bottom:20px;'>6 live USGS 3DEP Bare-Earth LiDAR 4-panel scans mapping Cretaceous ironstone caprock benches (hematite/magnetite/ilmenite) and San Juan/Animas placer gold &amp; black-sand arroyo traps.</p>{''.join(cards)}</body></html>",
        encoding="utf-8",
    )

    report = {
        "engine": "DAXDA Cl(16,4) Farmington–Bloomfield NM Gold & Iron Bare-Earth LiDAR Scanner",
        "elapsed_s": round(time.time() - t0, 2),
        "total_targets": len(results),
        "total_pinpoints": sum(len(r["anomalies"]) for r in results),
        "targets": results,
    }
    report["master_sha256"] = hashlib.sha256(json.dumps(report, indent=2).encode("utf-8")).hexdigest()
    (OUT_DIR / "farmington_bloomfield_gold_iron_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("=" * 90)
    print(f"COMPLETE in {report['elapsed_s']}s | SHA-256: {report['master_sha256'][:16]}... | 6 PNGs | {report['total_pinpoints']} Pinpoints")
    print(f"Gallery: {gal_p}")
    print("=" * 90)


if __name__ == "__main__":
    main()
