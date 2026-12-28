#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA-7WV-GATE34-HARNESS-V1.0 — Reproducibility Receipts, Environment Lock & Bundle Manifest.

Generates deterministic JSON artifacts and real SHA-256 checksums for every Gate 3/4 run:
- dataset_manifest.json
- annotation_agreement_report.json
- gate4_benchmark_results.json
- environment_lock.txt
- bundle_receipts.json (SHA-256 of every emitted artifact)
"""

import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def sha256_canonical_json(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256_bytes(payload)


def write_json_with_hash(path: Path, payload: dict[str, Any]) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2, sort_keys=False) + "\n"
    data = text.encode("utf-8")
    path.write_bytes(data)
    return sha256_bytes(data)


def write_environment_lock(path: Path, seed: int) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"timestamp_utc={datetime.now(timezone.utc).isoformat()}",
        f"python_version={sys.version.replace(chr(10), ' ')}",
        f"platform={platform.platform()}",
        f"machine={platform.machine()}",
        f"numpy_version={np.__version__}",
        f"random_seed={seed}",
        "v11_4_canonical_baseline_mutated=False",
    ]
    data = ("\n".join(lines) + "\n").encode("utf-8")
    path.write_bytes(data)
    return sha256_bytes(data)


def build_dataset_manifest(
    dataset: dict[str, Any],
    source_path: Path | None = None,
) -> dict[str, Any]:
    cases = dataset.get("cases", [])
    cal_cases = [c for c in cases if c.get("split") == "calibration"]
    test_cases = [c for c in cases if c.get("split") == "frozen_test"]
    return {
        "spec_id": dataset.get("spec_id"),
        "spec_version": dataset.get("spec_version"),
        "dataset_version": dataset.get("dataset_version"),
        "source_path": str(source_path) if source_path else None,
        "source_file_sha256": sha256_file(source_path) if (source_path and source_path.exists()) else None,
        "total_cases": len(cases),
        "calibration_cases": len(cal_cases),
        "frozen_test_cases": len(test_cases),
        "calibration_split_sha256": sha256_canonical_json(cal_cases),
        "frozen_test_split_sha256": sha256_canonical_json(test_cases),
        "frozen_test_split_locked": bool(dataset.get("frozen_test_split_locked", False)),
    }


def emit_reproducibility_bundle(
    output_dir: Path,
    *,
    dataset_manifest: dict[str, Any],
    agreement_report: dict[str, Any],
    gate4_results: dict[str, Any],
    seed: int,
) -> dict[str, str]:
    """Write all required Gate 3/4 artifacts and return SHA-256 receipt map."""
    output_dir.mkdir(parents=True, exist_ok=True)
    receipts: dict[str, str] = {}

    p_manifest = output_dir / "dataset_manifest.json"
    p_agreement = output_dir / "annotation_agreement_report.json"
    p_gate4 = output_dir / "gate4_benchmark_results.json"
    p_env = output_dir / "environment_lock.txt"

    receipts["dataset_manifest.json"] = write_json_with_hash(p_manifest, dataset_manifest)
    receipts["annotation_agreement_report.json"] = write_json_with_hash(p_agreement, agreement_report)
    receipts["gate4_benchmark_results.json"] = write_json_with_hash(p_gate4, gate4_results)
    receipts["environment_lock.txt"] = write_environment_lock(p_env, seed=seed)

    p_receipts = output_dir / "bundle_receipts.json"
    bundle_doc = {
        "package": "DAXDA-7WV-GATE34-HARNESS-V1.0",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "note": "SHA-256 receipts certify artifact identity only; they do not certify scientific validity.",
        "sha256_receipts": receipts,
    }
    receipts["bundle_receipts.json"] = write_json_with_hash(p_receipts, bundle_doc)
    return receipts
