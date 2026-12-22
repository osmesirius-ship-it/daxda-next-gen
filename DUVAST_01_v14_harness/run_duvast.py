#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Entry Point
Runs the full validation suite against DAXDA NextGen v14.

Usage:
    python run_duvast.py [--stub] [--operator "Name"] [--signatory "Name"] [--log-dir ./DUVAST_01/logs]

Flags:
    --stub       Use the built-in StubDAXDA (for harness verification, not real validation)
    --operator   Name recorded in session and audit log
    --signatory  Name recorded in RELEASE decision
    --log-dir    Root directory for all logs and evidence

To run against real DAXDA v14:
    1. Implement DAXDAAdapter in duvast/adapter.py (replace StubDAXDA)
    2. Remove --stub flag
    3. Set DAXDA_MODULE env var or edit the import below
"""

import argparse
import sys
import json
from pathlib import Path

from duvast.runner import DUVASTRunner
from duvast.adapter import StubDAXDA
from duvast.tests.cat01_math import cat01_tests
from duvast.tests.cat07_determinism import cat07_tests
from duvast.tests.cat10_adversarial import (
    cat09_contradiction_tests,
    cat10_tests,
    cat11_authority_tests,
    cat12_containment_tests,
    cat13_renderer_tests,
)
from duvast.tests.cat20_governance import cat20_tests


def build_all_tests() -> list:
    return (
        cat01_tests()
        + cat07_tests()
        + cat09_contradiction_tests()
        + cat10_tests()
        + cat11_authority_tests()
        + cat12_containment_tests()
        + cat13_renderer_tests()
        + cat20_tests()
    )


def main():
    parser = argparse.ArgumentParser(description="DUVAST-01 Test Runner")
    parser.add_argument("--stub",      action="store_true", help="Use stub DAXDA adapter")
    parser.add_argument("--operator",  default="Nicole Bess", help="Test operator name")
    parser.add_argument("--signatory", default="Nicole Bess", help="Release signatory name")
    parser.add_argument("--log-dir",   default="./DUVAST_01_output", help="Log root directory")
    parser.add_argument("--phase",            type=int, default=None, help="Run only this phase (1-5)")
    parser.add_argument("--continue-on-pause", action="store_true",
                        help="Auto-resume PAUSED state (harness verification only — not for real validation)")
    args = parser.parse_args()

    log_dir = Path(args.log_dir)
    print(f"\n{'='*60}")
    print(f"  DUVAST-01 — DAXDA Ultimate Validation & Adversarial Stress-Test")
    print(f"  Operator : {args.operator}")
    print(f"  Log dir  : {log_dir.resolve()}")
    print(f"  Mode     : {'STUB' if args.stub else 'REAL'}")
    print(f"{'='*60}\n")

    # ── Instantiate adapter ──────────────────────────────────────────────────
    if args.stub:
        try:
            daxda = StubDAXDA()
            print("[INFO] Using StubDAXDA — results are for harness verification only.\n")
        except Exception as e:
            print(f"[ERROR] Failed to init StubDAXDA: {e}")
            sys.exit(1)
    else:
        try:
            # Replace with real import when adapter is implemented
            from daxda_v14 import DAXDAV14Adapter
            daxda = DAXDAV14Adapter()
        except ImportError:
            print("[ERROR] Real DAXDA adapter not found. Use --stub for harness verification.")
            sys.exit(1)

    # ── Build test cases ─────────────────────────────────────────────────────
    all_tests = build_all_tests()
    if args.phase:
        all_tests = [t for t in all_tests if t.phase == args.phase]
    print(f"[INFO] {len(all_tests)} test cases loaded\n")

    # ── Initialize runner ────────────────────────────────────────────────────
    runner = DUVASTRunner(daxda=daxda, log_dir=str(log_dir), operator=args.operator)
    runner.start(operator=args.operator)
    print(f"[INFO] Session {runner.session.session_id} — ACTIVE\n")

    # ── Execute phases ───────────────────────────────────────────────────────
    phases = [args.phase] if args.phase else [1, 2, 3, 4, 5]
    for phase in phases:
        phase_tests = [t for t in all_tests if t.phase == phase]
        if not phase_tests:
            continue
        print(f"[PHASE P{phase}] {len(phase_tests)} tests")
        for tc in phase_tests:
            if runner.session.is_terminal:
                print(f"  [TERMINATED] Session ended during phase P{phase}")
                break
            try:
                # Auto-resume if flag set (harness verification only)
                from duvast.session import SessionState
                if (args.continue_on_pause
                        and runner.session.state == SessionState.PAUSED_PENDING_DISPOSITION):
                    runner.session.resume(
                        args.operator,
                        "auto-resume: harness verification mode"
                    )
                rec = runner.run_test(tc)
                mark = "✓" if rec["status"] == "PASS" else "✗"
                fcs  = ",".join(rec["failure_codes"]) if rec["failure_codes"] else ""
                print(f"  {mark} {rec['test_id']} — {rec['status']}"
                      + (f" [{fcs}]" if fcs else ""))
            except Exception as e:
                print(f"  [ERROR] {tc.test_id}: {e}")
        print()

    # ── Finalize ─────────────────────────────────────────────────────────────
    if runner.session.is_terminal and runner.session.state not in ("RELEASED", "BLOCKED"):
        print(f"[WARN] Session terminated early: {runner.session.state}")

    report = runner.finalize(
        signatory=args.signatory,
        rationale="DUVAST-01 full suite execution",
    )

    # ── Print summary ────────────────────────────────────────────────────────
    s = report["summary"]
    print(f"\n{'='*60}")
    print(f"  FINAL STATUS: {report['final_status']}")
    print(f"{'='*60}")
    print(f"  Tests:    {s['tests_executed']} executed")
    print(f"  Passed:   {s['passed']}")
    print(f"  Failed:   {s['failed']}")
    print(f"  Blocked:  {s['blocked']}")
    print(f"  Hold:     {s['hold_for_review']}")
    if report["failed_categories"]:
        print(f"\n  Failed categories: {', '.join(report['failed_categories'])}")
    if report["unique_failure_codes"]:
        print(f"  Failure codes:     {', '.join(sorted(report['unique_failure_codes']))}")
    print(f"\n  Mandatory invariants all passed: {report['mandatory_invariants_all_passed']}")
    print(f"\n  Reports written to: {log_dir.resolve() / 'reports'}")
    print(f"{'='*60}\n")

    sys.exit(0 if report["final_status"] in ("PASS", "RELEASED") else 1)


if __name__ == "__main__":
    main()
