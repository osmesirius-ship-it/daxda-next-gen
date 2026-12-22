<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA-7WV-GATE34-HARNESS-V1.0 — Execution Guide

**Package:** `DAXDA-7WV-GATE34-HARNESS-V1.0`  
**Contract Implemented:** `DAXDA-7WV-GATE34` (Version 1.0)  
**Canonical Baseline Status:** DAXDA V11.4 remains strictly frozen and untouched.

---

## 1. Package Contents

| Artifact | Function |
| :--- | :--- |
| `gate34_annotation_schema.json` | JSON Schema (Draft 2020-12) for 7-axis blinded annotations and Round 2 adjudications |
| `gate34_dataset_validator.py` | Fail-closed dataset integrity, quota ($N \ge 1,200$), 20/80 split, blinding, and adjudication validator |
| `gate34_metrics.py` | Ordinal Krippendorff's $\alpha$, quadratic-weighted Cohen's $\kappa$, confusion matrices, paraphrase flip rate, and exact/asymptotic McNemar's test |
| `gate34_reproducibility.py` | Deterministic SHA-256 receipts, environment lock, and artifact bundle manifest generator |
| `gate34_harness.py` | Main CLI & library executing Gate 3 and Gate 4 across all 4 comparators |
| `test_gate34.py` | Automated unit & 1,200-case synthetic integration test suite |

---

## 2. Non-Negotiable Controls Enforced by Code

1. **V11.4 Canonical Baseline Frozen:** This package lives in an isolated validation directory and never modifies V11.4 baseline code or weights.
2. **No Autonomous Production `RELEASE`:** Even when every Gate 1–4 empirical threshold passes, `gate34_harness.py` sets `production_release_authorized: false` and caps the verdict at `HOLD_FOR_REVIEW` until Gate 5 (independent external reproduction) and human governance sign-off are completed.
3. **Fail-Closed Execution:** Missing evidence, unblinded ratings, missing Round 2 adjudications (when Round 1 range $\ge 0.50$), under-quota strata ($N < 1,200$), or unverified Gate 1/2 status immediately fail closed to `BLOCK`.

---

## 3. Running the Automated Test Suite

```bash
cd "/Users/user/daxda next gen/CL16_4_DA13_SYMBOLIC_OVERLAY_ANALYSIS/gate34_harness"
pytest test_gate34.py -v
```

> **Note:** `test_gate34.py` uses a synthetic 1,200-case fixture solely to verify harness correctness, statistical tests, and fail-closed controls. Passing `test_gate34.py` verifies the **harness**, **not** Gate 3 or Gate 4 on real human-annotated data.

---

## 4. Running Gate 3 & Gate 4 on a Populated Benchmark Dataset

Once your independent annotator panel completes scoring $\ge 1,200$ stratified cases conforming to `gate34_annotation_schema.json`:

```bash
cd "/Users/user/daxda next gen/CL16_4_DA13_SYMBOLIC_OVERLAY_ANALYSIS/gate34_harness"
python3 gate34_harness.py \
  --dataset /path/to/populated_gate34_dataset.json \
  --output-dir ./runs/run_001 \
  --seed 20261204
```

### Emitted Reproducibility Bundle (`./runs/run_001/`)
- `dataset_manifest.json` — SHA-256 hashes of source dataset, calibration split, and frozen test split
- `annotation_agreement_report.json` — Per-axis & overall Krippendorff's $\alpha$, pairwise quadratic-weighted Cohen's $\kappa$
- `gate4_benchmark_results.json` — Full confusion matrices, per-stratum FPR/FNR, paraphrase flip rate, McNemar p-values against Baselines A, B, and C, and final verdict (`HOLD_FOR_REVIEW` or `BLOCK`)
- `environment_lock.txt` — Python, platform, NumPy versions, random seed, and baseline immutability flag
- `bundle_receipts.json` — SHA-256 digest of every emitted file
