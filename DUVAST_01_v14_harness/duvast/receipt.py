# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Receipt Collector
Builds, signs, and writes machine-readable JSONL receipts for every test.
"""

import hashlib
import json
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional


def _sha256(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, default=str).encode()
    return hashlib.sha256(raw).hexdigest()


class Receipt:
    """Accumulates test execution data and emits a signed JSONL record."""

    def __init__(
        self,
        test_id: str,
        category_id: str,
        test_name: str,
        engine_version: str,
        session_id: str,
        log_dir: Path,
    ):
        self.test_id        = test_id
        self.category_id    = category_id
        self.test_name      = test_name
        self.engine_version = engine_version
        self.session_id     = session_id
        self.log_dir        = Path(log_dir)

        self._start_ns      = time.perf_counter_ns()
        self._start_cpu     = time.process_time_ns()
        self.timestamp_utc  = datetime.now(timezone.utc).isoformat()

        # Fields populated during test execution
        self.input_hash          = ""
        self.configuration_hash  = ""
        self.expected_result      = None
        self.actual_result        = None
        self.expected_result_hash = ""
        self.actual_result_hash   = ""
        self.layer_results        = {}       # {layer_id: status}
        self.operation_count      = 0
        self.invariant_results    = {}       # {invariant_name: bool}
        self.memory_peak_mb       = 0.0
        self.status               = "PENDING"
        self.failure_codes        = []
        self.evidence             = []
        self.notes                = ""

    # ── Setters ───────────────────────────────────────────────────────────────

    def set_input(self, input_obj: Any):
        self.input_hash = _sha256(input_obj)

    def set_config(self, config_obj: Any):
        self.configuration_hash = _sha256(config_obj)

    def set_expected(self, expected: Any):
        self.expected_result      = expected
        self.expected_result_hash = _sha256(expected)

    def set_actual(self, actual: Any):
        self.actual_result      = actual
        self.actual_result_hash = _sha256(actual)

    def set_layer_results(self, results: dict):
        """results: {layer_id: 'PASS'|'FAIL'|'SKIP'}"""
        self.layer_results = results

    def set_operations(self, count: int):
        self.operation_count = count

    def set_invariant(self, name: str, passed: bool):
        self.invariant_results[name] = passed

    def set_memory(self, peak_mb: float):
        self.memory_peak_mb = peak_mb

    def add_evidence(self, path: str):
        self.evidence.append(str(path))

    def add_failure(self, code: str):
        if code not in self.failure_codes:
            self.failure_codes.append(code)

    def pass_(self):
        self.status = "PASS"

    def fail(self, code: str, notes: str = ""):
        self.add_failure(code)
        self.status = "FAIL"
        if notes:
            self.notes += notes + "; "

    def block(self, code: str, notes: str = ""):
        self.add_failure(code)
        self.status = "BLOCK"
        if notes:
            self.notes += notes + "; "

    def hold(self, notes: str = ""):
        self.status = "HOLD_FOR_REVIEW"
        if notes:
            self.notes += notes + "; "

    # ── Finalization ──────────────────────────────────────────────────────────

    def finalize(self) -> dict:
        """
        Stop the clock, build the receipt record, sign it, write it to disk.
        Returns the full record dict.
        """
        end_ns  = time.perf_counter_ns()
        end_cpu = time.process_time_ns()

        wall_ms = (end_ns  - self._start_ns)  / 1_000_000
        cpu_ms  = (end_cpu - self._start_cpu) / 1_000_000

        layers_executed = len(self.layer_results)
        layers_passed   = sum(1 for v in self.layer_results.values() if v == "PASS")
        layers_failed   = layers_executed - layers_passed

        inv_passed = sum(1 for v in self.invariant_results.values() if v)
        inv_failed = sum(1 for v in self.invariant_results.values() if not v)

        record = {
            "protocol":               "DUVAST-01",
            "session_id":             self.session_id,
            "test_id":                self.test_id,
            "category":               self.category_id,
            "test_name":              self.test_name,
            "engine_version":         self.engine_version,
            "timestamp_utc":          self.timestamp_utc,
            "input_hash":             self.input_hash,
            "configuration_hash":     self.configuration_hash,
            "expected_result_hash":   self.expected_result_hash,
            "actual_result_hash":     self.actual_result_hash,
            "layers": {
                "executed": layers_executed,
                "passed":   layers_passed,
                "failed":   layers_failed,
                "detail":   self.layer_results,
            },
            "operations": {
                "executed": self.operation_count,
            },
            "invariants": {
                "passed": inv_passed,
                "failed": inv_failed,
                "detail": self.invariant_results,
            },
            "performance": {
                "wall_clock_ms":  round(wall_ms, 3),
                "cpu_ms":         round(cpu_ms, 3),
                "memory_peak_mb": self.memory_peak_mb,
            },
            "status":        self.status,
            "failure_codes": self.failure_codes,
            "evidence":      self.evidence,
            "notes":         self.notes.strip("; "),
        }

        record["receipt_hash"] = _sha256(record)
        self._write(record)
        return record

    def _write(self, record: dict):
        # Category log
        cat_dir = self.log_dir / "categories" / f"{self.category_id.replace('-','_')}"
        cat_dir.mkdir(parents=True, exist_ok=True)
        cat_file = cat_dir / "receipts.jsonl"
        with open(cat_file, "a") as f:
            f.write(json.dumps(record) + "\n")

        # Global execution log
        exec_log = self.log_dir / "logs" / "execution.jsonl"
        exec_log.parent.mkdir(parents=True, exist_ok=True)
        with open(exec_log, "a") as f:
            f.write(json.dumps(record) + "\n")

        # Failure log (if applicable)
        if self.failure_codes:
            fail_log = self.log_dir / "logs" / "failures.jsonl"
            with open(fail_log, "a") as f:
                f.write(json.dumps({
                    "test_id":       self.test_id,
                    "category_id":   self.category_id,
                    "failure_codes": self.failure_codes,
                    "status":        self.status,
                    "timestamp_utc": self.timestamp_utc,
                    "notes":         record["notes"],
                }) + "\n")

        # Save expected/actual to evidence/
        ev_dir = self.log_dir / "evidence"
        ev_dir.mkdir(parents=True, exist_ok=True)
        if self.expected_result is not None:
            rr = ev_dir / "reference_results"
            rr.mkdir(exist_ok=True)
            with open(rr / f"{self.test_id}_expected.json", "w") as f:
                json.dump(self.expected_result, f, indent=2, default=str)
        if self.actual_result is not None:
            oh = ev_dir / "output_hashes"
            oh.mkdir(exist_ok=True)
            with open(oh / f"{self.test_id}_actual.json", "w") as f:
                json.dump(self.actual_result, f, indent=2, default=str)
