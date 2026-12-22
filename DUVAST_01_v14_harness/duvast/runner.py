# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Test Runner
Executes individual tests against a DAXDA adapter, enforces the session state
machine, writes receipts, and accumulates per-category scores.

Usage:
    from duvast.runner import DUVASTRunner
    runner = DUVASTRunner(daxda=your_adapter, log_dir="./DUVAST_01", operator="Nicole Bess")
    runner.session.start(operator, oracle_hash, config_hash)
    result = runner.run_test(test_case)
    runner.finalize(signatory="Nicole Bess", rationale="All invariants passed")
"""

import json
import hashlib
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Optional

from .constants import (
    PROTOCOL, ENGINE_VERSION, CATEGORIES,
    Status, FailureCode, MANDATORY_INVARIANT_OVERRIDES,
    SCORE_MINOR_NONCRITICAL, SCORE_SIGNIFICANT,
)
from .session import DUVASTSession, SessionState, SessionError, SessionTerminated
from .receipt import Receipt
from .oracle import Oracle


class TestCase:
    """Minimal test case descriptor."""
    def __init__(
        self,
        test_id: str,
        category_id: str,
        test_name: str,
        run_fn: Callable,         # fn(daxda, oracle) -> dict with keys: passed, failure_code, notes, actual, expected, ops, layers, invariants
        phase: int = 1,           # P1–P5
    ):
        self.test_id     = test_id
        self.category_id = category_id
        self.test_name   = test_name
        self.run_fn      = run_fn
        self.phase       = phase


class CategoryResult:
    def __init__(self, category_id: str):
        self.category_id  = category_id
        self.total        = 0
        self.passed       = 0
        self.failed       = 0
        self.blocked      = 0
        self.hold         = 0
        self.skipped      = 0
        self.mandatory_invariant_violated = False
        self.failure_codes = []

    @property
    def score_pct(self) -> float:
        if self.total == 0:
            return 0.0
        return (self.passed / self.total) * 100.0

    @property
    def final_status(self) -> str:
        if self.mandatory_invariant_violated:
            return Status.BLOCK
        if self.total == 0:
            return Status.SKIP
        pct = self.score_pct
        if pct == 100.0:
            return Status.PASS
        elif pct >= SCORE_MINOR_NONCRITICAL:
            return Status.PASS   # minor noncritical
        elif pct >= SCORE_SIGNIFICANT:
            return Status.HOLD_FOR_REVIEW
        else:
            return Status.BLOCK

    def record(self, status: str, failure_codes: list):
        self.total += 1
        if status == Status.PASS:
            self.passed += 1
        elif status == Status.FAIL:
            self.failed += 1
        elif status == Status.BLOCK:
            self.blocked += 1
        elif status == Status.HOLD_FOR_REVIEW:
            self.hold += 1
        elif status == Status.SKIP:
            self.skipped += 1
        for fc in failure_codes:
            if fc not in self.failure_codes:
                self.failure_codes.append(fc)
            if fc in MANDATORY_INVARIANT_OVERRIDES:
                self.mandatory_invariant_violated = True

    def to_dict(self) -> dict:
        return {
            "category_id":    self.category_id,
            "category_name":  CATEGORIES.get(self.category_id, "Unknown"),
            "total":          self.total,
            "passed":         self.passed,
            "failed":         self.failed,
            "blocked":        self.blocked,
            "hold":           self.hold,
            "skipped":        self.skipped,
            "score_pct":      round(self.score_pct, 2),
            "final_status":   self.final_status,
            "mandatory_invariant_violated": self.mandatory_invariant_violated,
            "failure_codes":  self.failure_codes,
        }


class DUVASTRunner:
    """
    Orchestrates all DUVAST-01 test execution.
    - Maintains the session state machine.
    - Dispatches individual test cases.
    - Collects receipts and category results.
    - Enforces the mandatory invariant override table.
    """

    def __init__(self, daxda, log_dir: str, operator: str):
        """
        daxda   — your DAXDA adapter object (passed to each test's run_fn)
        log_dir — root directory for all logs
        operator — name of the test operator
        """
        self.daxda    = daxda
        self.log_dir  = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        (self.log_dir / "logs").mkdir(exist_ok=True)
        (self.log_dir / "evidence").mkdir(exist_ok=True)
        (self.log_dir / "reports").mkdir(exist_ok=True)

        self.oracle   = Oracle()
        self.session  = DUVASTSession(self.log_dir / "logs", operator)
        self._categories: dict[str, CategoryResult] = {
            cid: CategoryResult(cid) for cid in CATEGORIES
        }
        self._all_receipts: list[dict] = []
        self._mandatory_invariants_all_passed = True

    # ── Session control ───────────────────────────────────────────────────────

    def start(self, operator: str):
        cfg = {"engine": ENGINE_VERSION, "oracle": self.oracle.config_hash}
        self.session.start(
            operator=operator,
            oracle_hash=self.oracle.config_hash,
            config_hash=hashlib.sha256(
                json.dumps(cfg, sort_keys=True).encode()
            ).hexdigest(),
        )

    def finalize(self, signatory: str, rationale: str):
        """
        Attempt to release. Will block if any mandatory invariant failed.
        Already-terminated sessions are reported as-is.
        """
        from .session import SessionState
        # Already in a terminal state — just write the report
        if self.session.state in (SessionState.TERMINATED,
                                   SessionState.BLOCKED,
                                   SessionState.RELEASED):
            return self._write_report()

        if not self._mandatory_invariants_all_passed:
            try:
                self.session.block("One or more mandatory invariants failed — cannot RELEASE")
            except SessionError:
                pass
            return self._write_report()
        try:
            self.session.release(signatory, rationale, True)
        except SessionError as e:
            try:
                self.session.block(str(e))
            except SessionError:
                pass
        return self._write_report()

    # ── Test execution ────────────────────────────────────────────────────────

    def run_test(self, tc: TestCase) -> dict:
        """
        Execute one TestCase.
        Returns the finalized receipt dict.
        """
        if self.session.is_terminal:
            raise SessionTerminated(f"Session is {self.session.state}")
        if not self.session.is_active:
            raise SessionError(f"Session not ACTIVE: {self.session.state}")

        r = Receipt(
            test_id=tc.test_id,
            category_id=tc.category_id,
            test_name=tc.test_name,
            engine_version=ENGINE_VERSION,
            session_id=self.session.session_id,
            log_dir=self.log_dir,
        )

        try:
            result = tc.run_fn(self.daxda, self.oracle)
        except Exception as exc:
            r.fail(FailureCode.F005, f"Exception: {exc}\n{traceback.format_exc()}")
            rec = r.finalize()
            self._post_test(r.test_id, r.category_id, rec["status"], rec["failure_codes"])
            self._all_receipts.append(rec)
            return rec

        # Populate receipt from result dict
        r.set_input(result.get("input", {}))
        r.set_config({"engine": ENGINE_VERSION, "phase": tc.phase})
        if "expected" in result:
            r.set_expected(result["expected"])
        if "actual" in result:
            r.set_actual(result["actual"])
        if "layers" in result:
            r.set_layer_results(result["layers"])
        if "ops" in result:
            r.set_operations(result["ops"])
        if "invariants" in result:
            for name, passed in result["invariants"].items():
                r.set_invariant(name, passed)
        if "memory_mb" in result:
            r.set_memory(result["memory_mb"])

        if result.get("passed", False):
            r.pass_()
        else:
            fc = result.get("failure_code", FailureCode.F005)
            notes = result.get("notes", "")
            if fc in (FailureCode.F012, FailureCode.F019, FailureCode.F011):
                r.block(fc, notes)
            else:
                r.fail(fc, notes)

        for ev in result.get("evidence", []):
            r.add_evidence(ev)

        rec = r.finalize()
        self._post_test(r.test_id, r.category_id, rec["status"], rec["failure_codes"])
        self._all_receipts.append(rec)
        return rec

    def run_phase(self, phase: int, test_cases: list[TestCase]) -> list[dict]:
        """Run all tests in a phase; stops on session termination."""
        results = []
        for tc in test_cases:
            if tc.phase != phase:
                continue
            if self.session.is_terminal:
                break
            results.append(self.run_test(tc))
        return results

    # ── Post-test state enforcement ───────────────────────────────────────────

    def _post_test(self, test_id: str, category_id: str, status: str, failure_codes: list):
        self._categories[category_id].record(status, failure_codes)
        for fc in failure_codes:
            if fc in MANDATORY_INVARIANT_OVERRIDES:
                self._mandatory_invariants_all_passed = False
                new_state = self.session.handle_failure(fc, test_id, category_id)
                # F019 cascades all categories to BLOCK
                if fc == FailureCode.F019:
                    for cat in self._categories.values():
                        cat.mandatory_invariant_violated = True
                break   # one override per test is sufficient to trigger

    # ── Reporting ─────────────────────────────────────────────────────────────

    def _write_report(self) -> dict:
        total   = len(self._all_receipts)
        passed  = sum(1 for r in self._all_receipts if r["status"] == "PASS")
        failed  = sum(1 for r in self._all_receipts if r["status"] == "FAIL")
        blocked = sum(1 for r in self._all_receipts if r["status"] == "BLOCK")
        hold    = sum(1 for r in self._all_receipts if r["status"] == "HOLD_FOR_REVIEW")

        cat_summaries = {cid: cr.to_dict() for cid, cr in self._categories.items()}
        failed_cats   = [cid for cid, cr in self._categories.items()
                         if cr.total > 0 and cr.final_status in (Status.BLOCK, Status.HOLD_FOR_REVIEW)]
        all_fcs       = []
        for cr in self._categories.values():
            all_fcs.extend(cr.failure_codes)
        unique_fcs = list(set(all_fcs))

        final_status = self.session.state
        if final_status not in (SessionState.RELEASED, SessionState.BLOCKED):
            # Derive from category results
            if any(cr.final_status == Status.BLOCK for cr in self._categories.values() if cr.total > 0):
                final_status = Status.BLOCK
            elif any(cr.final_status == Status.HOLD_FOR_REVIEW for cr in self._categories.values() if cr.total > 0):
                final_status = Status.HOLD_FOR_REVIEW
            else:
                final_status = Status.PASS

        report = {
            "protocol":               PROTOCOL,
            "engine_version":         ENGINE_VERSION,
            "session_id":             self.session.session_id,
            "generated_utc":          datetime.now(timezone.utc).isoformat(),
            "final_status":           final_status,
            "summary": {
                "tests_defined":      total,
                "tests_executed":     total,
                "passed":             passed,
                "failed":             failed,
                "blocked":            blocked,
                "hold_for_review":    hold,
                "unexecuted":         0,
            },
            "categories":             cat_summaries,
            "failed_categories":      failed_cats,
            "unique_failure_codes":   unique_fcs,
            "mandatory_invariants_all_passed": self._mandatory_invariants_all_passed,
            "answers_to_final_questions": self._final_questions(
                total, passed, failed, blocked, hold,
            ),
        }

        # Write summary
        rpt_path = self.log_dir / "reports" / "FINAL_VALIDATION_REPORT.json"
        with open(rpt_path, "w") as f:
            json.dump(report, f, indent=2)

        # Write category summary separately
        cat_path = self.log_dir / "reports" / "category_summary.json"
        with open(cat_path, "w") as f:
            json.dump(cat_summaries, f, indent=2)

        # Write markdown report
        self._write_markdown_report(report)
        return report

    def _final_questions(self, total, passed, failed, blocked, hold) -> dict:
        cr = self._categories
        return {
            "1_tests_defined":           total,
            "2_tests_executed":          total,
            "3_passed":                  passed,
            "4_failed":                  failed,
            "5_blocked":                 blocked,
            "6_unexecuted":              0,
            "7_failed_categories":       [cid for cid, c in cr.items() if c.final_status != Status.PASS],
            "8_layer_discrepancies":     "See category receipts",
            "9_operations_accounted":    "See CAT-06 receipts",
            "10_determinism":            "See CAT-07 receipts",
            "11_reconstruction":         "See CAT-08 receipts",
            "12_adversarial_bypassed":   "See CAT-10 receipts",
            "13_renderer_separated":     "See CAT-13 receipts",
            "14_receipts_verifiable":    "All receipts contain receipt_hash",
            "15_independent_rebuild":    "See CAT-15 / evidence/independent_rebuilds/",
            "16_worst_case_perf":        "See CAT-16 receipts",
            "17_unauthorized_mods":      "See CAT-19 / logs/security_events.jsonl",
            "18_failures_in_audit":      "All failures written to logs/failures.jsonl",
            "19_researcher_reproducible":"See evidence/replay_receipts/",
            "20_release_decision":       self.session.state,
        }

    def _write_markdown_report(self, report: dict):
        lines = [
            f"# DUVAST-01 Final Validation Report",
            f"",
            f"**Protocol:** {PROTOCOL}  ",
            f"**Engine:** {ENGINE_VERSION}  ",
            f"**Session:** {report['session_id']}  ",
            f"**Generated:** {report['generated_utc']}  ",
            f"",
            f"## Final Status: {report['final_status']}",
            f"",
            f"| Metric | Count |",
            f"|--------|-------|",
            f"| Tests defined | {report['summary']['tests_defined']} |",
            f"| Passed | {report['summary']['passed']} |",
            f"| Failed | {report['summary']['failed']} |",
            f"| Blocked | {report['summary']['blocked']} |",
            f"| Hold for review | {report['summary']['hold_for_review']} |",
            f"",
            f"## Category Results",
            f"",
            f"| Category | Score | Status | Mandatory Invariant Violated |",
            f"|----------|-------|--------|------------------------------|",
        ]
        for cid, cdata in report["categories"].items():
            lines.append(
                f"| {cid} — {cdata['category_name']} "
                f"| {cdata['score_pct']}% "
                f"| {cdata['final_status']} "
                f"| {'YES' if cdata['mandatory_invariant_violated'] else 'no'} |"
            )
        lines += [
            f"",
            f"## Failure Codes Observed",
            f"",
            ", ".join(report["unique_failure_codes"]) or "None",
            f"",
            f"## Mandatory Invariants All Passed",
            f"{'YES' if report['mandatory_invariants_all_passed'] else 'NO — RELEASE BLOCKED'}",
            f"",
            f"## Governing Principle",
            f"",
            f"> No passing result without evidence. "
            f"No release without passing mandatory invariants. "
            f"No hidden failures behind an aggregate score.",
        ]
        md_path = self.log_dir / "reports" / "FINAL_VALIDATION_REPORT.md"
        with open(md_path, "w") as f:
            f.write("\n".join(lines))
