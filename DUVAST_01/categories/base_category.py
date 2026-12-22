# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Base Category Test Suite
==================================
Base class for all DUVAST categories (CAT-01 through CAT-20).
Provides standardized test execution, evidence hash recording,
execution timers, and failure taxonomy logging.
"""

from __future__ import annotations
import json
import os
import time
import hashlib
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field, asdict


@dataclass
class TestResult:
    test_id: str
    category_id: str
    test_name: str
    passed: bool
    execution_time_ms: float
    input_hash: str
    output_hash: str
    failure_code: Optional[str] = None
    details: Dict[str, Any] = field(default_factory=dict)


class BaseCategory:
    """Base class for DUVAST category implementations."""

    CATEGORY_ID: str = "CAT-00"
    CATEGORY_NAME: str = "Base Category"

    def __init__(self, root_dir: str):
        self.root_dir = root_dir
        self.evidence_dir = os.path.join(root_dir, "evidence")
        self.input_hash_dir = os.path.join(self.evidence_dir, "input_hashes")
        self.output_hash_dir = os.path.join(self.evidence_dir, "output_hashes")
        self.ref_results_dir = os.path.join(self.evidence_dir, "reference_results")
        self.results: List[TestResult] = []

        for d in (self.input_hash_dir, self.output_hash_dir, self.ref_results_dir):
            os.makedirs(d, exist_ok=True)

    def record_evidence(
        self,
        test_id: str,
        input_data: Any,
        output_data: Any,
        reference_data: Optional[Any] = None
    ) -> Tuple[str, str]:
        inp_bytes = json.dumps(input_data, sort_keys=True, default=str).encode("utf-8")
        out_bytes = json.dumps(output_data, sort_keys=True, default=str).encode("utf-8")

        inp_hash = hashlib.sha256(inp_bytes).hexdigest()
        out_hash = hashlib.sha256(out_bytes).hexdigest()

        # Save to evidence directories
        with open(os.path.join(self.input_hash_dir, f"{test_id}.json"), "w", encoding="utf-8") as f:
            f.write(json.dumps({"test_id": test_id, "sha256": inp_hash, "payload": input_data}, indent=2, default=str))

        with open(os.path.join(self.output_hash_dir, f"{test_id}.json"), "w", encoding="utf-8") as f:
            f.write(json.dumps({"test_id": test_id, "sha256": out_hash, "payload": output_data}, indent=2, default=str))

        if reference_data is not None:
            ref_bytes = json.dumps(reference_data, sort_keys=True, default=str).encode("utf-8")
            ref_hash = hashlib.sha256(ref_bytes).hexdigest()
            with open(os.path.join(self.ref_results_dir, f"{test_id}.json"), "w", encoding="utf-8") as f:
                f.write(json.dumps({"test_id": test_id, "ref_sha256": ref_hash, "reference": reference_data}, indent=2, default=str))

        return inp_hash, out_hash

    def run_all(self, session_id: str) -> List[TestResult]:
        raise NotImplementedError("Subclasses must implement run_all()")
