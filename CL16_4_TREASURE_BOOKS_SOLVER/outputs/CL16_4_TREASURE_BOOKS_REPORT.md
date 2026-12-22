<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA $\mathcal{C}l(16,4)$ Dual-Book Armchair Treasure Hunt Solver (`DAXDA-ATH`)

**Books Covered:** *There's Treasure Inside* (Jon Collins-Black, 2024) + *The Secret: A Treasure Hunt* (Byron Preiss, 1982)  
**Algebraic Foundation:** `Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]`  
**Master Verification SHA-256:** `73500c01738ea08f869d2f87c07b2f3d652a8d3b4399286fbd6af27f916d5868`  
**Execution Time:** `0.0278 s`

> **Breaking Status Update (Nov 25, 2026):** Jon Collins-Black officially confirmed that **The Pokémon Box** was **FOUND in Arkansas**. Because no two boxes are in adjacent states, **Arkansas + MO, TN, MS, LA, TX, OK** are now eliminated for the remaining 4 *There's Treasure Inside* boxes. For *The Secret* (1982), **3 of 12 casques are found** (Chicago 1983, Cleveland OH 2004, Boston 2019), leaving **9 active unfound casques**. All 3 rule-violating controls are rejected ($Q \le 0$).

---

## $\mathcal{C}l(16,4)$ Ranked Targets Across Both Books

| Rank | ID | Book | Box / Casque Target | Status | Coordinates | $Q$ Norm |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `SEC-04-CAL` | The Secret (Byron Preiss, 1982) | [CALIBRATION — FOUND 2004] Cleveland, OH Casque — Greek Cultural Garden | FOUND (2004 — Ohio Benchmark) | `+41.5222, -81.6226` | `+15.6650` |
| 2 | `TTI-CAL` | There's Treasure Inside (2024) | [CALIBRATION — FOUND NOV 25, 2026] The Pokemon Box (Arkansas) | FOUND (Nov 25, 2026) | `+36.0280, -93.3680` | `+15.2153` |
| 3 | `TTI-01` | There's Treasure Inside (2024) | Appalachian Footpath Box — Little Rock Pond Corridor (Vermont) | ACTIVE (UNFOUND) | `+43.3685, -72.9565` | `+14.8247` |
| 4 | `SEC-10` | The Secret (Byron Preiss, 1982) | Milwaukee, WI Casque — Lake Park (Image 10 / Verse 8) | ACTIVE (UNFOUND) | `+43.0688, -87.8712` | `+14.0101` |
| 5 | `TTI-02` | There's Treasure Inside (2024) | Forrest Fenn Box — Northern New Mexico / Southern Colorado Rockies Corridor | ACTIVE (UNFOUND) | `+36.6850, -105.4250` | `+13.7395` |
| 6 | `TTI-03` | There's Treasure Inside (2024) | Past & Future Box — Lake Tahoe / Sierra Nevada & Ohio/Great Lakes Cipher Corridor | ACTIVE (UNFOUND) | `+39.2420, -119.9520` | `+13.1990` |
| 7 | `SEC-08` | The Secret (Byron Preiss, 1982) | Houston, TX Casque — Hermann Park (Image 8 / Verse 1) | ACTIVE (UNFOUND) | `+29.7185, -95.3895` | `+12.9791` |
| 8 | `SEC-01` | The Secret (Byron Preiss, 1982) | San Francisco, CA Casque — Golden Gate Park (Image 1 / Verse 7) | ACTIVE (UNFOUND) | `+37.7694, -122.4862` | `+12.4991` |
| 9 | `SEC-06` | The Secret (Byron Preiss, 1982) | St. Augustine, FL Casque — Fountain of Youth / Castillo Corridor (Image 6 / Verse 9) | ACTIVE (UNFOUND) | `+29.9042, -81.3125` | `+12.1097` |
| 10 | `TTI-04` | There's Treasure Inside (2024) | The Lion's Share Box — Book-Wide Grand Prize ($1M+ Multi-State Meta-Puzzle) | ACTIVE (UNFOUND — GRAND PRIZE) | `+39.8283, -98.5795` | `+11.9630` |
| 11 | `SEC-02` | The Secret (Byron Preiss, 1982) | Charleston, SC Casque — White Point Garden / The Battery (Image 2 / Verse 6) | ACTIVE (UNFOUND) | `+32.7704, -79.9296` | `+11.7508` |
| 12 | `SEC-09` | The Secret (Byron Preiss, 1982) | Montreal, QC Casque — Mount Royal / Golden Square Mile (Image 9 / Verse 5) | ACTIVE (UNFOUND) | `+45.5015, -73.5818` | `+11.2142` |
| 13 | `SEC-07` | The Secret (Byron Preiss, 1982) | New Orleans, LA Casque — Lafayette Square / Armstrong Park (Image 7 / Verse 2) | ACTIVE (UNFOUND) | `+29.9488, -90.0702` | `+11.1325` |
| 14 | `SEC-03` | The Secret (Byron Preiss, 1982) | Roanoke Island, NC Casque — Fort Raleigh / Elizabethan Gardens (Image 3 / Verse 11) | ACTIVE (UNFOUND) | `+35.9382, -75.7098` | `+11.0613` |
| 15 | `SEC-12` | The Secret (Byron Preiss, 1982) | New York City, NY Casque — Brooklyn / Verrazzano-Narrows View (Image 12 / Verse 10) | ACTIVE (UNFOUND) | `+40.6185, -74.0365` | `+10.6664` |
| 16 | `ATH-C2` | There's Treasure Inside (2024) | [CONTROL] Remaining TTI Box in Tennessee / Missouri (Eliminated by Nov 2026 AR Find) | ELIMINATED CONTROL | `+35.6118, -83.4895` | `-4.2888` |
| 17 | `ATH-C3` | There's Treasure Inside (2024) | [CONTROL] TTI Forrest Fenn Box Inside Yellowstone National Park | ELIMINATED CONTROL | `+44.4280, -110.5885` | `-7.0738` |
| 18 | `ATH-C1` | There's Treasure Inside (2024) | [CONTROL] Buried 3-ft Underground on Private Property (TTI Rule Violation) | ELIMINATED CONTROL | `+39.5000, -84.0000` | `-10.3168` |