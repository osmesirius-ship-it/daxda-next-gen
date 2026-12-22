# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Data Models & Master Schema v0.2
============================================================
Author: Nicole Bess
Project: DPA-001
Architecture: Hybrid Research System
"""

from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any
import hashlib
import json


VALID_OBJECT_TYPES = [
    "Established paradox",
    "Mathematical paradox or counterintuitive theorem",
    "Logical paradox",
    "Philosophical paradox",
    "Thought experiment",
    "Probability puzzle",
    "Empirical anomaly",
    "Disputed or misattributed paradox",
    "Historical or unresolved problem",
]

VALID_EVIDENTIARY_STATUSES = [
    "Verified",
    "Partially verified",
    "Disputed",
    "Candidate",
    "Rejected",
]

VALID_DISCIPLINES = ["LOG", "MAT", "PHY", "PHI", "PRB", "DEC", "CMP"]

VALID_ARCHETYPES_V02 = [
    f"ARCH-{i:02d}" for i in range(1, 21)
] + ["ARCH-UNCLASSIFIED"]


@dataclass
class SourceRecord:
    source_id: str
    paradox_id: str
    tier: int  # 1 to 5
    author: str
    title: str
    publication_date: str
    publisher_or_journal: str
    volume_issue_pages: str
    source_type: str
    claim_supported: str
    original_quote_or_text: str
    verification_status: str
    verified_by: str
    verification_timestamp: str
    editor_or_translator: Optional[str] = None
    stable_id_or_url: Optional[str] = None
    verification_notes: Optional[str] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.source_id or not self.source_id.startswith("SRC-"):
            errors.append(f"Invalid source_id format: '{self.source_id}'. Must start with 'SRC-'.")
        if self.tier not in [1, 2, 3, 4, 5]:
            errors.append(f"Invalid source tier: {self.tier}. Must be 1 to 5.")
        if self.verification_status not in VALID_EVIDENTIARY_STATUSES:
            errors.append(f"Invalid verification_status: '{self.verification_status}'.")
        if not self.claim_supported:
            errors.append("source must explicitly state 'claim_supported'.")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class RevisionEntry:
    timestamp: str
    changed_by: str
    prior_status: str
    new_status: str
    reason: str
    sha256_hash: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class VerificationRecord:
    evidentiary_status: str
    verified_by: str
    verification_timestamp: str
    verification_notes: str
    is_fragmentary_transmission: bool = False
    attribution_confidence_score: float = 1.0  # 0.0 to 1.0

    def validate(self) -> List[str]:
        errors = []
        if self.evidentiary_status not in VALID_EVIDENTIARY_STATUSES:
            errors.append(f"Invalid evidentiary_status: '{self.evidentiary_status}'.")
        if not (0.0 <= self.attribution_confidence_score <= 1.0):
            errors.append("attribution_confidence_score must be between 0.0 and 1.0.")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ParadoxRecord:
    paradox_id: str
    canonical_name: str
    aliases: List[str]
    record_type: str
    discipline: str
    originator: str
    first_documented: str
    original_formulation: str
    assumptions: List[str]
    rules: List[str]
    formal_representation: str
    conflict_signature: str
    archetypes: Dict[str, Any]  # {"primary": "ARCH-XX", "secondary": ["ARCH-YY"]}
    resolution_status: str
    sources: List[str]  # source_ids
    verification: VerificationRecord
    revision_history: List[RevisionEntry] = field(default_factory=list)

    def validate(self) -> List[str]:
        errors = []
        parts = self.paradox_id.split("-")
        if len(parts) != 3 or parts[0] != "DPA" or parts[1] not in VALID_DISCIPLINES:
            errors.append(f"Invalid paradox_id format: '{self.paradox_id}'. Expected format 'DPA-DISCIPLINE-NNNNNN'.")
        if self.record_type not in VALID_OBJECT_TYPES:
            errors.append(f"Invalid record_type: '{self.record_type}'. Must be one of {VALID_OBJECT_TYPES}.")
        if self.discipline not in VALID_DISCIPLINES:
            errors.append(f"Invalid discipline: '{self.discipline}'. Must be one of {VALID_DISCIPLINES}.")
        if not self.canonical_name:
            errors.append("canonical_name is required.")
        if not self.assumptions:
            errors.append("assumptions must contain at least one starting premise.")
        if not self.rules:
            errors.append("rules must contain at least one governing condition.")
        if not self.formal_representation:
            errors.append("formal_representation must not be empty.")
        prim = self.archetypes.get("primary")
        if not prim:
            errors.append("archetypes must define a 'primary' archetype.")
        elif prim not in VALID_ARCHETYPES_V02:
            errors.append(f"Unknown primary archetype: '{prim}'.")
        if not self.sources:
            errors.append("sources must link to at least one primary source_id.")

        errors.extend(self.verification.validate())
        return errors

    def compute_sha256(self) -> str:
        """Computes deterministic canonical SHA-256 hash of the record data."""
        d = self.to_dict()
        clean_dict = {k: v for k, v in d.items() if k != "revision_history"}
        canonical_json = json.dumps(clean_dict, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ParadoxRecord":
        d = data.copy()
        verif_data = d.get("verification", {})
        if isinstance(verif_data, dict):
            d["verification"] = VerificationRecord(**verif_data)
        rev_history = d.get("revision_history", [])
        if rev_history and isinstance(rev_history[0], dict):
            d["revision_history"] = [RevisionEntry(**r) for r in rev_history]
        return cls(**d)


@dataclass
class RejectedCandidateRecord:
    candidate_id: str
    proposed_name: str
    proposed_by: str
    date_submitted: str
    rejection_date: str
    rejection_category: str
    falsification_receipt: str
    formal_refutation: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class DisputedCandidateRecord:
    candidate_id: str
    paradox_id: str
    canonical_name: str
    discipline: str
    attributed_originators: str
    earliest_attestation: str
    dispute_category: str
    competing_accounts: List[str]
    formal_assessment: str
    primary_sources_cited: List[str]
    evidentiary_status: str
    reviewed_by: str
    review_timestamp: str

    def validate(self) -> List[str]:
        errors = []
        if not self.candidate_id.startswith("DISP-"):
            errors.append(f"Invalid disputed candidate_id '{self.candidate_id}'. Must start with 'DISP-'.")
        if self.evidentiary_status != "Disputed":
            errors.append(f"DisputedCandidateRecord must carry status 'Disputed', got '{self.evidentiary_status}'.")
        if self.discipline not in VALID_DISCIPLINES:
            errors.append(f"Invalid discipline '{self.discipline}'.")
        if not self.competing_accounts or len(self.competing_accounts) < 2:
            errors.append("Disputed record must document at least two competing historical or formal accounts.")
        if not self.primary_sources_cited:
            errors.append("Disputed record must cite primary historical sources.")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ValidationGateReceipt:
    gate_id: str
    candidate_ref: str
    proposed_name: str
    domain: str
    gate_1_anti_triviality: bool
    gate_2_provenance_verified: bool
    gate_3_contradiction_vs_theorem_justified: bool
    gate_4_duplicate_free: bool
    gate_5_taxonomic_fit_mode: str  # EXISTING_V01 | NEW_CANDIDATE_V02 | UNCLASSIFIED_HELD | N/A
    assigned_object_type: str
    assigned_archetype: str
    gate_decision: str  # ADMITTED_VERIFIED | QUARANTINED_DISPUTED | REJECTED
    reviewer_rationale: str
    timestamp: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
