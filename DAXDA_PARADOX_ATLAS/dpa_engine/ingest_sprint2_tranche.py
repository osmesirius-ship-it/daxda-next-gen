# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Sprint 2 Corpus Expansion & Independent Gate Ingestion
==================================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream A & B (35 -> 65 Verified Records + 2 Disputed + 2 New Rejected)
"""

import pathlib
import json
from datetime import datetime, timezone
from typing import List, Tuple

from models import (
    ParadoxRecord,
    SourceRecord,
    VerificationRecord,
    RejectedCandidateRecord,
    DisputedCandidateRecord,
    RevisionEntry,
)
from storage import DPAStorageEngine
from validation_gate import IndependentValidationGate


def build_sprint2_candidates(ts_now: str) -> Tuple[
    List[Tuple[ParadoxRecord, List[SourceRecord], str]],
    List[Tuple[DisputedCandidateRecord, str]],
    List[Tuple[RejectedCandidateRecord, str]],
]:
    """Returns (30 verified candidate tuples, 2 disputed tuples, 2 rejected control tuples)."""

    verified_candidates: List[Tuple[ParadoxRecord, List[SourceRecord], str]] = [
        # ---------------- SET THEORY (6) ----------------
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000030",
                canonical_name="Skolem's Paradox",
                aliases=["Löwenheim–Skolem Cardinality Relativity", "Countable Model of Uncountable Sets"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="MAT",
                originator="Thoralf Skolem",
                first_documented="1922 (Helsinki Congress) / 1923",
                original_formulation="If axiomatic set theory (ZFC) is consistent in first-order logic, it admits a model whose domain is countably infinite, even though ZFC proves the existence of uncountable sets.",
                assumptions=[
                    "First-order ZFC is consistent.",
                    "Downward Löwenheim–Skolem Theorem applies to countable first-order theories.",
                    "Uncountability inside a model means no bijection with N exists within that model's domain.",
                ],
                rules=["First-Order Model Theory", "Downward Löwenheim–Skolem Theorem", "Cantor's Theorem inside ZFC"],
                formal_representation=r"|\mathfrak{M}| = \aleph_0 \land \mathfrak{M} \models \exists x \, \neg \mathrm{Countable}(x) \iff \neg \exists f \in \mathfrak{M} \, (f: \mathbb{N}^{\mathfrak{M}} \xrightarrow{\sim} x)",
                conflict_signature="Model-theoretic non-categoricity separating internal uncountability from external meta-theoretic countability",
                archetypes={"primary": "ARCH-UNCLASSIFIED", "secondary": []},
                resolution_status="Consistent mathematical theorem of first-order logic: 'uncountable' in M means no enumerating bijection is an element of M; the external enumeration lives in the metatheory. Overturned tentative ARCH-02 guess.",
                sources=["SRC-MAT-000030-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Skolem (1922/1923) Helsinki Congress lecture verified. Held as ARCH-UNCLASSIFIED singleton rather than forced into ARCH-02.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-02 tentative)", "Verified (ARCH-UNCLASSIFIED)", "Independent review overturned ARCH-02; consistent model-theoretic relativity.", "dpa-mat-000030-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000030-A",
                    paradox_id="DPA-MAT-000030",
                    tier=2,
                    author="Thoralf Skolem",
                    editor_or_translator="J. van Heijenoort (1967 English trans.)",
                    title="Einige Bemerkungen zur axiomatischen Begründung der Mengenlehre",
                    publication_date="1923",
                    publisher_or_journal="Wissenschaftliche Vorträge gehalten auf dem Fünften Kongress der Skandinavischen Mathematiker in Helsingfors (1922)",
                    volume_issue_pages="pp. 217-232",
                    stable_id_or_url="Skolem-Helsinki-1922",
                    source_type="Original Mathematical Congress Paper",
                    claim_supported="First demonstration of the relativity of set-theoretic cardinality in first-order axiomatizations.",
                    original_quote_or_text="So ergibt sich das merkwürdige Resultat, dass eine abzählbare Menge von Dingen alle Axiome der Mengenlehre erfüllen kann.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Consistent first-order model-theoretic theorem; held in ARCH-UNCLASSIFIED to prevent conflation with naive comprehension (ARCH-02).",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000031",
                canonical_name="Hausdorff Paradox",
                aliases=["Hausdorff Sphere Decomposition", "Paradoxical Decomposition of S^2"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="MAT",
                originator="Felix Hausdorff",
                first_documented="1914",
                original_formulation="Except for a countable set of points D, the unit sphere S^2 in R^3 can be partitioned into three disjoint sets A, B, C that are pairwise congruent via SO(3) rotations and where A is also congruent to B union C.",
                assumptions=[
                    "Axiom of Choice selects orbit representatives of SO(3) action on S^2 \\ D.",
                    "SO(3) embeds the free product Z_2 * Z_3 via two irrational-angle rotations.",
                ],
                rules=["Rigid Rotation Group SO(3)", "Axiom of Choice"],
                formal_representation=r"S^2 \setminus D = A \sqcup B \sqcup C, \quad A \cong_{\mathrm{SO}(3)} B \cong_{\mathrm{SO}(3)} C \cong_{\mathrm{SO}(3)} (B \sqcup C)",
                conflict_signature="Free-group rotational orbit decomposition precluding finitely additive rotation-invariant measure on S^2",
                archetypes={"primary": "ARCH-10", "secondary": ["ARCH-02"]},
                resolution_status="Proven theorem in ZFC: rules out any finitely additive SO(3)-invariant measure defined on all subsets of S^2; direct precursor to Banach–Tarski.",
                sources=["SRC-MAT-000031-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Hausdorff (1914) Grundzüge der Mengenlehre Anhang pp. 469-472 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Set Theory Ingestion", "dpa-mat-000031-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000031-A",
                    paradox_id="DPA-MAT-000031",
                    tier=2,
                    author="Felix Hausdorff",
                    editor_or_translator=None,
                    title="Grundzüge der Mengenlehre (Bemerkung über den Inhalt von Punktmengen)",
                    publication_date="1914",
                    publisher_or_journal="Veit & Comp., Leipzig",
                    volume_issue_pages="Anhang, pp. 469-472",
                    stable_id_or_url="https://archive.org/details/grundzgedermen00hausuoft",
                    source_type="Original Mathematical Monograph First Edition",
                    claim_supported="Original paradoxical decomposition of the two-sphere modulo a countable set.",
                    original_quote_or_text="Die Kugeloberfläche K lässt sich, nach Abzug einer abzählbaren Punktmenge, in drei fremde Teile A, B, C zerlegen, so dass A, B, C und B + C untereinander kongruent sind.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified ZFC theorem in ARCH-10; non-amenable SO(3) free-product action.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000032",
                canonical_name="Vitali's Non-Measurable Set Paradox",
                aliases=["Vitali Set Construction", "Vitali Measure Obstruction"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="MAT",
                originator="Giuseppe Vitali",
                first_documented="1905",
                original_formulation="Using the Axiom of Choice to pick one real number in [0,1] from each coset of R/Q yields a subset V whose countably infinite rational translates in [-1,1] cover [0,1] inside [-1,2], making any translation-invariant sigma-additive measure impossible.",
                assumptions=[
                    "Axiom of Choice over the uncountable quotient R / Q.",
                    "Translation invariance of length measure mu(V + q) = mu(V).",
                    "Countable additivity (sigma-additivity) over disjoint rational translates.",
                ],
                rules=["Abelian Quotient Group R/Q", "Countable Additivity of Lebesgue Measure"],
                formal_representation=r"[0,1] \subseteq \bigsqcup_{q \in \mathbb{Q} \cap [-1,1]} (V + q) \subseteq [-1,2] \implies 1 \le \sum_{k=1}^\infty \mu(V) \le 3 \quad (\text{impossible for } \mu(V) \in [0,\infty])",
                conflict_signature="Quotient coset transversal obstructing countably additive translation-invariant measure on R",
                archetypes={"primary": "ARCH-10", "secondary": ["ARCH-03"]},
                resolution_status="Proven theorem in ZFC: Vitali sets are non-Lebesgue measurable. Because (R,+) is abelian/amenable (Banach 1923), finitely additive invariant measure still exists on R^1, separating Vitali from Banach–Tarski.",
                sources=["SRC-MAT-000032-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Vitali (1905) Bologna pamphlet Sul problema della misura verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Set Theory Ingestion", "dpa-mat-000032-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000032-A",
                    paradox_id="DPA-MAT-000032",
                    tier=2,
                    author="Giuseppe Vitali",
                    editor_or_translator=None,
                    title="Sul problema della misura dei gruppi di punti di una retta",
                    publication_date="1905",
                    publisher_or_journal="Tipografia Gamberini e Parmeggiani, Bologna",
                    volume_issue_pages="pp. 1-5",
                    stable_id_or_url="Vitali-Bologna-1905",
                    source_type="Original Mathematical Monograph Pamphlet",
                    claim_supported="First construction of a subset of the real line lacking Lebesgue measure.",
                    original_quote_or_text="Il problema della misura dei gruppi di punti di una retta non ha soluzione.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified ZFC theorem in ARCH-10; distinguished from Hausdorff/Banach-Tarski by abelian amenable translation group.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000101",
                canonical_name="Mirimanoff's Paradox",
                aliases=["Paradox of Grounded Sets", "Antinomy of Well-Founded Sets"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="MAT",
                originator="Dmitry Mirimanoff",
                first_documented="1917",
                original_formulation="Call a set 'ordinary' (well-founded) if it admits no infinite descending membership sequence x_0 ni x_1 ni x_2... Let W be the set of all ordinary sets. Then W has no infinite descending chain, so W is ordinary, whence W in W, producing W ni W ni W...",
                assumptions=[
                    "Unrestricted comprehension permits forming the set W of all well-founded sets.",
                    "A set is well-founded iff every element in it is well-founded.",
                ],
                rules=["Classical First-Order Logic", "Well-Founded Membership Induction"],
                formal_representation=r"W = \{x \mid \neg \exists (x_k)_{k \in \mathbb{N}} \, (x \ni x_1 \ni x_2 \ni \dots)\} \implies (W \in W \leftrightarrow W \notin W)",
                conflict_signature="Well-founded rank totality generating infinite descending self-membership contradiction",
                archetypes={"primary": "ARCH-02", "secondary": ["ARCH-01"]},
                resolution_status="Resolved in ZFC (with Axiom of Regularity / Foundation): the cumulative hierarchy V of all well-founded sets is a proper class, not a set.",
                sources=["SRC-MAT-000101-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Mirimanoff (1917) L'Enseignement Mathématique Vol. 19 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Set Theory Ingestion", "dpa-mat-000101-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000101-A",
                    paradox_id="DPA-MAT-000101",
                    tier=2,
                    author="Dmitry Mirimanoff",
                    editor_or_translator=None,
                    title="Les antinomies de Russell et de Burali-Forti et le problème fondamental de la théorie des ensembles",
                    publication_date="1917",
                    publisher_or_journal="L'Enseignement Mathématique",
                    volume_issue_pages="Vol. 19, pp. 37-52",
                    stable_id_or_url="Mirimanoff-1917-EnsMath",
                    source_type="Original Mathematical Paper",
                    claim_supported="Introduction of ordinary (well-founded) sets, cumulative rank, and the antinomy of all ordinary sets.",
                    original_quote_or_text="L'ensemble de tous les ensembles ordinaires est lui-même un ensemble extraordinaire, d'où contradiction.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified naive-comprehension rank antinomy in ARCH-02; structural sibling of Burali-Forti.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000102",
                canonical_name="König's Paradox",
                aliases=["Zermelo–König Definability Paradox", "Least Undefinable Ordinal Paradox"],
                record_type="Logical paradox",
                discipline="MAT",
                originator="Julius König",
                first_documented="1905",
                original_formulation="In any uncountable well-ordered set (such as a well-ordering of the continuum), only countably many elements can be finitely defined; thus the non-finitely-definable elements form a non-empty subset having a least element—defined in finitely many words by this very specification.",
                assumptions=[
                    "The continuum (or an uncountable ordinal class) is well-ordered.",
                    "A finite alphabet generates at most aleph_0 finite definitions.",
                    "'Finitely definable' is treated as an unrestricted mathematical predicate within the language.",
                ],
                rules=["Well-Ordering Principle", "Cardinality Inequality aleph_0 < 2^{aleph_0}"],
                formal_representation=r"\alpha_* = \min \{\alpha \in W \mid \neg \mathrm{FinDef}(\alpha)\} \implies \mathrm{FinDef}(\alpha_*) \land \neg \mathrm{FinDef}(\alpha_*)",
                conflict_signature="Well-ordered least-element selection diagonalizing over countable finite definability",
                archetypes={"primary": "ARCH-01", "secondary": ["ARCH-02", "ARCH-15"]},
                resolution_status="Resolved via Tarski's undefinability of truth/definability within the object language: 'finitely definable in L' is only expressible in a strictly stronger metalanguage ML.",
                sources=["SRC-MAT-000102-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Julius König (1905) Mathematische Annalen Vol. 61 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Set Theory / Logic Ingestion", "dpa-mat-000102-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000102-A",
                    paradox_id="DPA-MAT-000102",
                    tier=2,
                    author="Julius König",
                    editor_or_translator=None,
                    title="Über die Grundlagen der Mengenlehre und das Kontinuumproblem",
                    publication_date="1905",
                    publisher_or_journal="Mathematische Annalen",
                    volume_issue_pages="Vol. 61, Issue 1, pp. 156-160",
                    stable_id_or_url="https://doi.org/10.1007/BF01457735",
                    source_type="Original Mathematical Paper",
                    claim_supported="Original formulation of the least non-finitely-definable element antinomy in well-ordered sets.",
                    original_quote_or_text="Es muss in einer wohlgeordneten Menge der Mächtigkeit des Kontinuums ein erstes Element geben, das nicht endlich definierbar ist.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified definability antinomy in ARCH-01; structural sibling of Berry and Richard.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000040",
                canonical_name="Thomson's Lamp Supertask",
                aliases=["Thomson's Lamp", "Alternating Supertask Paradox"],
                record_type="Thought experiment",
                discipline="MAT",
                originator="James F. Thomson",
                first_documented="1954",
                original_formulation="A reading lamp is switched ON at t=0, OFF at t=1/2, ON at t=1/4 remaining (t=3/4), OFF at t=7/8, and so forth. At t=1 minute, after infinitely many toggles, is the lamp ON or OFF?",
                assumptions=[
                    "Countably infinite discrete state transitions occur at t_n = 1 - 2^{-n} within [0, 1).",
                    "Lamp state S(t) in {0, 1} must be uniquely determined at t=1 solely by the supertask schedule on [0, 1).",
                ],
                rules=["Convergent Geometric Time Schedule", "Continuity vs Discrete Limit Evaluation"],
                formal_representation=r"t_n = 1 - 2^{-n}, \quad S(t_n) = \frac{1 + (-1)^n}{2} \implies \lim_{n \to \infty} S(t_n) \text{ does not exist at } t = 1",
                conflict_signature="Oscillatory binary sequence lacking Cesàro-independent topological limit at supertask completion",
                archetypes={"primary": "ARCH-03", "secondary": []},
                resolution_status="Clarified by Paul Benacerraf (1962): the supertask description specifies S(t) only for t < 1 and logically underdetermines S(1); no formal contradiction follows unless an unstated continuity axiom is imposed on a discontinuous toggle function.",
                sources=["SRC-MAT-000040-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Thomson (1954) Analysis Vol. 15 verified; Benacerraf (1962) critique noted.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Supertask Ingestion", "dpa-mat-000040-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000040-A",
                    paradox_id="DPA-MAT-000040",
                    tier=2,
                    author="James F. Thomson",
                    editor_or_translator=None,
                    title="Tasks and Super-Tasks",
                    publication_date="1954",
                    publisher_or_journal="Analysis",
                    volume_issue_pages="Vol. 15, No. 1, pp. 1-13",
                    stable_id_or_url="https://doi.org/10.1093/analys/15.1.1",
                    source_type="Original Philosophical / Mathematical Paper",
                    claim_supported="Coinage of 'super-task' and original formulation of the infinite lamp-switching thought experiment.",
                    original_quote_or_text="At the end of the two minutes, is the lamp on or off? It seems impossible to answer this question.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified supertask thought experiment in ARCH-03 (oscillatory divergent sub-mode).",
        ),

        # ---------------- METAPHYSICS (5) ----------------
        (
            ParadoxRecord(
                paradox_id="DPA-PHI-000063",
                canonical_name="The Statue and the Clay",
                aliases=["Lumpl and Goliath", "Puzzle of Material Constitution"],
                record_type="Philosophical paradox",
                discipline="PHI",
                originator="Allan Gibbard (building on Aristotelian hylomorphism)",
                first_documented="1975",
                original_formulation="A piece of clay (Lumpl) and a statue (Goliath) are created simultaneously by joining two clay halves already shaped as statue halves, and later shattered simultaneously. They occupy the exact same spacetime region and atoms, yet Lumpl could have survived flattening whereas Goliath could not.",
                assumptions=[
                    "Extensionality of Material Objects: Two material objects sharing identical parts across their entire existence are identical.",
                    "De re Modal Persistence: Clay lumps survive radical reshaping; statues do not.",
                    "Leibniz's Law (Indiscernibility of Identicals): x = y -> (Phi(x) <-> Phi(y)).",
                ],
                rules=["Modal Logic with Identity", "Classical Extensional Mereology"],
                formal_representation=r"\forall t \, (\mathrm{Parts}(\mathrm{Lumpl}, t) = \mathrm{Parts}(\mathrm{Goliath}, t)) \land \Diamond \mathrm{Flattened}(\mathrm{Lumpl}) \land \neg \Diamond \mathrm{Flattened}(\mathrm{Goliath}) \vdash \mathrm{Lumpl} \neq \mathrm{Goliath}",
                conflict_signature="Synchronic spatiotemporal coincidence colliding with modal persistence indiscernibility",
                archetypes={"primary": "ARCH-05", "secondary": ["ARCH-15"]},
                resolution_status="Debated across metaphysics: Contingent identity / counterpart theory (Gibbard 1975, Lewis), Dualist co-location / constitution-is-not-identity (Wiggins, Fine), Mereological nihilism.",
                sources=["SRC-PHI-000063-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Allan Gibbard (1975) Journal of Philosophical Logic Vol. 4 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Metaphysics Ingestion", "dpa-phi-000063-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PHI-000063-A",
                    paradox_id="DPA-PHI-000063",
                    tier=2,
                    author="Allan Gibbard",
                    editor_or_translator=None,
                    title="Contingent Identity",
                    publication_date="1975",
                    publisher_or_journal="Journal of Philosophical Logic",
                    volume_issue_pages="Vol. 4, No. 2, pp. 187-221",
                    stable_id_or_url="https://doi.org/10.1007/BF00652037",
                    source_type="Original Philosophical Logic Paper",
                    claim_supported="Definitive simultaneous-career Lumpl and Goliath formulation isolating modal coincidence.",
                    original_quote_or_text="I make a clay statue of the infant Goliath... Lumpl and Goliath exist for precisely the same period of time.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified synchronic material-constitution puzzle in ARCH-05.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PHI-000064",
                canonical_name="The Paradox of the 1,001 Cats",
                aliases=["Geach's Tibbles on the Mat", "The Problem of the Many"],
                record_type="Philosophical paradox",
                discipline="PHI",
                originator="Peter T. Geach / Peter Unger",
                first_documented="1980",
                original_formulation="Tibbles the cat sits on a mat with 1,000 loose hairs h_1...h_1000. Let c be the whole mass including all 1,000 hairs, and c_i be c minus hair h_i. Each c_i equally qualifies as a cat, and no two c_i are identical, implying at least 1,001 cats sit on the mat.",
                assumptions=[
                    "Ordinary macroscopic organisms have vague atomic/cellular boundaries.",
                    "Every slightly pruned candidate fusion c_i = c \\ {h_i} satisfies sufficient conditions for cat-hood.",
                    "Extensional Mereology: Distinct proper parts imply numerically distinct fusions (c_i != c_j).",
                ],
                rules=["Classical Extensional Mereology", "Counting by Numerical Identity"],
                formal_representation=r"\forall i \in \{1,\dots,1000\}, \, \mathrm{Cat}(c \setminus \{h_i\}) \land (i \neq j \implies c_i \neq c_j) \vdash |\{x \mid \mathrm{Cat}(x) \land \mathrm{OnMat}(x)\}| \ge 1001",
                conflict_signature="Extensional mereological boundary multiplicity inflating object counts from one to thousands",
                archetypes={"primary": "ARCH-05", "secondary": ["ARCH-04"]},
                resolution_status="Debated: Supervaluationism over admissible precisifications (Lewis 1993: 'almost-identity' counting), epistemicism (one unknown exact boundary), relative identity (Geach).",
                sources=["SRC-PHI-000064-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Geach (1980) Reference and Generality 3rd ed. pp. 215-218 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Metaphysics Ingestion", "dpa-phi-000064-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PHI-000064-A",
                    paradox_id="DPA-PHI-000064",
                    tier=2,
                    author="Peter Thomas Geach",
                    editor_or_translator=None,
                    title="Reference and Generality: An Examination of Some Medieval and Modern Theories (3rd ed.)",
                    publication_date="1980",
                    publisher_or_journal="Cornell University Press, Ithaca",
                    volume_issue_pages="pp. 215-218",
                    stable_id_or_url="Geach-ReferenceAndGenerality-1980",
                    source_type="Original Philosophical Monograph Edition",
                    claim_supported="Original presentation of the 1,001 cats on the mat problem.",
                    original_quote_or_text="Each of these 1,000 lumps of feline tissue... has just as good a claim to be a cat on the mat.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified mereological boundary multiplicity paradox in ARCH-05 (secondary ARCH-04).",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PHI-000066",
                canonical_name="The Swampman Thought Experiment",
                aliases=["Davidson's Swampman", "Accidental Molecular Duplicate Puzzle"],
                record_type="Thought experiment",
                discipline="PHI",
                originator="Donald Davidson",
                first_documented="1987",
                original_formulation="Lightning vaporizes Davidson in a swamp while simultaneously rearranging a dead tree's molecules by sheer quantum accident into an exact physical replica (Swampman). Swampman walks out, speaks fluent English sounds, and greets Davidson's friends—yet has never causally interacted with anything.",
                assumptions=[
                    "Causal-Historical Semantic Externalism: Mental states and words refer only via causal history of interaction/learning.",
                    "Intrinsic Physical Supervenience Intuition: Two molecule-for-molecule identical brains possess identical conscious thoughts and beliefs.",
                ],
                rules=["Content Externalism (Putnam-Burge-Davidson)", "Microphysical Supervenience"],
                formal_representation=r"\mathrm{MicroIdentical}(\mathrm{Swampman}, \mathrm{Davidson}) \land \mathrm{CausalHistory}(\mathrm{Swampman}) = \emptyset \implies \neg \mathrm{HasThoughts}(\mathrm{Swampman}) \text{ vs. Narrow Supervenience}",
                conflict_signature="Causal-historical semantic externalism colliding with narrow physical supervenience of mental content",
                archetypes={"primary": "ARCH-UNCLASSIFIED", "secondary": ["ARCH-05"]},
                resolution_status="Active divide in philosophy of mind: Externalists/teleosemanticists (Davidson 1987, Millikan) deny Swampman intentional thoughts initially; Narrow-content theorists and phenomenal intentionality theorists reject historical externalism.",
                sources=["SRC-PHI-000066-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Donald Davidson (1987) APA Presidential Address verified. Held as ARCH-UNCLASSIFIED singleton rather than forced into mereology (ARCH-05).",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-05 tentative)", "Verified (ARCH-UNCLASSIFIED)", "Independent review overturned ARCH-05; core conflict is teleosemantic externalism vs narrow supervenience.", "dpa-phi-000066-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PHI-000066-A",
                    paradox_id="DPA-PHI-000066",
                    tier=2,
                    author="Donald Davidson",
                    editor_or_translator=None,
                    title="Knowing One's Own Mind",
                    publication_date="1987-01-01",
                    publisher_or_journal="Proceedings and Addresses of the American Philosophical Association",
                    volume_issue_pages="Vol. 60, No. 3, pp. 441-458",
                    stable_id_or_url="https://doi.org/10.2307/3131782",
                    source_type="Original Philosophical Paper (APA Presidential Address)",
                    claim_supported="Original Swampman thought experiment testing externalist mental content.",
                    original_quote_or_text="My replica, The Swampman, moves exactly as I did... It can't mean what I do by the word 'house', for example, since the sound 'house' it makes was not learned in a context that would give it the right meaning.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Held as ARCH-UNCLASSIFIED singleton; externalist mental content conflict distinct from mereology.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000043",
                canonical_name="Zeno's Dichotomy Paradox",
                aliases=["The Racecourse Bisection Paradox", "Zeno's First Paradox of Motion"],
                record_type="Philosophical paradox",
                discipline="MAT",
                originator="Zeno of Elea",
                first_documented="c. 450 BCE",
                original_formulation="That which is in locomotion must arrive at the half-way stage before it arrives at the goal, and before that at the quarter-way stage, ad infinitum, so motion can neither start nor finish.",
                assumptions=[
                    "Spatial intervals are infinitely divisible by repeated bisection.",
                    "Traversing [0, d] requires sequentially traversing infinitely many sub-intervals.",
                    "Completing infinitely many sequential sub-traversals in finite time is impossible.",
                ],
                rules=["Recursive Spatial Bisection", "Additivity of Traversal Durations"],
                formal_representation=r"d = \sum_{n=1}^{\infty} \frac{d}{2^n} = d \quad \text{vs.} \quad \mathrm{card}(\{[d(1-2^{-n+1}), d(1-2^{-n})]\}_{n \in \mathbb{N}}) = \aleph_0",
                conflict_signature="Countable recursive bisection supertask vs finite convergent geometric sum",
                archetypes={"primary": "ARCH-03", "secondary": []},
                resolution_status="Mathematically resolved via convergent geometric series Sum_{n=1}^inf 2^{-n} = 1 and measure theory; philosophically studied in supertask kinematics.",
                sources=["SRC-MAT-000043-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Aristotle Physics VI:9, 239b11-14 (DK 29 A25) critical edition verified. Fragmentary ancient transmission properly labeled.",
                    is_fragmentary_transmission=True,
                    attribution_confidence_score=0.90,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Zeno Variant Ingestion", "dpa-mat-000043-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000043-A",
                    paradox_id="DPA-MAT-000043",
                    tier=3,
                    author="Aristotle",
                    editor_or_translator="W.D. Ross (ed.) / Diels-Kranz DK 29 A25",
                    title="Physica (Physics)",
                    publication_date="-0350",
                    publisher_or_journal="Oxford Classical Texts / Clarendon Press",
                    volume_issue_pages="Book VI, Chapter 9, 239b11-14",
                    stable_id_or_url="urn:cts:greekLit:tlg0086.tlg031:6.9",
                    source_type="Classical Scholarly Edition (Fragmentary Transmission)",
                    claim_supported="Primary ancient attestation of Zeno's Dichotomy argument against motion.",
                    original_quote_or_text="The first asserts the non-existence of motion on the ground that that which is in locomotion must arrive at the half-way stage before it arrives at the goal.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified fragmentary ancient paradox in ARCH-03; structurally equivalent to Zeno's Achilles.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-MAT-000044",
                canonical_name="Zeno's Arrow Paradox",
                aliases=["The Flying Arrow at Rest", "Zeno's Third Paradox of Motion"],
                record_type="Philosophical paradox",
                discipline="MAT",
                originator="Zeno of Elea",
                first_documented="c. 450 BCE",
                original_formulation="If everything when it occupies an equal space is at rest, and if that which is in locomotion is always occupying such a space at any durationless moment, the flying arrow is therefore motionless.",
                assumptions=[
                    "Time is composed strictly of durationless point-instants t in R.",
                    "At any single durationless instant t_0, an arrow occupies a spatial volume congruent to itself and traverses zero distance.",
                    "If an object is at rest at every instant of an interval, it moves nowhere across the interval.",
                ],
                rules=["Point-Set Continuum Decomposition", "Additivity of Zero Displacements"],
                formal_representation=r"\forall t_0 \in [a,b], \, \Delta x(\{t_0\}) = 0 \quad \text{vs.} \quad v(t_0) = \lim_{\Delta t \to 0} \frac{x(t_0 + \Delta t) - x(t_0)}{\Delta t} \neq 0",
                conflict_signature="Durationless instantaneous rest locus vs neighborhood differential velocity",
                archetypes={"primary": "ARCH-03", "secondary": []},
                resolution_status="Resolved in standard Weierstrassian calculus ('at-at' theory of motion, Russell 1903): motion is a functional mapping t -> x(t) across open neighborhoods, not an intrinsic property of isolated durationless instants.",
                sources=["SRC-MAT-000044-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Aristotle Physics VI:9, 239b5-9, 239b30-33 (DK 29 A27) critical edition verified.",
                    is_fragmentary_transmission=True,
                    attribution_confidence_score=0.90,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Zeno Variant Ingestion", "dpa-mat-000044-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-MAT-000044-A",
                    paradox_id="DPA-MAT-000044",
                    tier=3,
                    author="Aristotle",
                    editor_or_translator="W.D. Ross (ed.) / Diels-Kranz DK 29 A27",
                    title="Physica (Physics)",
                    publication_date="-0350",
                    publisher_or_journal="Oxford Classical Texts / Clarendon Press",
                    volume_issue_pages="Book VI, Chapter 9, 239b5-9, 239b30-33",
                    stable_id_or_url="DK-29-A27",
                    source_type="Classical Scholarly Edition (Fragmentary Transmission)",
                    claim_supported="Primary ancient transmission of Zeno's flying arrow argument.",
                    original_quote_or_text="The third is that just mentioned, that the flying arrow is at rest, which result follows from the assumption that time is composed of moments.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified fragmentary ancient paradox in ARCH-03; distinct durationless-instant topology from Achilles/Dichotomy.",
        ),

        # ---------------- PROBABILITY & DECISION UNDER RISK (7) ----------------
        (
            ParadoxRecord(
                paradox_id="DPA-PRB-000077",
                canonical_name="Bertrand's Box Paradox",
                aliases=["Three Coin Chests Puzzle", "Bertrand's Gold and Silver Coins"],
                record_type="Probability puzzle",
                discipline="PRB",
                originator="Joseph Bertrand",
                first_documented="1889",
                original_formulation="Three identical chests have two drawers each: Chest 1 has two gold coins, Chest 2 has two silver coins, Chest 3 has one gold and one silver. One chest is chosen at random and one drawer opened reveals a gold coin. What is the probability the other drawer holds gold?",
                assumptions=[
                    "Uniform selection among the three chests (1/3 each) and between the two drawers (1/2 each).",
                    "Observed coin is Gold, eliminating Chest 2 (SS).",
                ],
                rules=["Kolmogorov Conditional Probability", "Bayes' Theorem over Ordered Coin Draws"],
                formal_representation=r"P(\text{Chest}_{GG} \mid G_1) = \frac{P(G_1 \mid \text{Chest}_{GG}) P(\text{Chest}_{GG})}{P(G_1)} = \frac{1 \cdot (1/3)}{1/2} = \frac{2}{3} \neq \frac{1}{2}",
                conflict_signature="Equiprobability illusion over remaining boxes ignoring 2:1 drawer-level likelihood ratio",
                archetypes={"primary": "ARCH-08", "secondary": []},
                resolution_status="Mathematically resolved: three equally likely gold drawers exist (two in GG, one in GS), so two out of three belong to the double-gold chest (2/3).",
                sources=["SRC-PRB-000077-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Joseph Bertrand (1889) Calcul des probabilités Ch. 1 pp. 2-3 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Probability Ingestion", "dpa-prb-000077-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PRB-000077-A",
                    paradox_id="DPA-PRB-000077",
                    tier=2,
                    author="Joseph Bertrand",
                    editor_or_translator=None,
                    title="Calcul des probabilités",
                    publication_date="1889",
                    publisher_or_journal="Gauthier-Villars et fils, Paris",
                    volume_issue_pages="Chapter 1, Section 2, pp. 2-3",
                    stable_id_or_url="Bertrand-1889-Ch1-Sec2",
                    source_type="Original Mathematical Monograph First Edition",
                    claim_supported="Original three-chest gold/silver conditional probability puzzle.",
                    original_quote_or_text="Trois coffrets d'aspect identique ont chacun deux tiroirs... J'ouvre un tiroir, j'y trouve une médaille d'or; quelle est la probabilité pour que l'autre médaille soit d'or?",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified conditional probability puzzle in ARCH-08; structurally isomorphic to Monty Hall and Three Prisoners.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PRB-000079",
                canonical_name="The Three Prisoners Problem",
                aliases=["Gardner's Prisoners Puzzle", "Warden Pardon Probability Paradox"],
                record_type="Probability puzzle",
                discipline="PRB",
                originator="Martin Gardner",
                first_documented="October 1959",
                original_formulation="Three prisoners A, B, C learn that one has been pardoned and two will be executed. A begs the honest warden to name one of {B, C} who will be executed (flipping a fair coin if A is pardoned). The warden names B. Does A's survival probability rise from 1/3 to 1/2?",
                assumptions=[
                    "Uniform prior pardon probability: P(A) = P(B) = P(C) = 1/3.",
                    "Warden never names A and never names the pardoned prisoner.",
                    "If A is pardoned, warden chooses uniformly between naming B and naming C.",
                ],
                rules=["Bayes' Theorem", "Protocol-Conditioned Likelihood Update"],
                formal_representation=r"P(\text{Pardon}_A \mid W_B) = \frac{(1/2)(1/3)}{1/2} = \frac{1}{3}, \quad P(\text{Pardon}_C \mid W_B) = \frac{1 \cdot (1/3)}{1/2} = \frac{2}{3}",
                conflict_signature="Asymmetric warden-naming protocol concentrating 2/3 survival posterior onto unmentioned prisoner C",
                archetypes={"primary": "ARCH-08", "secondary": []},
                resolution_status="Mathematically resolved: A remains at 1/3 while C rises to 2/3; strictly isomorphic to the Monty Hall Problem.",
                sources=["SRC-PRB-000079-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Martin Gardner (Oct 1959) Scientific American Mathematical Games column verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Probability Ingestion", "dpa-prb-000079-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PRB-000079-A",
                    paradox_id="DPA-PRB-000079",
                    tier=2,
                    author="Martin Gardner",
                    editor_or_translator=None,
                    title="Mathematical Games: Problems Involving Questions of Probability and Ambiguity",
                    publication_date="1959-10-01",
                    publisher_or_journal="Scientific American",
                    volume_issue_pages="Vol. 201, No. 4, pp. 174-182",
                    stable_id_or_url="https://www.jstor.org/stable/24940665",
                    source_type="Original Periodical Mathematical Column",
                    claim_supported="Definitive published formulation of the Three Prisoners problem.",
                    original_quote_or_text="Three men—A, B and C—were in separate cells under sentence of death when the governor selected one of them at random to be pardoned.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified probability puzzle in ARCH-08; canonical bijection to Monty Hall.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PRB-000083",
                canonical_name="Berkson's Paradox",
                aliases=["Berkson's Fallacy", "Hospital Admission Collider Bias"],
                record_type="Probability puzzle",
                discipline="PRB",
                originator="Joseph Berkson",
                first_documented="1946",
                original_formulation="Two diseases X and Y that are completely independent in the general population appear negatively correlated among hospitalized patients simply because having either X or Y suffices for hospital admission.",
                assumptions=[
                    "General population independence: P(X cap Y) = P(X)P(Y) with 0 < P(X), P(Y) < 1.",
                    "Selection event Z (hospitalization) occurs with higher probability when X or Y holds (idealized Z = X lor Y).",
                ],
                rules=["Conditional Probability Truncation", "Causal DAG Collider Conditioning (X -> Z <- Y)"],
                formal_representation=r"X \perp Y \land Z = (X \lor Y) \implies P(X \mid Y, Z) = P(X) < \frac{P(X)}{P(X \lor Y)} = P(X \mid Z)",
                conflict_signature="Causal collider conditioning inducing spurious negative association between independent causes",
                archetypes={"primary": "ARCH-08", "secondary": ["ARCH-16"]},
                resolution_status="Mathematically resolved in epidemiology and Judea Pearl's causal DAG framework: conditioning on a common effect (collider Z) opens a non-causal path X -> Z <- Y.",
                sources=["SRC-PRB-000083-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Joseph Berkson (1946) Biometrics Bulletin Vol. 2 No. 3 pp. 47-53 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Probability Ingestion", "dpa-prb-000083-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PRB-000083-A",
                    paradox_id="DPA-PRB-000083",
                    tier=2,
                    author="Joseph Berkson",
                    editor_or_translator=None,
                    title="Limitations of the Application of Fourfold Table Analysis to Hospital Data",
                    publication_date="1946-06-01",
                    publisher_or_journal="Biometrics Bulletin",
                    volume_issue_pages="Vol. 2, No. 3, pp. 47-53",
                    stable_id_or_url="https://doi.org/10.2307/3002000",
                    source_type="Original Biostatistical Paper",
                    claim_supported="Discovery of selection-induced spurious association in hospital fourfold tables.",
                    original_quote_or_text="Even if two diseases have no relation to each other in the population at large, they will appear associated in hospital statistics.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified collider-selection conditioning puzzle in ARCH-08.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PRB-000084",
                canonical_name="St. Petersburg Paradox",
                aliases=["Bernoulli's Infinite Expectation Gamble", "St. Petersburg Lottery"],
                record_type="Probability puzzle",
                discipline="PRB",
                originator="Nicolaus Bernoulli / Daniel Bernoulli",
                first_documented="1713 (Nicolaus) / 1738 (Daniel)",
                original_formulation="Peter tosses a fair coin repeatedly until Heads first appears on toss k, paying Paul 2^k ducats. The expected monetary value is 1 + 1 + 1 + ... = infinity, yet no sensible person would pay more than a modest finite sum to enter.",
                assumptions=[
                    "Unbounded casino bankroll and arbitrarily small tail probabilities 2^{-k}.",
                    "Classical norm that fair price of a lottery equals its linear expected monetary value E[X].",
                ],
                rules=["Infinite Series Expectation", "Expected Utility Theory"],
                formal_representation=r"E[X] = \sum_{k=1}^{\infty} 2^{-k} \cdot 2^k = \infty \quad \text{vs.} \quad E[\ln(w_0 + 2^k)] = \sum_{k=1}^{\infty} 2^{-k} \ln(w_0 + 2^k) < \infty",
                conflict_signature="Divergent linear monetary expectation colliding with bounded rational willingness-to-pay",
                archetypes={"primary": "ARCH-19", "secondary": ["ARCH-03"]},
                resolution_status="Catalyzed Daniel Bernoulli's (1738) diminishing marginal utility (log utility); note Menger (1934) showed unbounded utility functions recreate super-St. Petersburg lotteries unless utility itself is bounded.",
                sources=["SRC-PRB-000084-A", "SRC-PRB-000084-B"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Montmort (1713) printing Nicolaus Bernoulli's letter and Daniel Bernoulli (1738) St. Petersburg Academy memoir verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-03 tentative)", "Verified (ARCH-19)", "Reassigned primary to ARCH-19 (Expected Utility Axiomatic Violation) with ARCH-03 secondary.", "dpa-prb-000084-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PRB-000084-A",
                    paradox_id="DPA-PRB-000084",
                    tier=2,
                    author="Nicolaus Bernoulli (in Pierre Rémond de Montmort)",
                    editor_or_translator=None,
                    title="Essay d'analyse sur les jeux de hazard (2nd ed.)",
                    publication_date="1713",
                    publisher_or_journal="Jacque Quillau, Paris",
                    volume_issue_pages="Letter of 9 September 1713, p. 402",
                    stable_id_or_url="Montmort-Bernoulli-1713-p402",
                    source_type="Original Printed Mathematical Correspondence",
                    claim_supported="Earliest printed formulation of the geometric doubling coin-toss problem.",
                    original_quote_or_text="A promet de donner un écu à B, si avec un dé ordinaire il amène au premier coup 6 points, deux écus s'il amène le 6 au second coup...",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                ),
                SourceRecord(
                    source_id="SRC-PRB-000084-B",
                    paradox_id="DPA-PRB-000084",
                    tier=2,
                    author="Daniel Bernoulli",
                    editor_or_translator="L. Sommer (1954 Econometrica trans.)",
                    title="Specimen theoriae novae de mensura sortis",
                    publication_date="1738",
                    publisher_or_journal="Commentarii Academiae Scientiarum Imperialis Petropolitanae",
                    volume_issue_pages="Vol. 5 (1730-1731, pub. 1738), pp. 175-192",
                    stable_id_or_url="Bernoulli-Petropolitanae-1738",
                    source_type="Original Mathematical / Economic Memoir",
                    claim_supported="Canonical St. Petersburg presentation and invention of logarithmic moral expectation (utility).",
                    original_quote_or_text="Valor non est aestimandus ex pretio rei, sed ex emolumento, quod unusquisque inde capessit.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                ),
            ],
            "Verified expected-value divergence puzzle in ARCH-19 (secondary ARCH-03).",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PRB-000085",
                canonical_name="The Sleeping Beauty Problem",
                aliases=["Elga-Zuboff Self-Locating Credence Puzzle", "Halfer vs Thirder Paradox"],
                record_type="Probability puzzle",
                discipline="PRB",
                originator="Arnold Zuboff / Adam Elga",
                first_documented="1990 (Zuboff) / 2000 (Elga)",
                original_formulation="Researchers put Sleeping Beauty to sleep Sunday and toss a fair coin. If Heads, they wake her Monday only; if Tails, they wake her Monday, erase her memory of Monday via amnesia drug, and wake her again Tuesday. Upon awakening, what credence should she assign to Heads: 1/2 or 1/3?",
                assumptions=[
                    "Sleeping Beauty knows the experimental protocol and that the coin was fair (P_Sunday(Heads) = 1/2).",
                    "Monday and Tuesday awakenings are subjectively indistinguishable due to memory erasure.",
                ],
                rules=["Bayesian Conditionalization", "De Se / Centered Indexical Probability Updating"],
                formal_representation=r"P_{\mathrm{Halfer}}(H \mid \text{Awake}) = \frac{1}{2} \quad \text{vs.} \quad P_{\mathrm{Thirder}}(H \mid \text{Awake}_{\text{now}}) = \frac{1}{3}",
                conflict_signature="Indexical self-locating credence split between uncentered reflection (1/2) and centered awakening frequency (1/3)",
                archetypes={"primary": "ARCH-08", "secondary": ["ARCH-15"]},
                resolution_status="Actively debated in formal epistemology: Thirders (Elga 2000) condition over three centered worlds {(H,Mon),(T,Mon),(T,Tue)}; Halfers (Lewis 2001) uphold Reflection since Beauty knew on Sunday she would wake at least once.",
                sources=["SRC-PRB-000085-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Adam Elga (2000) Analysis Vol. 60 pp. 143-147 verified (crediting Arnold Zuboff).",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Probability / Epistemology Ingestion", "dpa-prb-000085-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PRB-000085-A",
                    paradox_id="DPA-PRB-000085",
                    tier=2,
                    author="Adam Elga",
                    editor_or_translator=None,
                    title="Self-locating Belief and the Sleeping Beauty Problem",
                    publication_date="2000-04-01",
                    publisher_or_journal="Analysis",
                    volume_issue_pages="Vol. 60, No. 2, pp. 143-147",
                    stable_id_or_url="https://doi.org/10.1093/analys/60.2.143",
                    source_type="Original Formal Epistemology Paper",
                    claim_supported="Definitive Sleeping Beauty protocol and argument for the 1/3 credence assignment.",
                    original_quote_or_text="Some researchers are going to put you to sleep. During the two days that your sleep will last, they will briefly wake you up either once or twice, depending on the toss of a fair coin.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified centered-credence conditioning puzzle in ARCH-08.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-DEC-000092",
                canonical_name="Allais Paradox",
                aliases=["Allais Certainty Effect", "Independence Axiom Counterexample"],
                record_type="Established paradox",
                discipline="DEC",
                originator="Maurice Allais",
                first_documented="1953",
                original_formulation="Presented with Gamble 1A ($1M certain) vs 1B (10% $5M, 89% $1M, 1% $0), people strictly prefer 1A; yet presented with 2A (11% $1M, 89% $0) vs 2B (10% $5M, 90% $0), the same people strictly prefer 2B, violating expected utility.",
                assumptions=[
                    "Known objective lottery probabilities.",
                    "von Neumann–Morgenstern Independence Axiom: mixing two lotteries with a common third outcome preserves preference order.",
                ],
                rules=["von Neumann–Morgenstern Expected Utility Axioms", "Linearity in Probabilities"],
                formal_representation=r"u(1) > 0.10 u(5) + 0.89 u(1) + 0.01 u(0) \iff 0.11 u(1) + 0.89 u(0) > 0.10 u(5) + 0.90 u(0) \quad (\text{contradicted by } 2B \succ 2A)",
                conflict_signature="Objective risk certainty effect violating von Neumann–Morgenstern Independence linearity",
                archetypes={"primary": "ARCH-19", "secondary": []},
                resolution_status="Foundational driver of non-expected utility theories: Kahneman & Tversky's Prospect Theory (probability weighting) and Quiggin's Rank-Dependent Expected Utility.",
                sources=["SRC-DEC-000092-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Maurice Allais (1953) Econometrica Vol. 21 pp. 503-546 verified. Overturned tentative ARCH-11 guess -> ARCH-19.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-11 tentative)", "Verified (ARCH-19)", "Independent review moved from ARCH-11 to candidate ARCH-19 (Expected Utility Axiom Violation).", "dpa-dec-000092-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-DEC-000092-A",
                    paradox_id="DPA-DEC-000092",
                    tier=2,
                    author="Maurice Allais",
                    editor_or_translator=None,
                    title="Le comportement de l'homme rationnel devant le risque: critique des postulats et axiomes de l'école américaine",
                    publication_date="1953-10-01",
                    publisher_or_journal="Econometrica",
                    volume_issue_pages="Vol. 21, No. 4, pp. 503-546",
                    stable_id_or_url="https://doi.org/10.2307/1907921",
                    source_type="Original Decision Theory / Econometrics Paper",
                    claim_supported="Original two-pair lottery refutation of the vNM Independence postulate.",
                    original_quote_or_text="Préférez-vous la situation A (certitude de recevoir 100 millions) à la situation B (10 chances sur 100 de gagner 500 millions, 89 de gagner 100 millions, 1 de ne rien gagner)?",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified expected-utility violation under objective risk; anchors candidate ARCH-19.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-DEC-000093",
                canonical_name="Ellsberg Paradox",
                aliases=["Ellsberg Three-Color Urn", "Ambiguity Aversion Paradox"],
                record_type="Established paradox",
                discipline="DEC",
                originator="Daniel Ellsberg",
                first_documented="1961",
                original_formulation="An urn holds 30 red balls and 60 balls that are black or yellow in unknown proportion. Decision-makers strictly prefer betting on Red over Black (known 1/3 vs ambiguous), yet strictly prefer betting on Black-or-Yellow over Red-or-Yellow (known 2/3 vs ambiguous).",
                assumptions=[
                    "Savage's Subjective Expected Utility (SEU) Sure-Thing Principle.",
                    "Existence of a single additive subjective probability distribution P(R) + P(B) + P(Y) = 1.",
                ],
                rules=["Savage's Sure-Thing Principle", "Finite Additivity of Subjective Probability"],
                formal_representation=r"f_R \succ f_B \implies P(R) > P(B), \quad \text{while} \quad f_{B \cup Y} \succ f_{R \cup Y} \implies P(B) + P(Y) > P(R) + P(Y) \implies P(B) > P(R)",
                conflict_signature="Knightian ambiguity aversion precluding any additive subjective probability representation",
                archetypes={"primary": "ARCH-19", "secondary": []},
                resolution_status="Resolved via non-additive Choquet expected utility (Schmeidler 1989) and Maxmin Expected Utility with multiple priors (Gilboa & Schmeidler 1989).",
                sources=["SRC-DEC-000093-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Daniel Ellsberg (1961) Quarterly Journal of Economics Vol. 75 verified. Overturned tentative ARCH-08 guess -> ARCH-19.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-08 tentative)", "Verified (ARCH-19)", "Independent review moved from ARCH-08 to ARCH-19 (Savage Sure-Thing violation under ambiguity).", "dpa-dec-000093-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-DEC-000093-A",
                    paradox_id="DPA-DEC-000093",
                    tier=2,
                    author="Daniel Ellsberg",
                    editor_or_translator=None,
                    title="Risk, Ambiguity, and the Savage Axioms",
                    publication_date="1961-11-01",
                    publisher_or_journal="The Quarterly Journal of Economics",
                    volume_issue_pages="Vol. 75, No. 4, pp. 643-669",
                    stable_id_or_url="https://doi.org/10.2307/1884324",
                    source_type="Original Decision Theory / Economics Paper",
                    claim_supported="Original urn experiments demonstrating ambiguity aversion incompatible with Savage's axioms.",
                    original_quote_or_text="There are uncertainties that are not risks, and rational men may violate the Savage axioms when confronted with ambiguity.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified Savage Sure-Thing violation under Knightian ambiguity in ARCH-19.",
        ),

        # ---------------- EPISTEMOLOGY (6) ----------------
        (
            ParadoxRecord(
                paradox_id="DPA-PHI-000074",
                canonical_name="The Raven Paradox",
                aliases=["Hempel's Paradox of Confirmation", "Indoor Ornithology Paradox"],
                record_type="Philosophical paradox",
                discipline="PHI",
                originator="Carl G. Hempel",
                first_documented="1945",
                original_formulation="'All ravens are black' is logically equivalent to 'All non-black things are non-ravens.' Since observing a non-black non-raven (such as a white shoe) confirms the latter, equivalence entails that observing a white shoe indoors confirms that all ravens are black.",
                assumptions=[
                    "Nicod's Criterion: Universal conditional forall x (F(x) -> G(x)) is confirmed by any positive instance F(a) & G(a).",
                    "Equivalence Condition: If E confirms H_1 and H_1 is logically equivalent to H_2, then E confirms H_2.",
                ],
                rules=["Classical First-Order Contraposition", "Qualitative Confirmation Logic"],
                formal_representation=r"(\forall x \, (Rx \to Bx)) \equiv (\forall x \, (\neg Bx \to \neg Rx)) \land \mathrm{Conf}(\neg Ba \land \neg Ra, \forall x (\neg Bx \to \neg Rx)) \vdash \mathrm{Conf}(\neg Ba \land \neg Ra, \forall x (Rx \to Bx))",
                conflict_signature="Contrapositive syntactic equivalence allowing arbitrary non-instances to confirm universal empirical laws",
                archetypes={"primary": "ARCH-20", "secondary": []},
                resolution_status="Bayesian confirmation resolution (Good, Maher, Fitelson): in our universe |~B| >> |R|, so observing a non-black non-raven provides minuscule but strictly positive Bayesian confirmation P(H|E) = P(H) + epsilon; Hempel himself accepted positive confirmation while diagnosing the illusion as unauthorized background knowledge.",
                sources=["SRC-PHI-000074-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Carl Hempel (1945) Mind Vol. 54 pp. 1-26 verified. Assigned to candidate ARCH-20.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-08 tentative)", "Verified (ARCH-20)", "Independent review assigned to ARCH-20 (Inductive Confirmation & Projectibility).", "dpa-phi-000074-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PHI-000074-A",
                    paradox_id="DPA-PHI-000074",
                    tier=2,
                    author="Carl G. Hempel",
                    editor_or_translator=None,
                    title="Studies in the Logic of Confirmation (I.)",
                    publication_date="1945-01-01",
                    publisher_or_journal="Mind",
                    volume_issue_pages="New Series, Vol. 54, No. 213, pp. 1-26",
                    stable_id_or_url="https://doi.org/10.1093/mind/LIV.213.1",
                    source_type="Original Philosophy of Science Paper",
                    claim_supported="Definitive formulation of the ravens paradox from Nicod's criterion and equivalence.",
                    original_quote_or_text="Any red pencil, any green leaf, any yellow cow, etc., becomes confirming evidence for the hypothesis that all ravens are black.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified inductive confirmation paradox in ARCH-20.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PHI-000075",
                canonical_name="Goodman's New Riddle of Induction",
                aliases=["The Grue Paradox", "Green vs Grue Projectibility Riddle"],
                record_type="Philosophical paradox",
                discipline="PHI",
                originator="Nelson Goodman",
                first_documented="1955",
                original_formulation="Define 'grue' as applying to all things examined before future time t_0 just in case they are green, and to other things just in case they are blue. Every emerald examined before t_0 is both green and grue, giving equal enumerative inductive support to 'all emeralds after t_0 are blue.'",
                assumptions=[
                    "Purely syntactic enumerative induction treats all well-formed one-place predicates symmetrically.",
                    "Symmetry: relative to {grue, bleen}, 'green' and 'blue' are equally time-indexed.",
                ],
                rules=["Enumerative Inductive Projection", "Interdefinability of {Green, Blue} and {Grue, Bleen}"],
                formal_representation=r"\mathrm{Grue}(x) \iff ((t(x) < t_0 \land \mathrm{Green}(x)) \lor (t(x) \ge t_0 \land \mathrm{Blue}(x))) \implies \forall e \in E_{<t_0}, \, \mathrm{Green}(e) \land \mathrm{Grue}(e)",
                conflict_signature="Time-indexed non-projectible predicate underdetermining inductive law projection",
                archetypes={"primary": "ARCH-20", "secondary": ["ARCH-15"]},
                resolution_status="Goodman's linguistic entrenchment theory; natural-kind metaphysics (Lewis); Bayesian nonuniform priors / Kolmogorov minimum description length.",
                sources=["SRC-PHI-000075-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Nelson Goodman (1955) Fact, Fiction, and Forecast Ch. III verified. Assigned to ARCH-20.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-15 tentative)", "Verified (ARCH-20)", "Independent review assigned to ARCH-20 (Inductive Confirmation & Projectibility).", "dpa-phi-000075-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PHI-000075-A",
                    paradox_id="DPA-PHI-000075",
                    tier=2,
                    author="Nelson Goodman",
                    editor_or_translator=None,
                    title="Fact, Fiction, and Forecast",
                    publication_date="1955",
                    publisher_or_journal="Harvard University Press, Cambridge, MA",
                    volume_issue_pages="Chapter III: The New Riddle of Induction, pp. 72-81",
                    stable_id_or_url="Goodman-FactFictionForecast-1955",
                    source_type="Original Philosophical Monograph First Edition",
                    claim_supported="Coinage of 'grue' and demonstration that syntactic induction fails without predicate projectibility.",
                    original_quote_or_text="Suppose that all emeralds examined before a certain time t are green... Now let me introduce another predicate less familiar than 'green'. It is the predicate 'grue'.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified inductive projectibility paradox in ARCH-20.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PHI-000072",
                canonical_name="The Lottery Paradox",
                aliases=["Kyburg's Lottery Paradox", "Lockean Acceptance Closure Antinomy"],
                record_type="Philosophical paradox",
                discipline="PHI",
                originator="Henry E. Kyburg Jr.",
                first_documented="1961",
                original_formulation="In a fair 1,000,000-ticket lottery with one guaranteed winner, it is rational to accept 'Ticket i will lose' (p = 0.999999) for each i = 1...1,000,000. Yet conjoining all 1,000,000 accepted beliefs entails 'No ticket wins,' contradicting certainty that one ticket wins.",
                assumptions=[
                    "Lockean Thesis: Rational outright belief B(phi) is warranted whenever P(phi) >= t for threshold t < 1.",
                    "Deductive Conjunctive Closure: B(phi) & B(psi) -> B(phi & psi).",
                    "Epistemic Consistency: Rational belief set cannot simultaneously contain psi and ~psi.",
                ],
                rules=["Finite Probability Partition", "Multi-Premise Conjunctive Closure"],
                formal_representation=r"\forall i \in \{1,\dots,N\}, \, P(\neg W_i) = 1 - \frac{1}{N} \ge t \implies B(\neg W_i) \vdash B\left(\bigwedge_{i=1}^N \neg W_i\right) \land B\left(\bigvee_{i=1}^N W_i\right) \vdash \bot",
                conflict_signature="Lockean high-probability acceptance threshold colliding with deductive conjunctive closure",
                archetypes={"primary": "ARCH-18", "secondary": ["ARCH-08"]},
                resolution_status="Requires rejecting either Lockean threshold sufficiency (Williamson: knowledge/belief requires normic support or p=1), or multi-premise conjunctive closure (Kyburg 1961, Foley), or contextualizing thresholds (Leitgeb's stability theory).",
                sources=["SRC-PHI-000072-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Henry Kyburg (1961) Probability and the Logic of Rational Belief p. 197 verified. Assigned to ARCH-18.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-08 tentative)", "Verified (ARCH-18)", "Overturned ARCH-08; anchors candidate ARCH-18 (Epistemic Threshold & Conjunctive Closure).", "dpa-phi-000072-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PHI-000072-A",
                    paradox_id="DPA-PHI-000072",
                    tier=2,
                    author="Henry E. Kyburg Jr.",
                    editor_or_translator=None,
                    title="Probability and the Logic of Rational Belief",
                    publication_date="1961",
                    publisher_or_journal="Wesleyan University Press, Middletown, CT",
                    volume_issue_pages="Chapter 10, p. 197",
                    stable_id_or_url="Kyburg-1961-p197",
                    source_type="Original Formal Epistemology Monograph First Edition",
                    claim_supported="Original formulation of the lottery paradox against conjunctive closure of rational acceptance.",
                    original_quote_or_text="Consider a fair, million-ticket lottery... For each ticket i, it is practical certainty that ticket i will not win.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified threshold-closure antinomy in ARCH-18.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-PHI-000073",
                canonical_name="The Preface Paradox",
                aliases=["Makinson's Preface Antinomy", "Fallibilist Author Paradox"],
                record_type="Philosophical paradox",
                discipline="PHI",
                originator="David C. Makinson",
                first_documented="1965",
                original_formulation="An academic author has strong independent evidence for every factual assertion s_1...s_n in a lengthy monograph, rationally believing each one. Yet aware of universal human fallibility, in the preface the author rationally believes ~(s_1 & ... & s_n)—rendering the total belief set logically inconsistent.",
                assumptions=[
                    "First-order evidential rationality warrants believing each carefully researched claim s_i.",
                    "Higher-order inductive humility warrants believing at least one error exists across large n.",
                    "Conjunctive closure and consistency norms on rational belief.",
                ],
                rules=["Multi-Premise Conjunctive Closure", "Classical Propositional Consistency"],
                formal_representation=r"\{B(s_1), \dots, B(s_n), B(\neg(s_1 \land \dots \land s_n))\} \vdash B(s_1 \land \dots \land s_n) \land B(\neg(s_1 \land \dots \land s_n))",
                conflict_signature="Reflective epistemic fallibilism colliding with deductive conjunctive closure over accepted claims",
                archetypes={"primary": "ARCH-18", "secondary": []},
                resolution_status="Supports epistemic dialetheism/non-adjunctive belief revision (Makinson 1965, Christensen 2004: rational full belief need not be deductively consistent across large sets).",
                sources=["SRC-PHI-000073-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="David Makinson (1965) Analysis Vol. 25 pp. 205-207 verified. Assigned to ARCH-18.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-08 tentative)", "Verified (ARCH-18)", "Overturned ARCH-08; structural sibling of Lottery Paradox in ARCH-18.", "dpa-phi-000073-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-PHI-000073-A",
                    paradox_id="DPA-PHI-000073",
                    tier=2,
                    author="D. C. Makinson",
                    editor_or_translator=None,
                    title="The Paradox of the Preface",
                    publication_date="1965-06-01",
                    publisher_or_journal="Analysis",
                    volume_issue_pages="Vol. 25, No. 6, pp. 205-207",
                    stable_id_or_url="https://doi.org/10.1093/analys/25.6.205",
                    source_type="Original Epistemological Paper",
                    claim_supported="Original formulation of the preface paradox distinguishing heterogeneous fallibility from lottery partitions.",
                    original_quote_or_text="It is customary for authors of academic books to include in their prefaces remarks to the effect that for any errors that remain, the author alone is responsible.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified conjunctive-closure antinomy in ARCH-18; structural sibling of Lottery Paradox.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-LOG-000019",
                canonical_name="Fitch's Paradox of Knowability",
                aliases=["Church–Fitch Knowability Theorem", "Anti-Realist Omniscience Collapse"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="LOG",
                originator="Frederic B. Fitch / Alonzo Church",
                first_documented="1945 (Church referee report) / 1963 (Fitch publication)",
                original_formulation="In bimodal epistemic logic, the modest verificationist thesis 'Every truth is possibly known' (p -> Diamond K p) entails the extreme omniscience thesis 'Every truth is already actually known' (p -> K p).",
                assumptions=[
                    "Knowability Principle: forall p (p -> Diamond K p).",
                    "Factivity of Knowledge: K q -> q.",
                    "Distribution of Knowledge over Conjunction: K(p & q) -> (K p & K q), plus Modal Necessitation.",
                ],
                rules=["Normal Modal Logic K / T", "Epistemic Factivity & Conjunction Elimination"],
                formal_representation=r"\forall q (q \to \Diamond K q), \text{ let } q = (p \land \neg K p) \implies \Diamond K(p \land \neg K p) \implies \Diamond(K p \land \neg K p) \implies \bot \vdash \forall p (p \to K p)",
                conflict_signature="Modal epistemic knowability collapsing into actual omniscience via Moorean unknown-truth substitution",
                archetypes={"primary": "ARCH-15", "secondary": ["ARCH-01"]},
                resolution_status="Rigorous modal-epistemic theorem: anti-realists respond via intuitionistic logic rejecting double-negation elimination (Dummett, Tennant's Cartesian restriction to consistent propositions).",
                sources=["SRC-LOG-000019-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Fitch (1963) Journal of Symbolic Logic Vol. 28 Theorem 5 verified (crediting anonymous 1945 referee Alonzo Church).",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Epistemic Logic Ingestion", "dpa-log-000019-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-LOG-000019-A",
                    paradox_id="DPA-LOG-000019",
                    tier=2,
                    author="Frederic B. Fitch",
                    editor_or_translator=None,
                    title="A Logical Analysis of Some Value Concepts",
                    publication_date="1963-06-01",
                    publisher_or_journal="The Journal of Symbolic Logic",
                    volume_issue_pages="Vol. 28, No. 2, pp. 135-142 (Theorem 5)",
                    stable_id_or_url="https://doi.org/10.2307/2271594",
                    source_type="Original Symbolic Logic Paper",
                    claim_supported="First published formal proof of the collapse from knowability to omniscience.",
                    original_quote_or_text="Theorem 5: If there is some true proposition which nobody knows (or has known or will know) to be true, then there is a true proposition which nobody can know to be true.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified bimodal epistemic theorem in ARCH-15 (Constraint 4 compliant).",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-LOG-000020",
                canonical_name="Moore's Paradox",
                aliases=["Moorean Absurdity", "Omissive and Commissive Belief Paradox"],
                record_type="Philosophical paradox",
                discipline="LOG",
                originator="G. E. Moore",
                first_documented="1942",
                original_formulation="To say 'I went to the pictures last Tuesday, but I don't believe that I did' (p & ~B_i p) is absurd to assert or believe, even though what is asserted may quite easily be true.",
                assumptions=[
                    "Contingent Independence: Facts p and an agent's belief B_i(p) are logically independent (p & ~B_i p is satisfiable).",
                    "Norm of Assertion / Doxastic Consistency: Sincere assertion expresses belief B_i(phi), and rational belief distributes over conjunction with positive introspection (B_i p -> B_i B_i p).",
                ],
                rules=["Doxastic Logic KD45", "Speech-Act Norm of Sincere Assertion"],
                formal_representation=r"\Diamond(p \land \neg B_i p) \quad \text{yet} \quad B_i(p \land \neg B_i p) \vdash B_i p \land B_i \neg B_i p \vdash B_i \bot",
                conflict_signature="Truth-consistent conjunction becoming doxastically self-defeating under first-person belief or assertion",
                archetypes={"primary": "ARCH-15", "secondary": []},
                resolution_status="Resolved via Hintikka's (1962) doxastic logic (Moore sentences are 'doxastically indefensible') and speech-act theory (knowledge/belief norm of assertion).",
                sources=["SRC-LOG-000020-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="G.E. Moore (1942) Schilpp volume p. 543 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-01 tentative)", "Verified (ARCH-15)", "Reassigned from ARCH-01 to ARCH-15 (doxastic operator opacity rather than semantic truth falsity).", "dpa-log-000020-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-LOG-000020-A",
                    paradox_id="DPA-LOG-000020",
                    tier=2,
                    author="G. E. Moore",
                    editor_or_translator="Paul Arthur Schilpp (ed.)",
                    title="A Reply to My Critics (in The Philosophy of G. E. Moore)",
                    publication_date="1942",
                    publisher_or_journal="Northwestern University, Evanston & Chicago",
                    volume_issue_pages="p. 543",
                    stable_id_or_url="Moore-Schilpp-1942-p543",
                    source_type="Original Philosophical Essay First Edition",
                    claim_supported="First published statement of Moore's absurd-yet-possibly-true conjunction.",
                    original_quote_or_text="It is a paradox that it should be perfectly absurd to utter assertively words of which the meaning is something which may quite well be true.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified doxastic opacity paradox in ARCH-15.",
        ),

        # ---------------- LOGIC & COMPUTATION (6) ----------------
        (
            ParadoxRecord(
                paradox_id="DPA-LOG-000015",
                canonical_name="Richard's Paradox",
                aliases=["Richard's Diagonal Real Antinomy", "Countable Definability of Continuum Paradox"],
                record_type="Logical paradox",
                discipline="LOG",
                originator="Jules Richard",
                first_documented="1905",
                original_formulation="Order alphabetically and by length all finite French phrases that define a real number in (0,1), forming sequence E_1, E_2... Construct real number N whose n-th decimal digit alters the n-th digit of E_n. This finite French paragraph defines N, so N = E_k, yet N differs from E_k in the k-th place.",
                assumptions=[
                    "Finite natural-language expressions defining real numbers can be effectively enumerated.",
                    "Unrestricted semantic definability predicate inside the same language.",
                ],
                rules=["Cantor's Diagonal Digit Alteration", "Countable Lexicographic Enumeration"],
                formal_representation=r"d_n(N) = \mathrm{alter}(d_n(E_n)) \land N = \mathrm{Denote}(\ulcorner \text{this definition} \urcorner) = E_k \implies d_k(N) \neq d_k(N)",
                conflict_signature="Cantorian diagonalization over finitely definable real numbers self-refuting its own enumeration membership",
                archetypes={"primary": "ARCH-01", "secondary": ["ARCH-15"]},
                resolution_status="Resolved by separating object-language arithmetic definitions from meta-linguistic semantic satisfaction (Poincaré 1906, Tarski 1935); directly inspired Gödel (1931) and Turing (1936).",
                sources=["SRC-LOG-000015-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Jules Richard (1905) Revue générale des sciences Vol. 16 p. 541 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Logic Ingestion", "dpa-log-000015-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-LOG-000015-A",
                    paradox_id="DPA-LOG-000015",
                    tier=2,
                    author="Jules Richard",
                    editor_or_translator="J. van Heijenoort (1967 English trans.)",
                    title="Les principes des mathématiques et le problème des ensembles",
                    publication_date="1905-06-30",
                    publisher_or_journal="Revue générale des sciences pures et appliquées",
                    volume_issue_pages="Vol. 16, p. 541",
                    stable_id_or_url="Richard-1905-p541",
                    source_type="Original Mathematical / Logical Letter",
                    claim_supported="Original diagonal definability paradox of real numbers.",
                    original_quote_or_text="J'allais définir un certain ensemble de nombres que je nommerai l'ensemble E, à l'aide des considérations suivantes...",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified definability diagonalization antinomy in ARCH-01; structural sibling of Berry and König.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-LOG-000018",
                canonical_name="Quine's Paradox",
                aliases=["Norming-Quotation Liar", "Indexical-Free Liar Paradox"],
                record_type="Logical paradox",
                discipline="LOG",
                originator="Willard Van Orman Quine",
                first_documented="1962",
                original_formulation="'Yields falsehood when preceded by its quotation' yields falsehood when preceded by its quotation.",
                assumptions=[
                    "Syntactic quotation of an open predicate phrase produces a well-formed singular subject.",
                    "Classical Bivalence and Tarskian Truth Schema T('P') <-> P.",
                ],
                rules=["Syntactic Self-Norming (Quotation Substitution)", "Classical Bivalent Negation"],
                formal_representation=r"Q = \text{'yields falsehood when preceded by its quotation'}, \quad S = \ulcorner Q \urcorner \frown Q \implies (T(\ulcorner S \urcorner) \leftrightarrow \neg T(\ulcorner S \urcorner))",
                conflict_signature="Indexical-free syntactic self-quotation reproducing monadic truth-predicate diagonal negation",
                archetypes={"primary": "ARCH-01", "secondary": []},
                resolution_status="Demonstrates that banning demonstrative indexicals ('this sentence') or circular definitions cannot block the Liar, because Gödelian syntactic substitution suffices; requires Tarskian hierarchy or non-classical truth theories.",
                sources=["SRC-LOG-000018-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="W.V.O. Quine (1962) Scientific American Vol. 206 No. 4 pp. 84-96 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Logic Ingestion", "dpa-log-000018-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-LOG-000018-A",
                    paradox_id="DPA-LOG-000018",
                    tier=2,
                    author="W. V. Quine",
                    editor_or_translator=None,
                    title="Paradox",
                    publication_date="1962-04-01",
                    publisher_or_journal="Scientific American",
                    volume_issue_pages="Vol. 206, No. 4, pp. 84-96",
                    stable_id_or_url="https://www.jstor.org/stable/24937296",
                    source_type="Original Philosophical Logic Essay",
                    claim_supported="Introduction of the quotation-norming Liar sentence free of pronouns and demonstratives.",
                    original_quote_or_text="'Yields a falsehood when appended to its own quotation' yields a falsehood when appended to its own quotation.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Verified syntactic-substitution Liar isomorphism in ARCH-01.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-LOG-000021",
                canonical_name="Carroll's What the Tortoise Said to Achilles",
                aliases=["Carroll's Regress of Inference", "The Modus Ponens Detachment Regress"],
                record_type="Logical paradox",
                discipline="LOG",
                originator="Lewis Carroll (Charles Lutwidge Dodgson)",
                first_documented="April 1895",
                original_formulation="The Tortoise accepts Euclid's premises A and B ('If A and B are true, Z must be true'), yet declines to accept Z until Achilles writes down C ('If A and B and (if A and B then Z) are true, Z must be true') as a premise—generating an infinite regress of hypothetical premises without ever detaching Z.",
                assumptions=[
                    "Attempt to justify or compel application of an inference rule solely by adding conditional axioms to the premise set.",
                    "Conflation of metalogical inference rule (A, A -> Z |- Z) with object-language tautology ((A & (A -> Z)) -> Z).",
                ],
                rules=["Distinction between Axiomatic Premise and Metalogical Rule of Inference"],
                formal_representation=r"\Gamma_0 = \{A, A \to Z\}, \quad \Gamma_{k+1} = \Gamma_k \cup \left\{\big(\bigwedge \Gamma_k\big) \to Z\right\} \implies \bigcup_{k=0}^\infty \Gamma_k \text{ never detaches } Z \text{ without Modus Ponens}",
                conflict_signature="Infinite metalogical regress triggered by reducing Modus Ponens detachment to an axiomatic premise",
                archetypes={"primary": "ARCH-UNCLASSIFIED", "secondary": []},
                resolution_status="Foundational lesson of modern proof theory (Russell 1903, Ryle 1949, Gentzen): formal systems require at least one primitive rule of inference ('knowing how') irreducible to static axioms ('knowing that'). Held as ARCH-UNCLASSIFIED singleton.",
                sources=["SRC-LOG-000021-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Lewis Carroll (1895) Mind Vol. 4 No. 14 pp. 278-280 verified. Overturned tentative ARCH-03 guess -> ARCH-UNCLASSIFIED.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate (ARCH-03 tentative)", "Verified (ARCH-UNCLASSIFIED)", "Independent review overturned ARCH-03; metalogical rule-vs-axiom regress is not a kinematic supertask.", "dpa-log-000021-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-LOG-000021-A",
                    paradox_id="DPA-LOG-000021",
                    tier=2,
                    author="Lewis Carroll (Charles L. Dodgson)",
                    editor_or_translator=None,
                    title="What the Tortoise Said to Achilles",
                    publication_date="1895-04-01",
                    publisher_or_journal="Mind",
                    volume_issue_pages="New Series, Vol. 4, No. 14, pp. 278-280",
                    stable_id_or_url="https://doi.org/10.1093/mind/IV.14.278",
                    source_type="Original Logic Dialogue Paper",
                    claim_supported="Original demonstration of the infinite regress arising when Modus Ponens is treated as a premise.",
                    original_quote_or_text="Whatever Logic is good enough to tell me is worth writing down, said the Tortoise. So enter it in your notebook, please!",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Held as ARCH-UNCLASSIFIED singleton; metalogical detachment regress distinct from continuum supertasks.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-CMP-000103",
                canonical_name="Turing's Halting Problem",
                aliases=["Undecidability of the Halting Problem", "Turing Diagonal Machine Paradox"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="CMP",
                originator="Alan M. Turing / Martin Davis",
                first_documented="1936 (Turing) / 1958 (Davis halting formulation)",
                original_formulation="Suppose a total computable decider H(<M>, x) determines whether arbitrary program M halts on input x. Construct spoiler program D(<M>) that loops forever if H(<M>, <M>) says 'halts' and halts if H says 'loops.' Feeding D its own code <D> forces D(<D>) to halt iff it loops forever.",
                assumptions=[
                    "Universal Turing Machine encoding represents programs as finite integer/string data <M>.",
                    "Reductio Hypothesis: A single total computable decider H(<M>, x) in {0, 1} decides halting for all pairs.",
                ],
                rules=["Universal Computation", "Cantor-Turing Diagonal Self-Application", "Reductio ad Absurdum"],
                formal_representation=r"D(\langle M \rangle) = \begin{cases} \uparrow & \text{if } H(\langle M \rangle, \langle M \rangle) = 1 \\ \downarrow & \text{if } H(\langle M \rangle, \langle M \rangle) = 0 \end{cases} \implies (D(\langle D \rangle)\downarrow \iff D(\langle D \rangle)\uparrow) \vdash \neg \exists \text{ computable } H",
                conflict_signature="Diagonal self-application reductio proving recursive undecidability of program termination",
                archetypes={"primary": "ARCH-17", "secondary": ["ARCH-01"]},
                resolution_status="Rigorous cornerstone theorem of computability theory (NOT an inconsistency): the reductio refutes the existence of total computable H, proving the halting set K is recursively enumerable (Sigma^0_1) but not computable.",
                sources=["SRC-CMP-000103-A", "SRC-CMP-000103-B"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Turing (1936/1937) Proc. London Math. Soc. (circle-free/printing undecidability) and Martin Davis (1958) Computability and Unsolvability p. 70 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Computation Ingestion (ARCH-17 Constructive Diagonal Limit Theorem)", "dpa-cmp-000103-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-CMP-000103-A",
                    paradox_id="DPA-CMP-000103",
                    tier=2,
                    author="Alan M. Turing",
                    editor_or_translator=None,
                    title="On Computable Numbers, with an Application to the Entscheidungsproblem",
                    publication_date="1936-11-12",
                    publisher_or_journal="Proceedings of the London Mathematical Society",
                    volume_issue_pages="Series 2, Vol. 42, Part 3-4, pp. 230-265 (Section 8)",
                    stable_id_or_url="https://doi.org/10.1112/plms/s2-42.1.230",
                    source_type="Original Mathematical / Computability Paper",
                    claim_supported="Original universal computing machine and diagonal proof of undecidability.",
                    original_quote_or_text="We can show that there can be no machine E which, when supplied with the S.D of an arbitrary machine M, will determine whether M ever prints a given symbol.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                ),
                SourceRecord(
                    source_id="SRC-CMP-000103-B",
                    paradox_id="DPA-CMP-000103",
                    tier=2,
                    author="Martin Davis",
                    editor_or_translator=None,
                    title="Computability and Unsolvability",
                    publication_date="1958",
                    publisher_or_journal="McGraw-Hill Book Company, New York",
                    volume_issue_pages="Chapter 5, Section 2, p. 70",
                    stable_id_or_url="Davis-Computability-1958-p70",
                    source_type="Original Computability Monograph First Edition",
                    claim_supported="Canonical modern 'halting problem' formulation and terminology.",
                    original_quote_or_text="The problem of determining whether or not Z eventually halts having begun from a given initial instantaneous description is called the halting problem for Z.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                ),
            ],
            "Consistent formal undecidability theorem via diagonal reductio; anchors ARCH-17 per Constraint 4.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-CMP-000104",
                canonical_name="Gödel's First Incompleteness Theorem",
                aliases=["Gödel's Undecidable Sentence G", "Arithmetized Liar Incompleteness Theorem"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="CMP",
                originator="Kurt Gödel",
                first_documented="1931",
                original_formulation="In any consistent, effectively axiomatized formal system T capable of expressing elementary arithmetic, Gödel numbering constructs an arithmetical sentence G_T equivalent to 'G_T is not provable in T'—proving T is incomplete.",
                assumptions=[
                    "T is an effectively axiomatized, consistent (and omega-consistent, weakened to simple consistency by Rosser 1936) formal theory containing Robinson arithmetic Q.",
                    "Primitive recursive syntax arithmetization represents provability as Sigma^0_1 predicate Prov_T(x).",
                ],
                rules=["Carnap-Gödel Diagonal Lemma", "Representability of Primitive Recursive Relations"],
                formal_representation=r"T \vdash G_T \leftrightarrow \neg \mathrm{Prov}_T(\ulcorner G_T \urcorner) \implies (\mathrm{Con}(T) \implies T \nvdash G_T) \land (\omega\text{-}\mathrm{Con}(T) \implies T \nvdash \neg G_T)",
                conflict_signature="Diagonalization of syntactic provability converting Liar self-reference into formal incompleteness",
                archetypes={"primary": "ARCH-17", "secondary": ["ARCH-01"]},
                resolution_status="Rigorous metamathematical theorem (NOT an inconsistency): Gödel explicitly noted the analogy to the Liar and Richard's Paradox, escaping contradiction because arithmetical truth T(x) is undefinable whereas syntactic provability Prov_T(x) is definable and strictly weaker than truth.",
                sources=["SRC-CMP-000104-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Kurt Gödel (1931) Monatshefte für Mathematik und Physik Vol. 38 pp. 173-198 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Computation / Logic Ingestion (ARCH-17)", "dpa-cmp-000104-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-CMP-000104-A",
                    paradox_id="DPA-CMP-000104",
                    tier=2,
                    author="Kurt Gödel",
                    editor_or_translator="J. van Heijenoort (1967 English trans.)",
                    title="Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I",
                    publication_date="1931",
                    publisher_or_journal="Monatshefte für Mathematik und Physik",
                    volume_issue_pages="Vol. 38, Issue 1, pp. 173-198",
                    stable_id_or_url="https://doi.org/10.1007/BF01700692",
                    source_type="Original Metamathematical Paper First Edition",
                    claim_supported="Original proof of syntactic incompleteness via arithmetized diagonal self-reference, explicitly noting the Liar/Richard analogy.",
                    original_quote_or_text="Wir haben also einen Satz vor uns, der seine eigene Unbeweisbarkeit behauptet. Die Analogie dieses Schlusses mit der Antinomie Richard springt in die Augen; auch mit der 'Lügner'-Antinomie besteht eine nahe Verwandtschaft.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Consistent metamathematical incompleteness theorem in ARCH-17; structurally equivalent to Turing's Halting Problem.",
        ),
        (
            ParadoxRecord(
                paradox_id="DPA-CMP-000105",
                canonical_name="Löb's Theorem",
                aliases=["Henkin-Löb Provability Theorem", "Löb's Derivability Paradox"],
                record_type="Mathematical paradox or counterintuitive theorem",
                discipline="CMP",
                originator="Martin Hugo Löb",
                first_documented="1955",
                original_formulation="In Peano Arithmetic (or any theory T satisfying Hilbert–Bernays–Löb derivability conditions), if T proves 'If phi is provable in T, then phi is true' (Prov_T(code(phi)) -> phi), then T already proves phi outright!",
                assumptions=[
                    "Theory T satisfies the three Hilbert–Bernays–Löb derivability conditions for Prov_T.",
                    "Diagonal Lemma constructs Löb sentence L <-> (Prov_T(code(L)) -> phi).",
                ],
                rules=["Hilbert–Bernays–Löb Derivability Conditions (GL Modal Logic)", "Diagonal Lemma"],
                formal_representation=r"T \vdash L \leftrightarrow (\mathrm{Prov}_T(\ulcorner L \urcorner) \to \phi) \implies \Big(T \vdash (\mathrm{Prov}_T(\ulcorner \phi \urcorner) \to \phi) \implies T \vdash \phi\Big)",
                conflict_signature="Arithmetized Curry conditional restricting formal soundness reflection to already-provable sentences",
                archetypes={"primary": "ARCH-17", "secondary": ["ARCH-01"]},
                resolution_status="Rigorous theorem of provability logic GL (NOT an inconsistency): resolves Leon Henkin's (1952) question (a Henkin sentence asserting its own provability IS provable) and yields Gödel's Second Incompleteness Theorem upon setting phi = bot.",
                sources=["SRC-CMP-000105-A"],
                verification=VerificationRecord(
                    evidentiary_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                    verification_notes="Martin Hugo Löb (1955) Journal of Symbolic Logic Vol. 20 pp. 115-118 verified.",
                    is_fragmentary_transmission=False,
                    attribution_confidence_score=1.0,
                ),
                revision_history=[
                    RevisionEntry(ts_now, "Nicole Bess", "Candidate", "Verified", "Sprint 2 Computation / Logic Ingestion (ARCH-17)", "dpa-cmp-000105-s2")
                ],
            ),
            [
                SourceRecord(
                    source_id="SRC-CMP-000105-A",
                    paradox_id="DPA-CMP-000105",
                    tier=2,
                    author="M. H. Löb",
                    editor_or_translator=None,
                    title="Solution of a Problem of Leon Henkin",
                    publication_date="1955-06-01",
                    publisher_or_journal="The Journal of Symbolic Logic",
                    volume_issue_pages="Vol. 20, No. 2, pp. 115-118",
                    stable_id_or_url="https://doi.org/10.2307/2266895",
                    source_type="Original Symbolic Logic Paper",
                    claim_supported="Original proof of Löb's Theorem answering Henkin's self-provability problem via arithmetized Curry diagonalization.",
                    original_quote_or_text="Theorem: Let S be any statement. If 'If S is provable then S' is provable, then S is provable.",
                    verification_status="Verified",
                    verified_by="Nicole Bess",
                    verification_timestamp=ts_now,
                )
            ],
            "Consistent provability reflection theorem in ARCH-17; separated from Curry's antinomy per Constraint 4.",
        ),
    ]

    # ---------------- QUARANTINED DISPUTED CANDIDATES (2) ----------------
    disputed_candidates: List[Tuple[DisputedCandidateRecord, str]] = [
        (
            DisputedCandidateRecord(
                candidate_id="DISP-001",
                paradox_id="DPA-LOG-000017",
                canonical_name="Protagoras vs. Euathlus (The Court Paradox)",
                discipline="LOG",
                attributed_originators="Disputed: Protagoras & Euathlus (Athens) vs. Corax & Tisias (Syracuse, 5th c. BCE)",
                earliest_attestation="Aulus Gellius, Noctes Atticae V.10 (2nd c. CE); Sextus Empiricus, Adv. Math. II.96-99; Diogenes Laërtius IX.56",
                dispute_category="Contested Historical Attribution & Jurisdictional Non-Antinomy Dispute",
                competing_accounts=[
                    "Account A (Roman/Greek Doxography — Gellius V.10 & Diogenes Laërtius IX.56): Attributes the fee-upon-first-victory lawsuit to Protagoras and his pupil Euathlus in Athens.",
                    "Account B (Rhetorical Tradition — Sextus Empiricus Adv. Math. II.96-99): Attributes the identical crow-and-bad-egg courtroom dilemma to Corax and Tisias in Syracuse.",
                    "Account C (Modern Legal-Logical Analysis — Leibniz 1667, Lenzen 1977, Smullyan): Argues no logical contradiction exists; at the time of Lawsuit 1 Euathlus has not yet won a case (so Protagoras loses Lawsuit 1 on premature claim), after which Protagoras may validly file Lawsuit 2 to collect.",
                ],
                formal_assessment="Quarantined at Gate 2: Both historical originator and whether the dilemma is a genuine self-referential antinomy vs. a temporally premature contract suit remain disputed in scholarship.",
                primary_sources_cited=[
                    "Aulus Gellius, Noctes Atticae, Book V, Chapter 10 (c. 177 CE)",
                    "Sextus Empiricus, Adversus Mathematicos, Book II, Sections 96-99 (c. 200 CE)",
                    "Diogenes Laërtius, Lives of Eminent Philosophers, Book IX, Section 56 (c. 220 CE)",
                ],
                evidentiary_status="Disputed",
                reviewed_by="Nicole Bess",
                review_timestamp=ts_now,
            ),
            "Quarantined in disputed_candidates.jsonl: dual ancient attribution (Protagoras/Euathlus vs Corax/Tisias) and Leibnizian temporal-lawsuit resolution dispute.",
        ),
        (
            DisputedCandidateRecord(
                candidate_id="DISP-002",
                paradox_id="DPA-PHI-000076",
                canonical_name="The Epimenides Paradox",
                discipline="PHI",
                attributed_originators="Epimenides of Knossos (6th/7th c. BCE) via Epistle to Titus 1:12",
                earliest_attestation="Epistle to Titus 1:12 (1st c. CE) quoting lost Cretica / Peri Chresmon; Clement of Alexandria, Stromata I.14",
                dispute_category="Misattributed Logical Antinomy / Contingent Empirical Falsehood",
                competing_accounts=[
                    "Account A (Popular & Medieval Conflation): Treats Epimenides the Cretan's hexameter 'Cretans, always liars' (Kretes aei pseustai) as historically first version of the Liar Paradox.",
                    "Account B (Philological Context): Epimenides uttered a poetic invective condemning Cretans for claiming Zeus had a mortal tomb, with zero logical intent.",
                    "Account C (Formal Logical Analysis — Alonzo Church 1946, Arthur Prior 1958): Let C(x) = Cretan, U(x, p) = utters p. A Cretan uttering 'forall x, p (C(x) & U(x,p) -> ~p)' is NOT contradictory; it merely entails 'exists x, p (C(x) & U(x,p) & p)' (at least one Cretan once spoke truth), making Epimenides' statement contingently FALSE rather than paradoxical.",
                ],
                formal_assessment="Quarantined at Gate 2 & Gate 3: Fails universal antinomy status unless supplemented by the empirically false auxiliary premise that no Cretan ever spoke a single truth.",
                primary_sources_cited=[
                    "Novum Testamentum Graece (Nestle-Aland), Epistula ad Titum 1:12",
                    "Diels-Kranz, Die Fragmente der Vorsokratiker, Epimenides DK 3 B1",
                    "Alonzo Church, review in Journal of Symbolic Logic 11(4), 1946, pp. 130-131",
                ],
                evidentiary_status="Disputed",
                reviewed_by="Nicole Bess",
                review_timestamp=ts_now,
            ),
            "Quarantined in disputed_candidates.jsonl: contingently false universal generalization historically conflated with Eubulides' Pseudomenos.",
        ),
    ]

    # ---------------- REJECTED NEGATIVE CONTROLS (2 NEW) ----------------
    rejected_controls: List[Tuple[RejectedCandidateRecord, str]] = [
        (
            RejectedCandidateRecord(
                candidate_id="REJ-004",
                proposed_name="All Horses Are the Same Color (Pólya's Induction Puzzle)",
                proposed_by="Mathematical Folklore Candidate Queue",
                date_submitted="2026-11-24",
                rejection_date=ts_now,
                rejection_category="Invalid Deductive Step / Defective Mathematical Induction",
                falsification_receipt="FAIL_ANTI_TRIVIALITY_CHECK_1_DEFECTIVE_INDUCTION",
                formal_refutation="George Pólya (1954, Induction and Analogy in Mathematics, p. 120) explicitly presented this as a pedagogical fallacy: in passing from n=1 to n=2, the two subsets {h_1} and {h_2} have empty overlap ({h_1} cap {h_2} = emptyset), invalidating the inductive step. Unlike the Sorites Paradox (where vague boundary tolerance holds locally), this is a simple formal proof error.",
            ),
            "MAT",
        ),
        (
            RejectedCandidateRecord(
                candidate_id="REJ-005",
                proposed_name="The 0.999... != 1 Decimal Representation Puzzle",
                proposed_by="Elementary Analysis Candidate Queue",
                date_submitted="2026-11-24",
                rejection_date=ts_now,
                rejection_category="Syntactic Notation Equivocation / Non-Unique Radix Expansion",
                falsification_receipt="FAIL_ANTI_TRIVIALITY_CHECK_2_RADIX_EQUIVOCATION",
                formal_refutation="In standard real analysis (Archimedean complete ordered field R), the infinite decimal string '0.999...' denotes by definition lim_{N->inf} sum_{k=1}^N 9*10^{-k} = 1. Assuming distinct numeral strings must denote distinct reals mistakes non-injectivity of decimal notation on decimal rationals for a mathematical paradox.",
            ),
            "MAT",
        ),
    ]

    return verified_candidates, disputed_candidates, rejected_controls


def run_sprint2_ingestion(base_dir: pathlib.Path, fixed_ts: str = "2026-11-24T11:30:00Z") -> dict:
    storage = DPAStorageEngine(base_dir)
    ts_now = fixed_ts

    existing_paradoxes = storage.load_paradoxes()
    existing_sources = storage.load_sources()
    existing_rejected = storage.load_rejected()
    existing_p_ids = {p.paradox_id for p in existing_paradoxes}
    existing_r_ids = {r.candidate_id for r in existing_rejected}

    gate = IndependentValidationGate(existing_paradoxes, existing_sources)
    verified_cands, disputed_cands, rejected_cands = build_sprint2_candidates(ts_now)

    admitted_count = 0
    gate_failures = []

    for cand_record, cand_sources, rationale in verified_cands:
        if cand_record.paradox_id in existing_p_ids:
            continue
        admitted, errs = gate.evaluate_verified_candidate(cand_record, cand_sources, rationale)
        if admitted:
            admitted_count += 1
        else:
            gate_failures.append({"paradox_id": cand_record.paradox_id, "errors": errs})

    if gate_failures:
        raise RuntimeError(f"Independent Validation Gate rejected intended verified records: {gate_failures}")

    disputed_list = []
    for disp_rec, disp_rationale in disputed_cands:
        d_errs = gate.record_disputed_quarantine(disp_rec, disp_rationale)
        if d_errs:
            raise RuntimeError(f"Disputed record schema error: {d_errs}")
        disputed_list.append(disp_rec)

    combined_rejected = list(existing_rejected)
    for rej_rec, rej_dom in rejected_cands:
        gate.record_rejected_control(rej_rec, rej_dom)
        if rej_rec.candidate_id not in existing_r_ids:
            combined_rejected.append(rej_rec)

    # Persist all stores
    storage.save_paradoxes(gate.accepted_paradoxes)
    storage.save_sources(gate.accepted_sources)
    storage.save_disputed(disputed_list)
    storage.save_rejected(combined_rejected)

    # Write Independent Validation Gate Audit Log (without touching Sprint 1 receipt!)
    receipts_dir = base_dir / "05_VALIDATION" / "audit_receipts"
    receipts_dir.mkdir(parents=True, exist_ok=True)
    gate_log_payload = {
        "project_id": "DPA-001",
        "sprint": "Sprint 2 — Independent Validation Gate Log",
        "research_owner": "Nicole Bess",
        "timestamp": ts_now,
        "candidates_evaluated": len(gate.receipts),
        "admitted_verified_count": admitted_count,
        "quarantined_disputed_count": len(disputed_list),
        "rejected_fallacies_count": len(rejected_cands),
        "total_verified_corpus_size": len(gate.accepted_paradoxes),
        "gate_receipts": [r.to_dict() for r in gate.receipts],
    }
    gate_json = receipts_dir / "DPA_SPRINT_2_VALIDATION_GATE_LOG.json"
    with open(gate_json, "w", encoding="utf-8") as f:
        json.dump(gate_log_payload, f, indent=2, ensure_ascii=False)

    print(
        f"Sprint 2 Gate Complete: {len(gate.receipts)} candidates evaluated -> "
        f"{admitted_count} admitted (total verified corpus = {len(gate.accepted_paradoxes)}), "
        f"{len(disputed_list)} quarantined as Disputed, {len(rejected_cands)} rejected as Controls."
    )
    return gate_log_payload


if __name__ == "__main__":
    base_path = pathlib.Path(__file__).resolve().parent.parent
    run_sprint2_ingestion(base_path)
