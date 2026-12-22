import pytest

from daxda_engine.engine import DAXDAEngineV7
from daxda_engine.philosophy import (
    DialecticalRelation,
    PhilosophicalArchitectureProtocol,
    Proposition,
    SourceRecord,
)


def test_protocol_requires_registered_sources():
    protocol = PhilosophicalArchitectureProtocol("Alan Watts")

    with pytest.raises(ValueError, match="Unknown source"):
        protocol.add_proposition(
            Proposition(
                proposition_id="watts-test",
                text="A preliminary interpretive proposition.",
                claim_type="interpretive",
                confidence=0.5,
                source_ids=["missing-source"],
            )
        )


def test_protocol_builds_geometric_overlay_and_audit():
    protocol = PhilosophicalArchitectureProtocol("Alan Watts")
    protocol.add_source(
        SourceRecord(
            source_id="watts-way-of-zen",
            title="The Way of Zen",
            source_type="book",
            rights_status="commercial-cataloged",
            accessibility_status="available-to-authorized-reader",
        )
    )
    protocol.add_proposition(
        Proposition(
            proposition_id="representations-process",
            text="Concepts describe patterns without exhausting lived experience.",
            claim_type="interpretive",
            confidence=0.75,
            source_ids=["watts-way-of-zen"],
            status="hypothesis",
            unresolved_uncertainty="The scope differs across recorded periods.",
        )
    )

    state = protocol.encode_geometric_state(
        "representations-process",
        [0.0] * 40,
    )

    assert state["subject"] == "Alan Watts"
    assert len(state["axis_names"]) == 40
    assert len(state["vector"]) == 40

    audit = protocol.independent_audit()
    assert audit.source_count == 1
    assert audit.proposition_count == 1
    assert audit.completeness_claimed is False
    assert audit.ready_for_independent_validation is True


def test_dialectical_relation_requires_evidence_sources():
    protocol = PhilosophicalArchitectureProtocol("Alan Watts")
    for proposition_id in ("a", "b"):
        protocol.add_proposition(
            Proposition(
                proposition_id=proposition_id,
                text=proposition_id,
                claim_type="interpretive",
                confidence=0.5,
                source_ids=[],
            )
        )

    with pytest.raises(ValueError, match="Unknown evidence"):
        protocol.add_relation(
            DialecticalRelation(
                source_id="a",
                target_id="b",
                relation_type="tension",
                confidence=0.5,
                evidence_ids=["missing-source"],
            )
        )


def test_central_engine_creates_protocol():
    protocol = DAXDAEngineV7().create_philosophical_protocol("Alan Watts")
    assert isinstance(protocol, PhilosophicalArchitectureProtocol)
    assert protocol.subject == "Alan Watts"
