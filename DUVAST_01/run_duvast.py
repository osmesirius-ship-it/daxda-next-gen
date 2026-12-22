#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Command Line Test Runner
==================================
Usage:
    python3 run_duvast.py [--signatory "Nicole Bess"] [--operator "Test Lead"]
"""

import sys
import os
import argparse

# Ensure local packages are on path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from duvast.runner import DuvastRunner


def main():
    parser = argparse.ArgumentParser(description="DUVAST-01 Test Suite Orchestrator")
    parser.add_argument("--operator", default="Nicole Bess (Test Lead)", help="Name of test operator")
    parser.add_argument("--signatory", default="Nicole Bess", help="Name of authorized release signatory")
    parser.add_argument("--rationale", default="Production gate validation against DAXDA v14 886-op pipeline", help="Release rationale")
    parser.add_argument("--root-dir", default=current_dir, help="Root directory for DUVAST logs and evidence")
    args = parser.parse_args()

    runner = DuvastRunner(root_dir=args.root_dir)
    report = runner.run_suite(
        operator_name=args.operator,
        signatory_name=args.signatory,
        release_rationale=args.rationale
    )

    if report.get("final_verdict") in ("RELEASE", "HOLD_FOR_REVIEW"):
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
