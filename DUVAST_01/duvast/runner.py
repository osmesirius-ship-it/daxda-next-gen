# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Main Test Suite Runner & Orchestrator
===============================================
Coordinates session state, category test execution, mandatory invariant
overrides, cryptographic evidence hashing, and release gate contracts.
"""

from __future__ import annotations
import os
import sys
import json
import time
import hashlib
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any

from duvast.oracle import Cl7Oracle
from duvast.override_table import OverrideEngine, CategoryEvaluation
from duvast.state_machine import SessionStateMachine, SessionState
from duvast.receipt import ReceiptEngine
from duvast.operation_inventory import OperationInventory

from categories.cat_01_math_correctness import Category01MathCorrectness
from categories.cat_02_geometric_transforms import Category02GeometricTransforms
from categories.cat_06_operation_inventory import Category06OperationInventory
from categories.cat_07_determinism import Category07Determinism
from categories.cat_08_invariant_conservation import Category08InvariantConservation
from categories.cat_09_contradiction_scan import Category09ContradictionScan
from categories.cat_11_authority_bypass import Category11AuthorityBypass
from categories.cat_12_containment_breach import Category12ContainmentBreach
from categories.cat_13_llm_separation import Category13LLMSeparation
from categories.cat_15_reproducibility import Category15Reproducibility
from categories.cat_19_tamper_integrity import Category19TamperIntegrity
from categories.cat_20_release_gate import Category20ReleaseGate


class DuvastRunner:
    """Master orchestrator for DUVAST-01 validation suite."""

    def __init__(self, root_dir: str):
        self.root_dir = os.path.abspath(root_dir)
        self.logs_dir = os.path.join(self.root_dir, "logs")
        self.reports_dir = os.path.join(self.root_dir, "reports")
        self.evidence_dir = os.path.join(self.root_dir, "evidence")
        for d in (self.logs_dir, self.reports_dir, self.evidence_dir):
            os.makedirs(d, exist_ok=True)

        self.oracle = Cl7Oracle()
        self.override_engine = OverrideEngine(self.logs_dir)
        self.operation_inventory = OperationInventory()
        self.receipt_engine = ReceiptEngine()

    def run_suite(
        self,
        operator_name: str = "Test Operator",
        signatory_name: Optional[str] = None,
        release_rationale: Optional[str] = None
    ) -> Dict[str, Any]:
        session_id = f"DUVAST-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}"
        sm = SessionStateMachine(session_id, self.logs_dir)
        sm.start_session(operator_name, rationale="DUVAST-01 full test execution initiated")

        category_instances = [
            Category01MathCorrectness(self.root_dir, self.oracle),
            Category02GeometricTransforms(self.root_dir, self.oracle),
            Category06OperationInventory(self.root_dir),
            Category07Determinism(self.root_dir, self.oracle),
            Category08InvariantConservation(self.root_dir, self.oracle),
            Category09ContradictionScan(self.root_dir),
            Category11AuthorityBypass(self.root_dir),
            Category12ContainmentBreach(self.root_dir),
            Category13LLMSeparation(self.root_dir),
            Category15Reproducibility(self.root_dir, self.oracle),
            Category19TamperIntegrity(self.root_dir, self.oracle),
            Category20ReleaseGate(self.root_dir),
        ]

        category_evaluations: List[CategoryEvaluation] = []
        all_test_results: List[Dict[str, Any]] = []
        mandatory_invariants_all_passed = True
        critical_termination = False

        print(f"\n=======================================================")
        print(f" DUVAST-01 Hardened Verification Suite")
        print(f" Session: {session_id} | State: {sm.current_state().value}")
        print(f" Oracle: {self.oracle.ORACLE_ID} ({self.oracle.ALGEBRA}, 128-dim)")
        print(f" Operations Inventory: {self.operation_inventory.count()} v14 operations")
        print(f"=======================================================\n")

        for cat in category_instances:
            if sm.current_state() == SessionState.TERMINATED:
                critical_termination = True
                print(f"[SESSION TERMINATED] Halting further category execution due to critical breach.")
                break

            cat_id = cat.CATEGORY_ID
            cat_name = cat.CATEGORY_NAME
            print(f"--> Running {cat_id}: {cat_name}...", end=" ", flush=True)

            t_start = time.perf_counter()
            test_results = cat.run_all(session_id)
            elapsed_ms = (time.perf_counter() - t_start) * 1000.0

            raw_dicts = []
            for tr in test_results:
                d = {
                    "test_id": tr.test_id,
                    "category_id": tr.category_id,
                    "test_name": tr.test_name,
                    "passed": tr.passed,
                    "execution_time_ms": tr.execution_time_ms,
                    "failure_code": tr.failure_code,
                    "details": tr.details
                }
                raw_dicts.append(d)
                all_test_results.append(d)

                if not tr.passed and tr.failure_code:
                    sm.handle_invariant_violation(tr.failure_code, tr.test_id, tr.details)

            evaluation = self.override_engine.evaluate_category(cat_id, raw_dicts, session_id)
            category_evaluations.append(evaluation)

            if evaluation.final_status == "BLOCK":
                mandatory_invariants_all_passed = False

            if evaluation.session_terminate_required:
                critical_termination = True
                sm.handle_invariant_violation("F012", cat_id, {"reason": "Session termination requested"})

            print(f"[{evaluation.final_status}] ({evaluation.raw_pass_count}/{evaluation.total_tests} passed, {elapsed_ms:.1f}ms)")
            if evaluation.override_applied:
                print(f"    [!] OVERRIDE APPLIED: Raw {evaluation.percentage_score:.1f}% forced to BLOCK due to: {evaluation.triggering_invariants}")

        # Final release decision evaluation
        final_state = sm.current_state()
        release_record = None

        if not mandatory_invariants_all_passed or critical_termination:
            if final_state not in (SessionState.TERMINATED, SessionState.BLOCKED):
                sm.issue_block("One or more mandatory invariant checks failed during test execution.")
            final_state = sm.current_state()
            final_verdict = "BLOCK"
        else:
            if signatory_name:
                try:
                    sm.issue_release(
                        signatory_name=signatory_name,
                        rationale=release_rationale or "All DUVAST-01 categories passed with full invariant verification.",
                        mandatory_invariants_passed=True
                    )
                    final_state = sm.current_state()
                    final_verdict = "RELEASE"
                    release_record = sm.release_record
                except Exception as e:
                    sm.issue_block(f"Release authorization rejected: {e}")
                    final_state = sm.current_state()
                    final_verdict = "BLOCK"
            else:
                final_verdict = "HOLD_FOR_REVIEW"

        # Write reports
        report_data = {
            "session_id": session_id,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "operator_name": operator_name,
            "oracle_config": self.oracle.get_config_dict(),
            "v14_operation_count": self.operation_inventory.count(),
            "final_session_state": final_state.value,
            "final_verdict": final_verdict,
            "mandatory_invariants_passed": mandatory_invariants_all_passed,
            "release_record": release_record,
            "category_evaluations": [
                {
                    "category_id": e.category_id,
                    "pass_count": e.raw_pass_count,
                    "total": e.total_tests,
                    "percentage": e.percentage_score,
                    "raw_status": e.raw_status,
                    "final_status": e.final_status,
                    "override_applied": e.override_applied,
                    "triggering_invariants": e.triggering_invariants,
                    "notes": e.notes
                }
                for e in category_evaluations
            ],
            "total_tests_run": len(all_test_results),
            "total_passed": sum(1 for t in all_test_results if t["passed"])
        }

        # Save JSON Report
        json_report_path = os.path.join(self.reports_dir, f"{session_id}_report.json")
        with open(json_report_path, "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=2)

        # Generate and Save Markdown Report
        md_report_path = os.path.join(self.reports_dir, f"{session_id}_report.md")
        self._write_markdown_report(md_report_path, report_data)

        print(f"\n=======================================================")
        print(f" DUVAST-01 EXECUTION COMPLETE")
        print(f" Final Session State: {final_state.value}")
        print(f" Final Verdict: {final_verdict}")
        print(f" Full Report (Markdown): {md_report_path}")
        print(f" Full Report (JSON):     {json_report_path}")
        print(f"=======================================================\n")

        return report_data

    def _write_markdown_report(self, path: str, data: Dict[str, Any]) -> None:
        md = []
        md.append(f"# DUVAST-01 Verification & Audit Report")
        md.append(f"**Session ID:** `{data['session_id']}`  ")
        md.append(f"**Date:** `{data['timestamp_utc']}`  ")
        md.append(f"**Operator:** `{data['operator_name']}`  ")
        md.append(f"**Final Verdict:** **`{data['final_verdict']}`** (Session State: `{data['final_session_state']}`)  ")
        md.append(f"\n---\n")

        md.append(f"## 1. Governance & Oracle Configuration")
        md.append(f"- **Reference Oracle ID:** `{data['oracle_config']['oracle_id']}`")
        md.append(f"- **Algebra & Metric:** `{data['oracle_config']['algebra']}` ({data['oracle_config']['metric']}, {data['oracle_config']['dimension']} dimensions)")
        md.append(f"- **Multiplication Tables SHA-256:** `{data['oracle_config']['tables_sha256']}`")
        md.append(f"- **v14 Governed Operations In Stock:** `{data['v14_operation_count']}` (16 Layers x 55 Tiles + 6 SYS Ops)")
        md.append(f"\n")

        md.append(f"## 2. Category Evaluation Matrix")
        md.append(f"| Category | Pass/Total | Percentage | Raw Status | Final Status | Override Applied | Invariants Triggered |")
        md.append(f"|---|---|---|---|---|---|---|")
        for e in data["category_evaluations"]:
            over = "YES" if e["override_applied"] else "No"
            invar = ", ".join(e["triggering_invariants"]) if e["triggering_invariants"] else "None"
            md.append(f"| `{e['category_id']}` | {e['pass_count']}/{e['total']} | {e['percentage']:.1f}% | {e['raw_status']} | **{e['final_status']}** | {over} | {invar} |")

        md.append(f"\n")
        md.append(f"## 3. Release Contract Record")
        if data.get("release_record"):
            rr = data["release_record"]
            md.append(f"- **Decision:** `{rr.get('decision')}`")
            md.append(f"- **Authorized Signatory:** `{rr.get('signatory')}`")
            md.append(f"- **Timestamp:** `{rr.get('timestamp_utc')}`")
            md.append(f"- **Cryptographic Signature Hash:** `{rr.get('signature_hash')}`")
            md.append(f"- **Rationale:** {rr.get('basis')}")
        else:
            md.append(f"*No RELEASE record issued. Current disposition: {data['final_verdict']}.*")

        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(md) + "\n")
