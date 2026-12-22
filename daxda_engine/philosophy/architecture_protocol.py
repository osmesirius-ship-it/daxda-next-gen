# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

"""Provenance-preserving philosophical corpus reconstruction protocol."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import date
from typing import Dict, Iterable, List, Optional, Sequence


SEMANTIC_AXIS_NAMES: List[str] = [
    "epistemic_language",
    "epistemic_maps",
    "epistemic_direct_experience",
    "epistemic_uncertainty",
    "epistemic_paradox",
    "epistemic_inference",
    "epistemic_evidence",
    "epistemic_reflection",
    "ontological_self",
    "ontological_world",
    "ontological_nonseparation",
    "ontological_process",
    "ontological_impermanence",
    "ontological_interdependence",
    "ontological_consciousness",
    "ontological_identity",
    "tradition_taoism",
    "tradition_zen",
    "tradition_hinduism",
    "tradition_christian_mysticism",
    "tradition_western_philosophy",
    "tradition_psychology",
    "tradition_ecology",
    "tradition_comparative_interpretation",
    "practical_attention",
    "practical_play",
    "practical_nonforcing",
    "practical_control",
    "practical_adaptation",
    "practical_response",
    "practical_meditation",
    "practical_action",
    "existential_anxiety",
    "existential_suffering",
    "existential_death",
    "existential_uncertainty",
    "existential_liberation",
    "existential_value",
    "existential_finitude",
    "existential_change",
]


@dataclass(frozen=True)
class SourceRecord:
    source_id: str
    title: str
    source_type: str
    date: Optional[str] = None
    url: Optional[str] = None
    rights_status: str = "unknown"
    accessibility_status: str = "unknown"
    provenance: str = ""
    notes: str = ""


@dataclass
class Proposition:
    proposition_id: str
    text: str
    claim_type: str
    confidence: float
    source_ids: List[str] = field(default_factory=list)
    period: str = "unknown"
    status: str = "hypothesis"
    alternatives: List[str] = field(default_factory=list)
    unresolved_uncertainty: str = ""

    def __post_init__(self) -> None:
        self.confidence = max(0.0, min(1.0, float(self.confidence)))


@dataclass(frozen=True)
class DialecticalRelation:
    source_id: str
    target_id: str
    relation_type: str
    confidence: float
    evidence_ids: List[str] = field(default_factory=list)
    notes: str = ""


@dataclass
class ArchitectureAudit:
    subject: str
    corpus_status: str
    source_count: int
    proposition_count: int
    relation_count: int
    uncited_propositions: List[str]
    low_confidence_propositions: List[str]
    unresolved_propositions: List[str]
    completeness_claimed: bool = False
    ready_for_independent_validation: bool = False


class PhilosophicalArchitectureProtocol:
    """Build and audit a revisable philosophical architecture."""

    def __init__(self, subject: str):
        self.subject = subject
        self.sources: Dict[str, SourceRecord] = {}
        self.propositions: Dict[str, Proposition] = {}
        self.relations: List[DialecticalRelation] = []

    def add_source(self, source: SourceRecord) -> SourceRecord:
        self.sources[source.source_id] = source
        return source

    def add_proposition(self, proposition: Proposition) -> Proposition:
        missing = [sid for sid in proposition.source_ids if sid not in self.sources]
        if missing:
            raise ValueError(f"Unknown source IDs: {', '.join(missing)}")
        self.propositions[proposition.proposition_id] = proposition
        return proposition

    def add_relation(self, relation: DialecticalRelation) -> DialecticalRelation:
        if relation.source_id not in self.propositions:
            raise ValueError(f"Unknown proposition: {relation.source_id}")
        if relation.target_id not in self.propositions:
            raise ValueError(f"Unknown proposition: {relation.target_id}")
        missing = [eid for eid in relation.evidence_ids if eid not in self.sources]
        if missing:
            raise ValueError(f"Unknown evidence IDs: {', '.join(missing)}")
        self.relations.append(relation)
        return relation

    def encode_geometric_state(
        self,
        proposition_id: str,
        axis_weights: Sequence[float],
    ) -> Dict[str, object]:
        """Encode an explicit, source-backed proposition onto the 40-axis Cl(32,8) overlay."""
        proposition = self.propositions.get(proposition_id)
        if proposition is None:
            raise ValueError(f"Unknown proposition: {proposition_id}")
        if len(axis_weights) != 40:
            raise ValueError("A Cl(32,8) semantic overlay requires exactly 40 axis weights")
        vector = [max(-1.0, min(1.0, float(weight))) for weight in axis_weights]
        return {
            "subject": self.subject,
            "proposition_id": proposition_id,
            "claim_type": proposition.claim_type,
            "status": proposition.status,
            "confidence": proposition.confidence,
            "source_ids": list(proposition.source_ids),
            "axis_names": list(SEMANTIC_AXIS_NAMES),
            "vector": vector,
        }

    def independent_audit(self) -> ArchitectureAudit:
        uncited = sorted(
            pid for pid, proposition in self.propositions.items()
            if not proposition.source_ids
        )
        low_confidence = sorted(
            pid for pid, proposition in self.propositions.items()
            if proposition.confidence < 0.6
        )
        unresolved = sorted(
            pid for pid, proposition in self.propositions.items()
            if proposition.unresolved_uncertainty
        )
        ready = bool(self.sources and self.propositions) and not uncited
        return ArchitectureAudit(
            subject=self.subject,
            corpus_status="partial-accessible-corpus" if self.sources else "no-corpus-loaded",
            source_count=len(self.sources),
            proposition_count=len(self.propositions),
            relation_count=len(self.relations),
            uncited_propositions=uncited,
            low_confidence_propositions=low_confidence,
            unresolved_propositions=unresolved,
            completeness_claimed=False,
            ready_for_independent_validation=ready,
        )

    def to_dict(self) -> Dict[str, object]:
        return {
            "subject": self.subject,
            "sources": [asdict(source) for source in self.sources.values()],
            "propositions": [asdict(proposition) for proposition in self.propositions.values()],
            "relations": [asdict(relation) for relation in self.relations],
            "semantic_axis_names": list(SEMANTIC_AXIS_NAMES),
            "audit": asdict(self.independent_audit()),
        }
