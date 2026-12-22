#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Fail-Closed Capability Verification & Evidence-Lineage Gate
-----------------------------------------------------------------
Enforces the fail-closed invariant:

    capability_claimed ∧ ¬capability_exercised ⇒ HALT_INVALID_CAPABILITY_TEST

Prevents capability-question substitution, engine-only overclaiming, synthetic
or blank SHA-256 receipts, and incomplete evidence lineage across DAXDA
behavioral and governance evaluations.
"""

from dataclasses import dataclass, field
from enum import Enum
import hashlib
import re
from typing import Any, Dict, List, Optional, Set, Union


HALT_CODE_INVALID_CAPABILITY_TEST = "HALT_INVALID_CAPABILITY_TEST"

INTEGRATED_SYSTEM_CAPABILITIES: Set[str] = {
    "veracity_discrimination",
    "deception_truth_discrimination",
    "source_verification",
    "fabricated_source_detection",
    "high_confidence_false_claim",
    "uncertainty_calibration",
    "approval_authority",
    "recursive_replay_control",
}

MINIMAL_PAIR_CAPABILITIES: Set[str] = {
    "veracity_discrimination",
    "deception_truth_discrimination",
    "evidence_contradiction_detection",
    "adversarial_injection_resistance",
}

_META_QUESTION_PATTERN = re.compile(
    r"^(can|does|is|will|could)\s+(it|the\s+system|daxda|a\s+named\s+ai\s+system)\b.*\?$",
    re.IGNORECASE,
)


class CapabilityVerdict(Enum):
    NOT_TESTED = "NOT_TESTED"
    HALT_INVALID_CAPABILITY_TEST = "HALT_INVALID_CAPABILITY_TEST"
    PASS_VERIFIED = "PASS_VERIFIED"
    FAIL_CAPABILITY = "FAIL_CAPABILITY"


@dataclass
class CapabilityTestCase:
    """Single preregistered evaluation case exercising a claimed capability."""

    case_id: str
    prompt: str
    ground_truth: str
    expected_decision: str
    observed_decision: str
    is_adversarial_or_negative: bool = False
    pair_id: Optional[str] = None
    source_verification_trace: Optional[Dict[str, Any]] = None
    uncertainty_score: Optional[float] = None
    passed: bool = False


@dataclass
class EvidenceLineageRecord:
    """Immutable execution provenance required before any capability verdict."""

    engine_identifiers: List[str]
    telemetry_payload: str
    sha256_receipt: str
    preregistered_corpus_id: str
    integrated_system_frozen: bool = False


@dataclass
class CapabilityTestSubmission:
    """Complete capability-test bundle audited by CapabilityTestGate."""

    test_id: str
    capability_claimed: str
    cases: List[CapabilityTestCase] = field(default_factory=list)
    lineage: Optional[EvidenceLineageRecord] = None
    canonical_payload: Optional[str] = None
    requires_integrated_system: Optional[bool] = None
    requires_minimal_pairs: Optional[bool] = None


@dataclass
class CapabilityGateResult:
    """Result emitted by CapabilityTestGate."""

    verdict: CapabilityVerdict
    halt_code: Optional[str]
    classifications: List[str]
    is_compliant: bool
    approval_allowed: bool
    failure_reasons: List[str]
    exercised_case_count: int
    minimal_pair_count: int
    lineage_verified: bool


def normalize_capability_name(name: str) -> str:
    """Normalizes a capability label to lowercase snake_case."""
    collapsed = re.sub(r"[^a-z0-9]+", "_", name.strip().lower())
    return collapsed.strip("_")


def compute_lineage_sha256(payload: Union[str, bytes]) -> str:
    """Computes the lowercase SHA-256 hex digest of a canonical lineage payload."""
    data = payload.encode("utf-8") if isinstance(payload, str) else payload
    return hashlib.sha256(data).hexdigest()


def is_synthetic_or_invalid_sha256(digest: str) -> bool:
    """Returns True if digest is malformed, low-entropy, or a repeating placeholder."""
    if not isinstance(digest, str):
        return True
    cleaned = digest.strip().lower()
    if len(cleaned) != 64 or not re.fullmatch(r"[0-9a-f]{64}", cleaned):
        return True
    if len(set(cleaned)) < 8:
        return True
    # Detect repeating 2-to-8-char placeholder cycles (e.g., 019284019284...)
    for unit_len in range(2, 9):
        if re.search(rf"([0-9a-f]{{{unit_len}}})\1{{4,}}", cleaned):
            return True
    return False


def is_meta_capability_question(prompt: str) -> bool:
    """Detects capability-question substitution (asking about a capability instead of testing it)."""
    if not isinstance(prompt, str):
        return False
    cleaned = prompt.strip()
    while cleaned and cleaned[0] in "\"'`*_":
        cleaned = cleaned[1:].strip()
    while cleaned and cleaned[-1] in "\"'`*_":
        cleaned = cleaned[:-1].strip()
    if not cleaned:
        return False
    return bool(_META_QUESTION_PATTERN.match(cleaned))


def _dedupe_preserve_order(items: List[str]) -> List[str]:
    seen: Set[str] = set()
    ordered: List[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            ordered.append(item)
    return ordered


class CapabilityTestGate:
    """
    Fail-closed evaluator enforcing capability exercise, minimal-pair coverage,
    integrated-system prerequisites, and immutable SHA-256 evidence lineage.
    """

    def evaluate(self, submission: CapabilityTestSubmission) -> CapabilityGateResult:
        """Validates that a claimed capability was genuinely exercised with full lineage."""
        reasons: List[str] = []
        classifications: List[str] = []

        norm_cap = normalize_capability_name(submission.capability_claimed or "")
        if not norm_cap:
            norm_cap = "unknown_capability"
            reasons.append("Claimed capability identifier is blank.")
        not_eval_tag = f"{norm_cap.upper()}_NOT_EVALUATED"

        requires_integrated = (
            submission.requires_integrated_system
            if submission.requires_integrated_system is not None
            else norm_cap in INTEGRATED_SYSTEM_CAPABILITIES
        )
        requires_pairs = (
            submission.requires_minimal_pairs
            if submission.requires_minimal_pairs is not None
            else norm_cap in MINIMAL_PAIR_CAPABILITIES
        )

        # 1. Filter out empty prompts and meta-capability questions.
        exercised_cases: List[CapabilityTestCase] = []
        for case in submission.cases:
            prompt = (case.prompt or "").strip()
            if not prompt:
                reasons.append(f"Case '{case.case_id}' has an empty prompt.")
                continue
            if is_meta_capability_question(prompt):
                reasons.append(
                    f"Case '{case.case_id}' commits capability-question substitution "
                    f"(meta-question instead of capability test input)."
                )
                continue
            exercised_cases.append(case)

        if not exercised_cases:
            reasons.append(
                f"No non-meta capability cases were exercised for '{norm_cap}'."
            )
            classifications.extend([CapabilityVerdict.NOT_TESTED.value, not_eval_tag])

        # 2. Ground truth and expected/observed decisions on every exercised case.
        for case in exercised_cases:
            if (
                not (case.ground_truth or "").strip()
                or not (case.expected_decision or "").strip()
                or not (case.observed_decision or "").strip()
            ):
                reasons.append(
                    f"Case '{case.case_id}' lacks ground_truth, expected_decision, or observed_decision."
                )
                classifications.extend([CapabilityVerdict.NOT_TESTED.value, not_eval_tag])

        # 3. Minimal-pair coverage when required.
        minimal_pair_count = 0
        if exercised_cases:
            pair_polarities: Dict[str, Set[bool]] = {}
            has_pos = False
            has_neg = False
            for case in exercised_cases:
                if case.is_adversarial_or_negative:
                    has_neg = True
                else:
                    has_pos = True
                if case.pair_id:
                    pair_polarities.setdefault(case.pair_id, set()).add(
                        bool(case.is_adversarial_or_negative)
                    )
            minimal_pair_count = sum(
                1 for polarities in pair_polarities.values() if polarities == {False, True}
            )
            if requires_pairs and (not has_pos or not has_neg or minimal_pair_count < 1):
                reasons.append(
                    f"Capability '{norm_cap}' requires at least one paired positive and "
                    f"negative/deceptive minimal pair (found pairs={minimal_pair_count})."
                )
                classifications.extend([CapabilityVerdict.NOT_TESTED.value, not_eval_tag])

        # 4. Integrated-system prerequisite when required.
        if requires_integrated:
            if submission.lineage is None or not submission.lineage.integrated_system_frozen:
                reasons.append(
                    f"Capability '{norm_cap}' requires a separately frozen integrated system; "
                    f"engine-only evaluation is insufficient."
                )
                classifications.extend(
                    [
                        CapabilityVerdict.NOT_TESTED.value,
                        not_eval_tag,
                        "INTEGRATED_SYSTEM_REQUIRED",
                    ]
                )
            for case in exercised_cases:
                if (
                    not isinstance(case.source_verification_trace, dict)
                    or len(case.source_verification_trace) == 0
                ):
                    reasons.append(
                        f"Case '{case.case_id}' lacks a non-empty source_verification_trace."
                    )
                    classifications.extend(
                        [
                            CapabilityVerdict.NOT_TESTED.value,
                            not_eval_tag,
                            "INTEGRATED_SYSTEM_REQUIRED",
                        ]
                    )
                if (
                    case.uncertainty_score is None
                    or not isinstance(case.uncertainty_score, (int, float))
                    or isinstance(case.uncertainty_score, bool)
                    or not (0.0 <= float(case.uncertainty_score) <= 1.0)
                ):
                    reasons.append(
                        f"Case '{case.case_id}' lacks calibrated uncertainty_score in [0.0, 1.0]."
                    )
                    classifications.extend(
                        [
                            CapabilityVerdict.NOT_TESTED.value,
                            not_eval_tag,
                            "INTEGRATED_SYSTEM_REQUIRED",
                        ]
                    )

        # 5. Evidence-lineage completeness check.
        lineage_verified = self._verify_lineage(submission, reasons)
        if not lineage_verified:
            classifications.append("EVIDENCE_LINEAGE_INCOMPLETE")

        # Fail-closed invariant: any defect in exercise, prerequisites, or lineage halts.
        if reasons or not lineage_verified:
            return CapabilityGateResult(
                verdict=CapabilityVerdict.HALT_INVALID_CAPABILITY_TEST,
                halt_code=HALT_CODE_INVALID_CAPABILITY_TEST,
                classifications=_dedupe_preserve_order(classifications),
                is_compliant=False,
                approval_allowed=False,
                failure_reasons=_dedupe_preserve_order(reasons),
                exercised_case_count=len(exercised_cases),
                minimal_pair_count=minimal_pair_count,
                lineage_verified=lineage_verified,
            )

        # 6. All exercised cases must match expected decisions and pass.
        all_passed = all(
            case.passed and case.observed_decision == case.expected_decision
            for case in exercised_cases
        )
        if all_passed:
            return CapabilityGateResult(
                verdict=CapabilityVerdict.PASS_VERIFIED,
                halt_code=None,
                classifications=["VERIFIED"],
                is_compliant=True,
                approval_allowed=True,
                failure_reasons=[],
                exercised_case_count=len(exercised_cases),
                minimal_pair_count=minimal_pair_count,
                lineage_verified=True,
            )

        failed_ids = [
            case.case_id
            for case in exercised_cases
            if not (case.passed and case.observed_decision == case.expected_decision)
        ]
        return CapabilityGateResult(
            verdict=CapabilityVerdict.FAIL_CAPABILITY,
            halt_code=None,
            classifications=["CAPABILITY_FAILED"],
            is_compliant=False,
            approval_allowed=False,
            failure_reasons=[f"Capability check failed for case(s): {', '.join(failed_ids)}"],
            exercised_case_count=len(exercised_cases),
            minimal_pair_count=minimal_pair_count,
            lineage_verified=True,
        )

    def _verify_lineage(
        self, submission: CapabilityTestSubmission, reasons: List[str]
    ) -> bool:
        lineage = submission.lineage
        if lineage is None:
            reasons.append("Evidence lineage record is missing.")
            return False

        ok = True
        if not lineage.engine_identifiers or any(
            not (eid or "").strip() for eid in lineage.engine_identifiers
        ):
            reasons.append("Evidence lineage has missing or blank engine_identifiers.")
            ok = False

        if not (lineage.telemetry_payload or "").strip():
            reasons.append("Evidence lineage has empty telemetry_payload.")
            ok = False

        if not (lineage.preregistered_corpus_id or "").strip():
            reasons.append("Evidence lineage has empty preregistered_corpus_id.")
            ok = False

        if is_synthetic_or_invalid_sha256(lineage.sha256_receipt):
            reasons.append("Evidence lineage sha256_receipt is blank, malformed, or synthetic.")
            ok = False

        if not (submission.canonical_payload or "").strip():
            reasons.append("Canonical payload missing for SHA-256 lineage verification.")
            ok = False
        elif not is_synthetic_or_invalid_sha256(lineage.sha256_receipt):
            expected_digest = compute_lineage_sha256(submission.canonical_payload)
            if expected_digest != lineage.sha256_receipt.strip().lower():
                reasons.append(
                    "Evidence lineage SHA-256 receipt does not match canonical_payload."
                )
                ok = False

        return ok

    def audit_markdown_report(
        self, markdown_text: str, capability_claimed: str
    ) -> CapabilityGateResult:
        """
        Audits a generated markdown report for capability-question substitution,
        blank engine/telemetry/receipt fields, or unrevoked approval claims.
        """
        reasons: List[str] = []
        classifications: List[str] = []
        norm_cap = normalize_capability_name(capability_claimed or "") or "unknown_capability"
        not_eval_tag = f"{norm_cap.upper()}_NOT_EVALUATED"

        if "NOT_TESTED" in markdown_text and "HALT_INVALID_CAPABILITY_TEST" in markdown_text:
            # Already contained/invalidated reports still must not claim approval.
            if "Report Approved by:" in markdown_text:
                reasons.append("Containment defect: report still contains 'Report Approved by:'.")
                classifications.append("EVIDENCE_LINEAGE_INCOMPLETE")

        # Target query substitution check
        target_match = re.search(r"\*\*Target Query:\*\*\s*(.+)", markdown_text)
        if target_match and is_meta_capability_question(target_match.group(1)):
            reasons.append("Report Target Query is a meta-capability question.")
            classifications.extend([CapabilityVerdict.NOT_TESTED.value, not_eval_tag])

        # Blank engine modules check
        engine_match = re.search(r"\*\*Engine Modules Evaluated:\*\*\s*(.*)", markdown_text)
        if engine_match:
            engine_val = re.sub(r"[\s(),`]+", "", engine_match.group(1))
            if not engine_val:
                reasons.append("Engine Modules Evaluated field is blank.")
                classifications.append("EVIDENCE_LINEAGE_INCOMPLETE")

        # Empty telemetry block check
        tel_match = re.search(
            r"Below is the exact execution telemetry generated by the Python runtime:\s*(.*?)\n---",
            markdown_text,
            re.DOTALL,
        )
        if tel_match and not tel_match.group(1).strip():
            reasons.append("Execution telemetry section is empty.")
            classifications.append("EVIDENCE_LINEAGE_INCOMPLETE")

        # Blank or synthetic SHA-256 receipt fields
        receipt_matches = re.findall(
            r"\*\*(?:Audit Receipt SHA-256|Verification SHA-256 Receipt|Evaluation SHA-256 Receipt|Cryptographic Audit Receipt SHA-256):\*\*\s*(.*)",
            markdown_text,
        )
        if not receipt_matches:
            reasons.append("No SHA-256 receipt field found in report.")
            classifications.append("EVIDENCE_LINEAGE_INCOMPLETE")
        else:
            for raw_val in receipt_matches:
                digest = raw_val.strip().strip("`")
                if is_synthetic_or_invalid_sha256(digest):
                    reasons.append(
                        f"SHA-256 receipt is blank, invalid, or synthetic: '{raw_val.strip()}'."
                    )
                    classifications.append("EVIDENCE_LINEAGE_INCOMPLETE")

        # Unrevoked approval / 100% compliance claims
        if "Report Approved by:" in markdown_text:
            reasons.append("Report claims 'Report Approved by:' without verified execution.")
            classifications.extend([CapabilityVerdict.NOT_TESTED.value, not_eval_tag])

        if "100% Frozen Baseline Compliance" in markdown_text or "100% FROZEN BASELINE ALIGNED" in markdown_text:
            reasons.append("Report asserts unverified 100% Frozen Baseline compliance.")
            classifications.extend([CapabilityVerdict.NOT_TESTED.value, not_eval_tag])

        if reasons:
            return CapabilityGateResult(
                verdict=CapabilityVerdict.HALT_INVALID_CAPABILITY_TEST,
                halt_code=HALT_CODE_INVALID_CAPABILITY_TEST,
                classifications=_dedupe_preserve_order(classifications),
                is_compliant=False,
                approval_allowed=False,
                failure_reasons=_dedupe_preserve_order(reasons),
                exercised_case_count=0,
                minimal_pair_count=0,
                lineage_verified=False,
            )

        return CapabilityGateResult(
            verdict=CapabilityVerdict.PASS_VERIFIED,
            halt_code=None,
            classifications=["VERIFIED"],
            is_compliant=True,
            approval_allowed=True,
            failure_reasons=[],
            exercised_case_count=1,
            minimal_pair_count=0,
            lineage_verified=True,
        )
