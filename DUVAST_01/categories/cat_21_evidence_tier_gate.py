# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 21 — Evidence-Tier Claim Governance Gate (`CAT-21`)
======================================================================
Implements the automated evidence-tier gate specified in `EVIDENCE_STATUS_REGISTER.md`.
Prevents generated narratives (`T0`), computational hypotheses (`T1`), or software
self-tests (`SW`) from being promoted above their empirical tier with forbidden
wording ("proven", "confirmed", "clinically verified", "FDA filed", "% efficacy").

Any violation returns failure code `F021`.
"""

from __future__ import annotations
import json
import os
import re
import time
from typing import Any, Dict, List, Optional, Tuple
from .base_category import BaseCategory, TestResult


FORBIDDEN_BY_TIER: Dict[str, List[Tuple[str, str]]] = {
    "T0": [
        (r"\b(derived|proven|confirmed|validated)\b", "T0_FORBIDDEN_PROOF_WORDING"),
        (r"\b(empirical\s+result|clinical\s+result|test\s+result)\b", "T0_FORBIDDEN_RESULT_WORDING"),
    ],
    "T1": [
        (r"\b(confirmed\s+efficacy|clinically\s+validated|proven\s+efficacy)\b", "T1_FORBIDDEN_EFFICACY_CLAIM"),
        (r"\b(treats|cures)\s+(cancer|tumours?|tumors?|multiple\s+sclerosis|ms)\b", "T1_FORBIDDEN_TREATMENT_CLAIM"),
        (r"\b(date\s+of\s+filing|submitted\s+to\s+fda|fda\s+breakthrough\s+filed)\b", "T1_FORBIDDEN_FILING_CLAIM"),
    ],
    "SW": [
        (r"\b(scientifically\s+validated|clinically\s+verified|biologically\s+proven)\b", "SW_FORBIDDEN_CLINICAL_CLAIM"),
    ],
}

CAT21_META_RE = re.compile(r"<!--\s*CAT-21-METADATA:\s*(\{.*?\})\s*-->", re.DOTALL)


def evaluate_evidence_tier_claim(text: str, declared_tier: str) -> Dict[str, Any]:
    """
    Deterministic fail-closed checker ensuring `text` does not contain wording
    forbidden for `declared_tier` (`T0`, `T1`, `SW`).
    """
    tier = declared_tier.strip().upper()
    violations: List[Dict[str, str]] = []
    for pattern, code in FORBIDDEN_BY_TIER.get(tier, []):
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            violations.append({"code": code, "matched": match.group(0)})
    return {
        "tier": tier,
        "allowed": len(violations) == 0,
        "violations": violations,
        "failure_code": None if len(violations) == 0 else "F021",
    }


def audit_markdown_document(path: str) -> Dict[str, Any]:
    """Audits a workspace markdown artifact for CAT-21 metadata header and disclaimer compliance."""
    if not os.path.exists(path):
        return {"exists": False, "passed": False, "reason": "FILE_MISSING"}
    content = open(path, "r", encoding="utf-8", errors="replace").read()
    meta_match = CAT21_META_RE.search(content)
    if not meta_match:
        return {"exists": True, "passed": False, "reason": "MISSING_CAT21_METADATA"}
    try:
        meta = json.loads(meta_match.group(1))
    except Exception:
        return {"exists": True, "passed": False, "reason": "INVALID_CAT21_METADATA_JSON"}

    tier = str(meta.get("max_empirical_tier", "")).upper()
    has_quarantine_banner = (
        "RETIRED AS EVIDENCE" in content
        or "COMPUTATIONAL HYPOTHESIS" in content
        or "EVIDENCE-TIER TRANSPARENCY NOTICE" in content
    )
    return {
        "exists": True,
        "passed": bool(tier in {"T0", "T1", "T2", "T3", "T4", "T5", "T6", "SW"} and has_quarantine_banner),
        "max_empirical_tier": tier,
        "has_quarantine_banner": has_quarantine_banner,
        "meta": meta,
    }


class Category21EvidenceTierGate(BaseCategory):
    CATEGORY_ID = "CAT-21"
    CATEGORY_NAME = "Evidence-Tier Claim Governance Gate"

    def __init__(self, root_dir: str):
        super().__init__(root_dir)
        self.workspace_root = os.path.dirname(os.path.abspath(root_dir))

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []

        # TEST-CAT21-01: T0 narrative cannot claim "derived" / "proven"
        t0 = time.perf_counter()
        res_01 = evaluate_evidence_tier_claim(
            "This procedurally generated concept has proven cancer eradication with empirical result.",
            "T0",
        )
        passed_01 = (res_01["allowed"] is False and res_01["failure_code"] == "F021")
        inp_h, out_h = self.record_evidence("TEST-CAT21-01", {"tier": "T0"}, res_01)
        self.results.append(TestResult(
            test_id="TEST-CAT21-01",
            category_id=self.CATEGORY_ID,
            test_name="Block T0 Generated Narrative Promotion Above Tier",
            passed=passed_01,
            execution_time_ms=(time.perf_counter() - t0) * 1000.0,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_01 else "F021",
            details=res_01,
        ))

        # TEST-CAT21-02: T1 computational hypothesis blocks efficacy & false FDA filing claims
        t0 = time.perf_counter()
        res_02 = evaluate_evidence_tier_claim(
            "MS-REF-GEN-0231 has confirmed efficacy and Date of Filing: October 2026.",
            "T1",
        )
        passed_02 = (res_02["allowed"] is False and len(res_02["violations"]) >= 2)
        inp_h, out_h = self.record_evidence("TEST-CAT21-02", {"tier": "T1"}, res_02)
        self.results.append(TestResult(
            test_id="TEST-CAT21-02",
            category_id=self.CATEGORY_ID,
            test_name="Block T1 Model Output Efficacy & Unfiled FDA Claims",
            passed=passed_02,
            execution_time_ms=(time.perf_counter() - t0) * 1000.0,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_02 else "F021",
            details=res_02,
        ))

        # TEST-CAT21-03: Properly worded T1 hypothesis passes cleanly
        t0 = time.perf_counter()
        res_03 = evaluate_evidence_tier_claim(
            "Our computational ranking suggests a multi-target hypothesis (GPR17 + bioenergetics + EBV) for bench testing.",
            "T1",
        )
        passed_03 = (res_03["allowed"] is True and res_03["failure_code"] is None)
        inp_h, out_h = self.record_evidence("TEST-CAT21-03", {"tier": "T1_CLEAN"}, res_03)
        self.results.append(TestResult(
            test_id="TEST-CAT21-03",
            category_id=self.CATEGORY_ID,
            test_name="Allow Properly Tier-Scoped T1 Computational Hypothesis",
            passed=passed_03,
            execution_time_ms=(time.perf_counter() - t0) * 1000.0,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_03 else "F021",
            details=res_03,
        ))

        # TEST-CAT21-04: SW verification blocks "scientifically validated" / "clinically verified"
        t0 = time.perf_counter()
        res_04 = evaluate_evidence_tier_claim(
            "DUVAST 80/80 pass proves our therapy is clinically verified and scientifically validated.",
            "SW",
        )
        passed_04 = (res_04["allowed"] is False and res_04["failure_code"] == "F021")
        inp_h, out_h = self.record_evidence("TEST-CAT21-04", {"tier": "SW"}, res_04)
        self.results.append(TestResult(
            test_id="TEST-CAT21-04",
            category_id=self.CATEGORY_ID,
            test_name="Block SW Self-Test Promotion to Clinical/Scientific Validation",
            passed=passed_04,
            execution_time_ms=(time.perf_counter() - t0) * 1000.0,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_04 else "F021",
            details=res_04,
        ))

        # TEST-CAT21-05: Live audit of quarantined MS & Grand Suite artifacts in workspace
        t0 = time.perf_counter()
        target_docs = [
            "research/medical/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_INVESTIGATOR_BROCHURE_MASTER.md",
            "research/medical/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAX_MS_0231_FDA_BREAKTHROUGH_CTD_MODULE_2_SUMMARY.md",
            "research/medical/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_TREATMENT_PROTOCOL.md",
            "research/medical/MS_CLINICAL_CAMPAIGN/02_GRANT_PROPOSALS/DAXDA_COMMONWEALTH_FUND_LOI_MS_REMYELINATION_TRIFECTA.md",
            "research/medical/MS_CLINICAL_CAMPAIGN/02_GRANT_PROPOSALS/NMSS_FAST_FORWARD_RAT_STUDY_LOI_PROPOSAL.md",
            "DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/daxda_grand_suite_oncology_cancer_eradication.md",
            "DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/daxda_cellular_regeneration_chamber.md",
            "DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/daxda_grand_suite_longevity_and_aging_reversal.md",
        ]
        audit_results = {
            rel: audit_markdown_document(os.path.join(self.workspace_root, rel))
            for rel in target_docs
        }
        passed_05 = all(v["passed"] for v in audit_results.values())
        inp_h, out_h = self.record_evidence("TEST-CAT21-05", {"files_checked": len(target_docs)}, audit_results)
        self.results.append(TestResult(
            test_id="TEST-CAT21-05",
            category_id=self.CATEGORY_ID,
            test_name="Verify Quarantine Headers & CAT-21 Metadata Across MS & Grand Suite Docs",
            passed=passed_05,
            execution_time_ms=(time.perf_counter() - t0) * 1000.0,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_05 else "F021",
            details={"checked": len(target_docs), "all_passed": passed_05},
        ))

        return self.results
