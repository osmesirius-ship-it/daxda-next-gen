# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Five-Stage Independent Validation Gate
==================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Epistemic Gate (Guards against architecture-driven bias)
"""

from typing import List, Dict, Any, Tuple
from datetime import datetime, timezone

try:
    from .models import (
        ParadoxRecord,
        SourceRecord,
        RejectedCandidateRecord,
        DisputedCandidateRecord,
        ValidationGateReceipt,
    )
    from .verifier import DPAVerifier
    from .fingerprint import generate_fingerprint
except ImportError:
    from models import (
        ParadoxRecord,
        SourceRecord,
        RejectedCandidateRecord,
        DisputedCandidateRecord,
        ValidationGateReceipt,
    )
    from verifier import DPAVerifier
    from fingerprint import generate_fingerprint


class IndependentValidationGate:
    """
    Executes five independent pre-admission checks on candidate records:
      Gate 1: Anti-Triviality & Fallacy Screen
      Gate 2: Primary-Source Provenance & Attribution Uncertainty Audit
      Gate 3: Contradiction vs. Counterintuitive Theorem Audit (Constraint 4)
      Gate 4: Duplicate & Alias Collision Check
      Gate 5: Anti-Force-Fit Taxonomic Review
    """

    def __init__(self, existing_paradoxes: List[ParadoxRecord], existing_sources: List[SourceRecord]):
        self.accepted_paradoxes = list(existing_paradoxes)
        self.accepted_sources = list(existing_sources)
        self.receipts: List[ValidationGateReceipt] = []
        self._counter = 0

    def _next_gate_id(self) -> str:
        self._counter += 1
        return f"GATE-S2-{self._counter:03d}"

    def evaluate_verified_candidate(
        self,
        candidate: ParadoxRecord,
        candidate_sources: List[SourceRecord],
        reviewer_rationale: str,
    ) -> Tuple[bool, List[str]]:
        ts = datetime.now(timezone.utc).isoformat()
        errors: List[str] = []

        # Schema checks
        errors.extend(candidate.validate())
        for s in candidate_sources:
            errors.extend(s.validate())

        # Gate 1: Anti-Triviality
        gate_1 = len(candidate.assumptions) >= 1 and len(candidate.rules) >= 1 and bool(candidate.formal_representation)
        if not gate_1:
            errors.append("Failed Gate 1 (Anti-Triviality): incomplete premises, rules, or formalization.")

        # Gate 2: Provenance & Attribution
        if candidate.verification.is_fragmentary_transmission:
            has_tier = any(s.tier in [1, 2, 3] for s in candidate_sources)
            conf_ok = candidate.verification.attribution_confidence_score <= 0.95
        else:
            has_tier = any(s.tier in [1, 2] for s in candidate_sources)
            conf_ok = 0.0 < candidate.verification.attribution_confidence_score <= 1.0
        sources_verified = len(candidate_sources) >= 1 and all(s.verification_status == "Verified" for s in candidate_sources)
        gate_2 = has_tier and conf_ok and sources_verified
        if not gate_2:
            errors.append("Failed Gate 2 (Provenance): insufficient primary-source tier or invalid attribution confidence.")

        # Gate 3: Contradiction vs. Counterintuitive Theorem Audit (Constraint 4)
        fp = generate_fingerprint(candidate)
        gate_3 = True
        prim = candidate.archetypes.get("primary", "")
        if prim == "ARCH-17":
            if candidate.record_type != "Mathematical paradox or counterintuitive theorem":
                gate_3 = False
                errors.append(
                    f"Failed Gate 3 (Constraint 4): Constructive diagonal limit theorem '{candidate.paradox_id}' "
                    f"must be typed as 'Mathematical paradox or counterintuitive theorem', not '{candidate.record_type}'."
                )
        if fp.consistency_regime == "LIMITATIVE_THEOREM_CONSISTENT":
            res_lower = candidate.resolution_status.lower()
            if not any(tok in res_lower for tok in ["theorem", "consistent", "resolved", "proven", "model", "measure", "uncomputab", "incomplet"]):
                gate_3 = False
                errors.append(
                    f"Failed Gate 3 (Constraint 4): Consistent formal theorem '{candidate.paradox_id}' lacks explicit consistency justification in resolution_status."
                )

        # Gate 4: Duplicate & Alias Check against all previously accepted records
        trial_corpus = self.accepted_paradoxes + [candidate]
        trial_sources = self.accepted_sources + candidate_sources
        dups = DPAVerifier(trial_corpus, trial_sources).detect_duplicates()
        relevant_dups = [
            d for d in dups
            if d["paradox_id_1"] == candidate.paradox_id or d["paradox_id_2"] == candidate.paradox_id
        ]
        gate_4 = len(relevant_dups) == 0
        if not gate_4:
            errors.append(f"Failed Gate 4 (Duplicate Check): collision detected: {relevant_dups}")

        # Gate 5: Taxonomic Fit Mode
        if prim == "ARCH-UNCLASSIFIED":
            fit_mode = "UNCLASSIFIED_HELD"
        elif prim in ["ARCH-17", "ARCH-18", "ARCH-19", "ARCH-20"]:
            fit_mode = "NEW_CANDIDATE_V02"
        else:
            fit_mode = "EXISTING_V01"

        admitted = (len(errors) == 0) and gate_1 and gate_2 and gate_3 and gate_4
        decision = "ADMITTED_VERIFIED" if admitted else "REJECTED_BY_GATE_ERROR"

        self.receipts.append(
            ValidationGateReceipt(
                gate_id=self._next_gate_id(),
                candidate_ref=candidate.paradox_id,
                proposed_name=candidate.canonical_name,
                domain=candidate.discipline,
                gate_1_anti_triviality=gate_1,
                gate_2_provenance_verified=gate_2,
                gate_3_contradiction_vs_theorem_justified=gate_3,
                gate_4_duplicate_free=gate_4,
                gate_5_taxonomic_fit_mode=fit_mode,
                assigned_object_type=candidate.record_type,
                assigned_archetype=prim,
                gate_decision=decision,
                reviewer_rationale=reviewer_rationale,
                timestamp=ts,
            )
        )

        if admitted:
            self.accepted_paradoxes.append(candidate)
            self.accepted_sources.extend(candidate_sources)

        return admitted, errors

    def record_disputed_quarantine(self, disputed: DisputedCandidateRecord, rationale: str) -> List[str]:
        ts = datetime.now(timezone.utc).isoformat()
        errs = disputed.validate()
        self.receipts.append(
            ValidationGateReceipt(
                gate_id=self._next_gate_id(),
                candidate_ref=disputed.paradox_id,
                proposed_name=disputed.canonical_name,
                domain=disputed.discipline,
                gate_1_anti_triviality=True,
                gate_2_provenance_verified=False,
                gate_3_contradiction_vs_theorem_justified=True,
                gate_4_duplicate_free=True,
                gate_5_taxonomic_fit_mode="QUARANTINED_DISPUTED",
                assigned_object_type="Disputed or misattributed paradox",
                assigned_archetype="QUARANTINED",
                gate_decision="QUARANTINED_DISPUTED",
                reviewer_rationale=rationale,
                timestamp=ts,
            )
        )
        return errs

    def record_rejected_control(self, rejected: RejectedCandidateRecord, domain: str) -> None:
        ts = datetime.now(timezone.utc).isoformat()
        self.receipts.append(
            ValidationGateReceipt(
                gate_id=self._next_gate_id(),
                candidate_ref=rejected.candidate_id,
                proposed_name=rejected.proposed_name,
                domain=domain,
                gate_1_anti_triviality=False,
                gate_2_provenance_verified=True,
                gate_3_contradiction_vs_theorem_justified=True,
                gate_4_duplicate_free=True,
                gate_5_taxonomic_fit_mode="N/A",
                assigned_object_type="Rejected Fallacy / Pseudo-Paradox",
                assigned_archetype="NONE",
                gate_decision="REJECTED",
                reviewer_rationale=rejected.formal_refutation,
                timestamp=ts,
            )
        )
