<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# GIS Site-Mapping Summary: Tidal-Bore Deltas vs. Latitude Controls (`DISC-GEOG-d1a9eb33`)

- **GeoJSON Export:** `tidal_bore_deltas.geojson` (6 mapped sites, WGS84 EPSG:4326)
- **Mean Watershed Resilience (Tidal-Bore Deltas):** `0.8128`
- **Mean Watershed Resilience (Latitude Controls):** `0.4637` (`+0.3491` uplift)

| ID | Site | Group | Lat, Lon | Passive Condensation | Estuarine Flux | Watershed Resilience | Lat-Only Baseline |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `DELTA-01` | Qiantang Estuary / Hangzhou Bay (China) | `tidal_bore_delta` | `30.32, 120.72` | `0.8506` | `0.7679` | **`0.7675`** | `0.5647` |
| `CTRL-01` | Wuhan Inland Basin (Latitude Control ~30.5N) | `latitude_control` | `30.59, 114.30` | `0.7526` | `0.0000` | **`0.4395`** | `0.5631` |
| `DELTA-02` | Amazon River Mouth / Pororoca Delta (Brazil) | `tidal_bore_delta` | `0.03, -50.10` | `0.8158` | `0.7714` | **`0.8371`** | `0.7498` |
| `CTRL-02` | Manaus Central Amazonia (Latitude Control ~3.1S) | `latitude_control` | `-3.11, -60.02` | `0.7718` | `0.0000` | **`0.5297`** | `0.7310` |
| `DELTA-03` | Petitcodiac / Bay of Fundy Estuary (Canada) | `tidal_bore_delta` | `45.88, -64.62` | `0.8681` | `0.9964` | **`0.8338`** | `0.4696` |
| `CTRL-03` | Ottawa Valley Inland (Latitude Control ~45.4N) | `latitude_control` | `45.42, -75.69` | `0.7741` | `0.0000` | **`0.4219`** | `0.4724` |

## Next-Step Field Validation (Falsification Test)
Load `tidal_bore_deltas.geojson` into QGIS alongside SRTM 30m DEM, ERA5 hourly dewpoint/wind grids, and MODIS evapotranspiration rasters. The hypothesis is falsified if passive condensation yield per m^2 in tidal-bore delta relief zones does not exceed latitude-matched inland controls after adjusting for bulk annual rainfall.