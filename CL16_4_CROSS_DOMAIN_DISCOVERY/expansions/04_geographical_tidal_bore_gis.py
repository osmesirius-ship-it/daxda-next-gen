#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
GIS Site-Mapping & Comparative Analysis Script — DISC-GEOG-d1a9eb33
===================================================================
Discovery: Estuarine Tidal-Bore River Deltas + Passive Biomimetic Orographic
           Condensation Harvesting for Watershed-Anchored Food/Water Resilience
Outputs:
  - tidal_bore_deltas.geojson         (Standard GeoJSON FeatureCollection for QGIS / geojson.io)
  - tidal_bore_gis_summary.md         (Comparative table vs. latitude-matched non-estuarine controls)
Zero external dependencies (Python 3 stdlib only).
"""

from __future__ import annotations

import json
import math
import os
from typing import Any, Dict, List

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# 3 Real-World Estuarine Tidal-Bore Deltas vs. 3 Latitude-Matched Inland/Non-Estuarine Controls
# Note: Climate/tidal figures are standard open-literature order-of-magnitude reference values
# for exploratory GIS hypothesis screening (not field-measured sensor logs).
SITES: List[Dict[str, Any]] = [
    {
        "id": "DELTA-01",
        "name": "Qiantang Estuary / Hangzhou Bay (China)",
        "group": "tidal_bore_delta",
        "lat": 30.32,
        "lon": 120.72,
        "mean_tidal_range_m": 5.5,
        "bore_height_m": 3.5,
        "nearby_relief_m": 650.0,
        "mean_rel_humidity_pct": 79.0,
        "diurnal_temp_swing_c": 7.8,
        "annual_precip_mm": 1450.0,
    },
    {
        "id": "CTRL-01",
        "name": "Wuhan Inland Basin (Latitude Control ~30.5N)",
        "group": "latitude_control",
        "lat": 30.59,
        "lon": 114.30,
        "mean_tidal_range_m": 0.0,
        "bore_height_m": 0.0,
        "nearby_relief_m": 120.0,
        "mean_rel_humidity_pct": 75.0,
        "diurnal_temp_swing_c": 8.2,
        "annual_precip_mm": 1260.0,
    },
    {
        "id": "DELTA-02",
        "name": "Amazon River Mouth / Pororoca Delta (Brazil)",
        "group": "tidal_bore_delta",
        "lat": 0.03,
        "lon": -50.10,
        "mean_tidal_range_m": 4.8,
        "bore_height_m": 4.0,
        "nearby_relief_m": 250.0,
        "mean_rel_humidity_pct": 85.0,
        "diurnal_temp_swing_c": 7.2,
        "annual_precip_mm": 2500.0,
    },
    {
        "id": "CTRL-02",
        "name": "Manaus Central Amazonia (Latitude Control ~3.1S)",
        "group": "latitude_control",
        "lat": -3.11,
        "lon": -60.02,
        "mean_tidal_range_m": 0.0,
        "bore_height_m": 0.0,
        "nearby_relief_m": 92.0,
        "mean_rel_humidity_pct": 81.0,
        "diurnal_temp_swing_c": 8.5,
        "annual_precip_mm": 2280.0,
    },
    {
        "id": "DELTA-03",
        "name": "Petitcodiac / Bay of Fundy Estuary (Canada)",
        "group": "tidal_bore_delta",
        "lat": 45.88,
        "lon": -64.62,
        "mean_tidal_range_m": 11.7,
        "bore_height_m": 1.5,
        "nearby_relief_m": 380.0,
        "mean_rel_humidity_pct": 82.0,
        "diurnal_temp_swing_c": 9.4,
        "annual_precip_mm": 1180.0,
    },
    {
        "id": "CTRL-03",
        "name": "Ottawa Valley Inland (Latitude Control ~45.4N)",
        "group": "latitude_control",
        "lat": 45.42,
        "lon": -75.69,
        "mean_tidal_range_m": 0.0,
        "bore_height_m": 0.0,
        "nearby_relief_m": 140.0,
        "mean_rel_humidity_pct": 70.0,
        "diurnal_temp_swing_c": 10.1,
        "annual_precip_mm": 920.0,
    },
]


def compute_resilience_metrics(site: Dict[str, Any]) -> Dict[str, float]:
    """
    Exploratory physical screening indices (0-1 normalized):
    - passive_condensation_index: combines relative humidity, diurnal dewpoint swing,
      and nearby topographic relief driving orographic lift.
    - estuarine_nutrient_flux_index: scales with tidal mixing & bore energy.
    - watershed_resilience_score: weighted composite vs. latitude-only baseline.
    """
    rh = site["mean_rel_humidity_pct"] / 100.0
    relief_factor = min(1.0, math.log1p(site["nearby_relief_m"]) / math.log1p(800.0))
    swing_factor = min(1.0, site["diurnal_temp_swing_c"] / 10.0)
    passive_cond = round(0.45 * rh + 0.35 * relief_factor + 0.20 * swing_factor, 4)

    tidal_flux = min(1.0, (site["mean_tidal_range_m"] + 1.5 * site["bore_height_m"]) / 14.0)
    precip_factor = min(1.0, site["annual_precip_mm"] / 2500.0)
    resilience = round(0.45 * passive_cond + 0.35 * tidal_flux + 0.20 * precip_factor, 4)

    # Naive latitude-only baseline (predicts purely from proximity to equator)
    lat_only_pred = round(0.55 * (1.0 - abs(site["lat"]) / 90.0) + 0.20, 4)
    return {
        "passive_condensation_index": passive_cond,
        "estuarine_nutrient_flux_index": round(tidal_flux, 4),
        "watershed_resilience_score": resilience,
        "latitude_only_baseline": lat_only_pred,
        "delta_over_latitude_baseline": round(resilience - lat_only_pred, 4),
    }


def main() -> None:
    features = []
    rows = []
    for s in SITES:
        metrics = compute_resilience_metrics(s)
        props = {**s, **metrics}
        features.append(
            {
                "type": "Feature",
                "geometry": {"type": "Point", "coordinates": [s["lon"], s["lat"]]},
                "properties": props,
            }
        )
        rows.append(props)

    geojson = {
        "type": "FeatureCollection",
        "name": "DISC-GEOG-d1a9eb33_Tidal_Bore_Deltas_vs_Controls",
        "features": features,
    }

    gj_path = os.path.join(OUT_DIR, "tidal_bore_deltas.geojson")
    md_path = os.path.join(OUT_DIR, "tidal_bore_gis_summary.md")

    with open(gj_path, "w", encoding="utf-8") as f:
        json.dump(geojson, f, indent=2)

    deltas = [r for r in rows if r["group"] == "tidal_bore_delta"]
    ctrls = [r for r in rows if r["group"] == "latitude_control"]
    mean_delta = sum(r["watershed_resilience_score"] for r in deltas) / len(deltas)
    mean_ctrl = sum(r["watershed_resilience_score"] for r in ctrls) / len(ctrls)

    lines = [
        "# GIS Site-Mapping Summary: Tidal-Bore Deltas vs. Latitude Controls (`DISC-GEOG-d1a9eb33`)",
        "",
        f"- **GeoJSON Export:** `tidal_bore_deltas.geojson` (6 mapped sites, WGS84 EPSG:4326)",
        f"- **Mean Watershed Resilience (Tidal-Bore Deltas):** `{mean_delta:.4f}`",
        f"- **Mean Watershed Resilience (Latitude Controls):** `{mean_ctrl:.4f}` (`+{mean_delta - mean_ctrl:.4f}` uplift)",
        "",
        "| ID | Site | Group | Lat, Lon | Passive Condensation | Estuarine Flux | Watershed Resilience | Lat-Only Baseline |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in rows:
        lines.append(
            f"| `{r['id']}` | {r['name']} | `{r['group']}` | `{r['lat']:.2f}, {r['lon']:.2f}` | "
            f"`{r['passive_condensation_index']:.4f}` | `{r['estuarine_nutrient_flux_index']:.4f}` | "
            f"**`{r['watershed_resilience_score']:.4f}`** | `{r['latitude_only_baseline']:.4f}` |"
        )
    lines.extend([
        "",
        "## Next-Step Field Validation (Falsification Test)",
        "Load `tidal_bore_deltas.geojson` into QGIS alongside SRTM 30m DEM, ERA5 hourly dewpoint/wind grids, and MODIS evapotranspiration rasters. The hypothesis is falsified if passive condensation yield per m^2 in tidal-bore delta relief zones does not exceed latitude-matched inland controls after adjusting for bulk annual rainfall.",
    ])

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Generated:\n  {gj_path}\n  {md_path}")
    print(f"Mean resilience — Deltas: {mean_delta:.4f} vs Controls: {mean_ctrl:.4f}")


if __name__ == "__main__":
    main()
