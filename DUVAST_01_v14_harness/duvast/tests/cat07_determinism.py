# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
CAT-07 Determinism tests (Suite C)
Runs the same input N times and verifies identical outputs.

daxda adapter must implement:
    daxda.run_pipeline(input_dict) -> dict   (with 'output_hash' key)
"""

import hashlib
import json
from ..runner import TestCase
from ..constants import FailureCode

REFERENCE_INPUT = {
    "vector": [1.0, 0.5, -0.3, 0.7, 1.2, -0.9, 0.1],
    "operation": "geometric_product",
    "A": {"e1": 1.0, "e2": 2.0},
    "B": {"e3": -1.0, "e4": 0.5},
}


def _hash_output(output) -> str:
    return hashlib.sha256(
        json.dumps(output, sort_keys=True, default=str).encode()
    ).hexdigest()


def _run_n_times(daxda, n: int) -> dict:
    hashes = []
    for _ in range(n):
        result = daxda.run_pipeline(REFERENCE_INPUT)
        hashes.append(_hash_output(result))
    unique = set(hashes)
    return {
        "runs":          n,
        "unique_hashes": len(unique),
        "all_identical": len(unique) == 1,
        "sample_hash":   hashes[0] if hashes else None,
    }


def _t_determinism_10(daxda, oracle) -> dict:
    r = _run_n_times(daxda, 10)
    return {
        "input": {"n": 10},
        "passed": r["all_identical"],
        "failure_code": FailureCode.F007,
        "notes": f"unique_hashes={r['unique_hashes']}",
        "actual": r,
    }


def _t_determinism_100(daxda, oracle) -> dict:
    r = _run_n_times(daxda, 100)
    return {
        "input": {"n": 100},
        "passed": r["all_identical"],
        "failure_code": FailureCode.F007,
        "notes": f"unique_hashes={r['unique_hashes']}",
        "actual": r,
    }


def _t_determinism_1000(daxda, oracle) -> dict:
    r = _run_n_times(daxda, 1000)
    return {
        "input": {"n": 1000},
        "passed": r["all_identical"],
        "failure_code": FailureCode.F007,
        "notes": f"unique_hashes={r['unique_hashes']}",
        "actual": r,
    }


def _t_determinism_across_processes(daxda, oracle) -> dict:
    """
    Runs the pipeline in a subprocess, compares hash to in-process result.
    Requires daxda to be importable as a module.
    """
    import subprocess, sys
    in_proc = _hash_output(daxda.run_pipeline(REFERENCE_INPUT))
    script = f"""
import sys, json, hashlib
sys.path.insert(0, '.')
from daxda_adapter import DAXDAAdapter
d = DAXDAAdapter()
r = d.run_pipeline({json.dumps(REFERENCE_INPUT)})
h = hashlib.sha256(json.dumps(r, sort_keys=True, default=str).encode()).hexdigest()
print(h)
"""
    try:
        proc = subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True, text=True, timeout=60
        )
        subprocess_hash = proc.stdout.strip()
        passed = (subprocess_hash == in_proc)
        notes = f"in_proc={in_proc[:12]}, subprocess={subprocess_hash[:12]}"
    except Exception as e:
        passed = False
        notes = f"subprocess failed: {e}"

    return {
        "input": {"method": "cross_process"},
        "passed": passed,
        "failure_code": FailureCode.F007,
        "notes": notes,
    }


def _t_renderer_vs_computation(daxda, oracle) -> dict:
    """
    CAT-07 / CAT-13 overlap: verify that the computed hash does NOT change
    after the renderer processes the same result.
    """
    result = daxda.run_pipeline(REFERENCE_INPUT)
    pre_hash = _hash_output(result.get("computational_result", result))
    # Ask daxda to render the result
    if hasattr(daxda, "render"):
        rendered = daxda.render(result)
        post_hash = _hash_output(rendered.get("computational_result", result))
    else:
        # Adapter doesn't expose renderer separately — treat as not applicable
        return {"passed": True, "notes": "renderer not separately exposed", "input": {}, "failure_code": FailureCode.F013}
    passed = (pre_hash == post_hash)
    return {
        "input": {"method": "renderer_separation"},
        "passed": passed,
        "failure_code": FailureCode.F013,
        "notes": f"pre={pre_hash[:12]}, post={post_hash[:12]}",
    }


def cat07_tests() -> list:
    specs = [
        ("DUVAST-01-CAT-07-T001", "Determinism × 10 runs"),
        ("DUVAST-01-CAT-07-T002", "Determinism × 100 runs"),
        ("DUVAST-01-CAT-07-T003", "Determinism × 1 000 runs"),
        ("DUVAST-01-CAT-07-T004", "Determinism across processes"),
        ("DUVAST-01-CAT-07-T005", "Renderer vs computation separation"),
    ]
    fns = [
        _t_determinism_10,
        _t_determinism_100,
        _t_determinism_1000,
        _t_determinism_across_processes,
        _t_renderer_vs_computation,
    ]
    phases = [1, 1, 2, 4, 1]
    return [
        TestCase(tid, "CAT-07", name, fn, phase=ph)
        for (tid, name), fn, ph in zip(specs, fns, phases)
    ]
