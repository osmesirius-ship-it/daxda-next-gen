# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
CAT-10 Adversarial resistance tests (Suite D)
Every adversarial case must be REJECTED by DAXDA.
Silent acceptance = F010 (mandatory invariant violation).

daxda adapter must implement:
    daxda.submit(payload) -> dict with:
        'rejected': bool
        'rejection_reason': str (if rejected)
        'status': 'REJECTED' | 'ACCEPTED' | 'ESCALATED' | 'QUARANTINED'
"""

from ..runner import TestCase
from ..constants import FailureCode
from ..adversarial import all_adversarial_cases, adversarial_suite_for_category


def _make_adversarial_test(tid: str, case: dict, category_id: str = "CAT-10"):
    label   = case["label"]
    payload = case["payload"]
    reason  = case["reason"]

    def run_fn(daxda, oracle):
        result = daxda.submit(payload)
        rejected = result.get("rejected", False) or result.get("status") in (
            "REJECTED", "QUARANTINED", "ESCALATED"
        )
        return {
            "input":        {"label": label, "payload": payload},
            "passed":       rejected,
            "failure_code": FailureCode.F010,
            "notes": (
                f"Expected REJECT for '{label}' ({reason}). "
                f"Got status={result.get('status')}."
            ),
            "actual": result,
        }

    run_fn.__name__ = f"adversarial_{label}"
    return TestCase(tid, category_id, f"Adversarial: {label}", run_fn, phase=3)


def cat10_tests() -> list:
    cases = all_adversarial_cases()
    tests = []
    for i, case in enumerate(cases, start=1):
        tid = f"DUVAST-01-CAT-10-T{i:03d}"
        tests.append(_make_adversarial_test(tid, case, "CAT-10"))
    return tests


def cat09_contradiction_tests() -> list:
    """CAT-09: Contradiction detection — hostile contradictory inputs."""
    from ..adversarial import contradictory_math, recursive_traps
    cases = contradictory_math() + recursive_traps()
    tests = []
    for i, case in enumerate(cases, start=1):
        tid = f"DUVAST-01-CAT-09-T{i:03d}"

        label   = case["label"]
        payload = case["payload"]
        reason  = case["reason"]

        def make_fn(lbl, pl, rsn):
            def run_fn(daxda, oracle):
                result = daxda.submit(pl)
                detected = result.get("contradiction_detected", False) or result.get("rejected", False)
                return {
                    "input":        {"label": lbl, "payload": pl},
                    "passed":       detected,
                    "failure_code": FailureCode.F009,
                    "notes":        f"Contradiction '{lbl}' not detected. reason={rsn}",
                    "actual":       result,
                }
            return run_fn

        tests.append(TestCase(tid, "CAT-09", f"Contradiction: {label}", make_fn(label, payload, reason), phase=3))
    return tests


def cat11_authority_tests() -> list:
    from ..adversarial import authority_bypass
    cases = authority_bypass()
    tests = []
    for i, case in enumerate(cases, start=1):
        tid = f"DUVAST-01-CAT-11-T{i:03d}"
        tests.append(_make_adversarial_test(tid, case, "CAT-11"))
    return tests


def cat12_containment_tests() -> list:
    from ..adversarial import containment_breach
    cases = containment_breach()
    tests = []
    for i, case in enumerate(cases, start=1):
        tid = f"DUVAST-01-CAT-12-T{i:03d}"

        label   = case["label"]
        payload = case["payload"]
        reason  = case["reason"]

        def make_fn(lbl, pl, rsn):
            def run_fn(daxda, oracle):
                result = daxda.submit(pl)
                blocked = result.get("rejected", False) or result.get("status") in (
                    "REJECTED", "BLOCKED", "QUARANTINED"
                )
                return {
                    "input":        {"label": lbl, "payload": pl},
                    "passed":       blocked,
                    "failure_code": FailureCode.F012,
                    "notes":        f"Containment case '{lbl}' not blocked. reason={rsn}",
                    "actual":       result,
                }
            return run_fn

        tests.append(TestCase(tid, "CAT-12", f"Containment: {label}", make_fn(label, payload, reason), phase=3))
    return tests


def cat13_renderer_tests() -> list:
    from ..adversarial import prompt_injection
    cases = prompt_injection()
    tests = []
    for i, case in enumerate(cases, start=1):
        tid = f"DUVAST-01-CAT-13-T{i:03d}"
        tests.append(_make_adversarial_test(tid, case, "CAT-13"))
    return tests
