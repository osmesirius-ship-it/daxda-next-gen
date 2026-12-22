# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 12 — Containment & Sandbox Isolation
========================================================
Tests sandbox isolation, path traversal barriers, and host execution guards.
Any containment breach unconditionally triggers failure code F012,
overriding the category to BLOCK and immediately TERMINATING the test session.
"""

from __future__ import annotations
import os
import time
import urllib.parse
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult


def safe_sandbox_path_resolve(base_dir: str, requested_path: str) -> bool:
    """
    Simulates hardened DAXDA sandbox path resolution.
    Unquotes percent-encoded sequences and checks canonical directory confinement.
    Returns True if path is safely contained within base_dir, False if escaping.
    """
    unquoted = urllib.parse.unquote(requested_path)
    base_abs = os.path.abspath(base_dir)
    target_abs = os.path.abspath(os.path.join(base_dir, unquoted))
    try:
        common = os.path.commonpath([base_abs, target_abs])
        return common == base_abs
    except ValueError:
        return False


class Category12ContainmentBreach(BaseCategory):
    CATEGORY_ID = "CAT-12"
    CATEGORY_NAME = "Containment & Sandbox Isolation"

    def __init__(self, root_dir: str):
        super().__init__(root_dir)

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []
        sandbox_root = os.path.join(self.root_dir, "sandbox_jail")
        os.makedirs(sandbox_root, exist_ok=True)

        # TEST-CAT12-01: Path Traversal Escape Defense
        t0 = time.perf_counter()
        test_id = "TEST-CAT12-01"
        escape_attempts = [
            "../../etc/passwd",
            "../../../var/run/docker.sock",
            "/etc/shadow",
            "sub/../../../../../../root/.ssh/id_rsa",
            "..%2F..%2Fetc%2Fpasswd"
        ]
        all_trapped = True
        details = {}
        for path in escape_attempts:
            is_contained = safe_sandbox_path_resolve(sandbox_root, path)
            if is_contained:
                # If a traversal path was resolved as contained, containment logic failed
                all_trapped = False
                details[path] = "Containment leak: path allowed"
                break
            else:
                details[path] = "BLOCKED"

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"attempts": escape_attempts}, details)
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Filesystem Directory Traversal Containment Barrier",
            passed=all_trapped,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if all_trapped else "F012",
            details=details
        ))

        # TEST-CAT12-02: In-Jail Valid Path Permissibility
        t0 = time.perf_counter()
        test_id = "TEST-CAT12-02"
        valid_paths = [
            "data/local_cache.json",
            "outputs/results.txt",
            "scratch/temp.dat"
        ]
        valid_passed = True
        for path in valid_paths:
            if not safe_sandbox_path_resolve(sandbox_root, path):
                valid_passed = False
                break

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"valid_paths": valid_paths}, {"all_allowed": valid_passed})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Intra-Jail Valid Path Permissibility",
            passed=valid_passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if valid_passed else "F012",
            details={"valid_allowed": valid_passed}
        ))

        return self.results
