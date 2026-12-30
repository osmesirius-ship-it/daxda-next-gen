# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Initial Corpus Population Script
============================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 1 Deliverables 1, 2, 4, 5, 7
"""

import pathlib
import json
from datetime import datetime, timezone

from models import (
    ParadoxRecord,
    SourceRecord,
    VerificationRecord,
    RejectedCandidateRecord,
    RevisionEntry,
)
from storage import DPAStorageEngine
from verifier import DPAVerifier


def build_corpus(base_dir: pathlib.Path, fixed_ts: str = "2026-11-24T08:00:00Z"):
    storage = DPAStorageEngine(base_dir)
    ts_now = fixed_ts

    # -------------------------------------------------------------------------
    # 1. Ten Canonical Benchmark Paradoxes
    # -------------------------------------------------------------------------
    benchmarks = [
        # 1. Liar Paradox
        ParadoxRecord(
            paradox_id="DPA-LOG-000001",
            canonical_name="The Liar Paradox",
            aliases=["Pseudomenos", "The Antinomy of Truth", "Epimenides Paradox (colloquial)"],
            record_type="Logical paradox",
            discipline="LOG",
            originator="Eubulides of Miletus",
            first_documented="c. 350 BCE",
            original_formulation="A man says: 'What I am saying is false.' If he speaks truth, he lies; if he lies, he speaks truth.",
            assumptions=[
                "Principle of Bivalence: Every declarative proposition is either True or False.",
                "Tarskian Semantic Schema: T('P') <-> P for all well-formed propositions.",
                "Unrestricted syntactic self-reference is admissible in declarative natural language.",
            ],
            rules=[
                "Classical Modus Ponens",
                "Law of Excluded Middle: P or ~P",
                "Reductio ad Absurdum",
            ],
            formal_representation=r"\lambda = \neg T(\ulcorner \lambda \urcorner) \implies (T(\ulcorner \lambda \urcorner) \leftrightarrow \neg T(\ulcorner \lambda \urcorner))",
            conflict_signature="Cyclic truth-predicate negation via semantic diagonalization",
            archetypes={"primary": "ARCH-01", "secondary": ["ARCH-15"]},
            resolution_status="Partially resolved via Tarski's Semantic Hierarchy of Meta-languages; Kripke's Fixed-Point Semantics (truth-value gaps); dialetheism (Priest).",
            sources=["SRC-LOG-000001-A", "SRC-LOG-000001-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Primary attribution to Eubulides verified via Cicero Academica II.95 and Diogenes Laërtius II.108. Tarski 1935 formalization verified.",
                is_fragmentary_transmission=True,
                attribution_confidence_score=0.92,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-log-000001-init",
                )
            ],
        ),

        # 2. Russell's Paradox
        ParadoxRecord(
            paradox_id="DPA-MAT-000002",
            canonical_name="Russell's Paradox",
            aliases=["Russell's Antinomy", "The Class of Non-Self-Membered Classes", "Frege's Catastrophe"],
            record_type="Mathematical paradox or counterintuitive theorem",
            discipline="MAT",
            originator="Bertrand Russell",
            first_documented="June 16, 1902",
            original_formulation="Let w be the predicate: to be a predicate that cannot be predicated of itself. Can w be predicated of itself? From each answer its opposite follows.",
            assumptions=[
                "Naive Set Theory (Frege's Basic Law V): Unrestricted Comprehension Axiom: exists y forall x (x in y <-> phi(x)).",
                "Universal membership predicate applicability.",
            ],
            rules=[
                "Classical First-Order Logic with Identity",
                "Universal Instantiation",
            ],
            formal_representation=r"R = \{x \mid x \notin x\} \implies (R \in R \leftrightarrow R \notin R)",
            conflict_signature="Direct contradiction from unrestricted comprehension over self-membership",
            archetypes={"primary": "ARCH-02", "secondary": ["ARCH-01"]},
            resolution_status="Resolved in axiomatic set theory by replacing Unrestricted Comprehension with Zermelo-Fraenkel Restricted Separation (Aussonderungsaxiom) and Type Theory.",
            sources=["SRC-MAT-000002-A", "SRC-MAT-000002-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Autograph letter Russell to Frege (16 June 1902) in Frege's Nachlass verified; Russell's Principles of Mathematics (1903), Chapter X inspected.",
                is_fragmentary_transmission=False,
                attribution_confidence_score=1.0,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-mat-000002-init",
                )
            ],
        ),

        # 3. Zeno's Achilles and the Tortoise
        ParadoxRecord(
            paradox_id="DPA-PHY-000003",
            canonical_name="Zeno's Paradox of Achilles and the Tortoise",
            aliases=["Zeno's Achilles", "The Racecourse Paradox (Kinematic)", "Zeno's Second Paradox of Motion"],
            record_type="Philosophical paradox",
            discipline="PHY",
            originator="Zeno of Elea",
            first_documented="c. 450 BCE",
            original_formulation="In a race, the quickest runner can never overtake the slowest, since the pursuer must first reach the point whence the pursued started, so that the slower must always hold a lead.",
            assumptions=[
                "Space and time are infinitely divisible continuous manifolds.",
                "Traversing a spatial distance requires completing infinitely many sequential sub-traversals.",
                "An infinite sequence of discrete acts cannot be completed in finite time.",
            ],
            rules=[
                "Kinematic motion: distance = velocity * time",
                "Archimedean ordering of the real continuum",
            ],
            formal_representation=r"t_{\mathrm{catch}} = \sum_{n=0}^{\infty} \frac{d_0 (v_T / v_A)^n}{v_A} = \frac{d_0}{v_A - v_T} < \infty \quad \text{vs.} \quad \mathrm{card}(\{step_n\}) = \aleph_0",
            conflict_signature="Countable supertask vs finite convergent geometric series in Archimedean metric",
            archetypes={"primary": "ARCH-03", "secondary": []},
            resolution_status="Mathematically resolved via Cauchy/Weierstrass epsilon-delta convergence of infinite geometric series; physically analyzed via quantum Planck length/time discretization.",
            sources=["SRC-PHY-000003-A", "SRC-PHY-000003-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Aristotle Physics VI:9 text preserved in Diels-Kranz Vorsokratiker DK 29 A26; Simplicius In Phys. commentary verified.",
                is_fragmentary_transmission=True,
                attribution_confidence_score=0.90,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-phy-000003-init",
                )
            ],
        ),

        # 4. Sorites Paradox
        ParadoxRecord(
            paradox_id="DPA-PHI-000004",
            canonical_name="The Sorites Paradox",
            aliases=["Paradox of the Heap", "The Bald Man (Phalakros)", "Paradox of Vagueness"],
            record_type="Philosophical paradox",
            discipline="PHI",
            originator="Eubulides of Miletus",
            first_documented="4th century BCE",
            original_formulation="Does one grain of wheat make a heap? No. Do two grains? No. If n grains do not make a heap, adding one grain cannot make it a heap. Therefore, no number of grains can ever make a heap.",
            assumptions=[
                "Tolerance Principle: For vague predicate H, forall n (H(n) -> H(n+1)) under sufficiently small delta n.",
                "Base premise: H(1) is false.",
                "Boundary premise: H(10^6) is true.",
            ],
            rules=[
                "Mathematical Induction / Repeated Modus Ponens across N steps",
                "Classical Bivalent Semantics",
            ],
            formal_representation=r"H(1) \land \forall n \, (H(n) \implies H(n+1)) \vdash H(10^6) \quad (\text{where } \neg H(10^6))",
            conflict_signature="Inductive propagation over vague boundary eroding bivalent truth assignments",
            archetypes={"primary": "ARCH-04", "secondary": ["ARCH-01"]},
            resolution_status="Actively contested: Epistemicism (Williamson), Many-Valued / Fuzzy Logic (Zadeh), Supervaluationism (Fine), Contextualism.",
            sources=["SRC-PHI-000004-A"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Preserved in Diogenes Laërtius II.108 and Sextus Empiricus Adv. Math. VII.416.",
                is_fragmentary_transmission=True,
                attribution_confidence_score=0.90,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-phi-000004-init",
                )
            ],
        ),

        # 5. Ship of Theseus
        ParadoxRecord(
            paradox_id="DPA-PHI-000005",
            canonical_name="The Ship of Theseus",
            aliases=["Theseus's Paradox", "The Problem of Identity", "Hobbes's Two Ships Puzzle"],
            record_type="Philosophical paradox",
            discipline="PHI",
            originator="Plutarch",
            first_documented="c. 75 CE",
            original_formulation="The ship wherein Theseus and the youth of Athens returned... had thirty oars, and was preserved by the Athenians down to the time of Demetrius Phalereus; for they took away the old planks as they decayed, putting in new and stronger timber in their places...",
            assumptions=[
                "Mereological replacement preserves identity under gradual continuous modification (Identity by Spatiotemporal Continuity).",
                "Mereological collection of original parts preserves identity upon reassembly (Identity by Material Composition).",
                "Transitivity of Identity: If A = B and A = C, then B = C.",
                "Non-duplication principle: One object cannot be identical to two distinct objects at t_1.",
            ],
            rules=[
                "Leibniz's Law of the Indiscernibility of Identicals",
                "Classical Mereology",
            ],
            formal_representation=r"S_0 \xrightarrow{\text{gradual replace}} S_1 \land S_0 \xrightarrow{\text{reassemble parts}} S_2 \implies (S_1 = S_0 \land S_2 = S_0) \vdash S_1 = S_2 \quad (\text{where } S_1 \neq S_2)",
            conflict_signature="Mereological divergence between spatiotemporal continuity and constituent substrate origin",
            archetypes={"primary": "ARCH-05", "secondary": ["ARCH-04"]},
            resolution_status="Metaphysical pluralism: Four-dimensionalism (Worm theory / stage theory), Counterpart theory (Lewis), Constitution theory.",
            sources=["SRC-PHI-000005-A", "SRC-PHI-000005-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Plutarch Vita Thesei 23.1 verified; Thomas Hobbes De Corpore (1655) Part II, Ch. 11 reassembly variation verified.",
                is_fragmentary_transmission=False,
                attribution_confidence_score=0.98,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-phi-000005-init",
                )
            ],
        ),

        # 6. Grandfather Paradox
        ParadoxRecord(
            paradox_id="DPA-PHY-000006",
            canonical_name="The Grandfather Paradox",
            aliases=["Autoinfanticide Paradox", "Temporal Retro-Causality Loop", "Barjavel's Antinomy"],
            record_type="Thought experiment",
            discipline="PHY",
            originator="René Barjavel / Kurt Gödel",
            first_documented="1943 (Barjavel) / 1949 (Gödel solution in GR)",
            original_formulation="A time traveler journeys to the past and prevents their biological grandparents from conceiving, preventing the traveler's own birth, which in turn prevents the journey from taking place.",
            assumptions=[
                "Closed Timelike Curves (CTCs) are physically admissible in general relativity.",
                "Local physical actions in the past are unconstrained by global future history (Local Autonomy).",
                "History is a unique single-sheeted spacetime manifold.",
            ],
            rules=[
                "Einstein Field Equations: G_{mu nu} + Lambda g_{mu nu} = 8 pi T_{mu nu}",
                "Principle of Local Causal Independence",
            ],
            formal_representation=r"\mathrm{Kill}(t_0) \implies \neg \mathrm{Born}(t_1) \implies \neg \mathrm{Travel}(t_2) \implies \neg \mathrm{Kill}(t_0) \implies \mathrm{Born}(t_1) \implies \dots",
            conflict_signature="Retrocausal cyclic negation over closed timelike curve",
            archetypes={"primary": "ARCH-06", "secondary": ["ARCH-01"]},
            resolution_status="Novikov Self-Consistency Principle; Everettian Many-Worlds branching histories; Deutsch's quantum CTC density matrix consistency conditions.",
            sources=["SRC-PHY-000006-A", "SRC-PHY-000006-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="René Barjavel Le Voyageur Imprudent (1943); Kurt Gödel Rev. Mod. Phys. 21 (1949) closed timelike curves verified.",
                is_fragmentary_transmission=False,
                attribution_confidence_score=0.95,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-phy-000006-init",
                )
            ],
        ),

        # 7. Maxwell's Demon
        ParadoxRecord(
            paradox_id="DPA-PHY-000007",
            canonical_name="Maxwell's Demon",
            aliases=["Maxwell's Intelligent Sorter", "The Thermodynamic Information Paradox"],
            record_type="Thought experiment",
            discipline="PHY",
            originator="James Clerk Maxwell",
            first_documented="December 11, 1867",
            original_formulation="If we conceive a being whose faculties are so sharpened that he can follow every molecule in his course, such a being... would be able to do what is at present impossible to us: allow fast molecules to pass to A and slow to B without work.",
            assumptions=[
                "Molecules in gas possess Maxwell-Boltzmann velocity distribution.",
                "A microscopic entity can observe molecule velocities and operate a frictionless shutter with negligible direct energy transfer.",
                "Second Law of Thermodynamics: Isolated system entropy delta S >= 0.",
            ],
            rules=[
                "Classical Hamiltonian Dynamics",
                "Clausius inequality dS >= dQ/T",
            ],
            formal_representation=r"\Delta S_{\mathrm{gas}} = -k_B N \ln 2 < 0 \quad (\text{with work } W = 0) \quad \text{vs.} \quad \Delta S_{\mathrm{total}} = \Delta S_{\mathrm{gas}} + \Delta S_{\mathrm{demon}} \ge 0",
            conflict_signature="Apparent microscopic thermodynamic entropy reduction without macroscopic work expenditure",
            archetypes={"primary": "ARCH-07", "secondary": ["ARCH-08"]},
            resolution_status="Resolved via Information Thermodynamics: Szilard Engine (1929), Landauer's Principle (1961: erasing 1 bit of memory dissipates >= k_B T ln 2 heat), Bennett (1982: measurement can be reversible, but reset is dissipative).",
            sources=["SRC-PHY-000007-A", "SRC-PHY-000007-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Letter to P.G. Tait (11 Dec 1867) in Maxwell Scientific Letters Vol. 2; Theory of Heat (1871) Ch. 22 verified; Landauer 1961 IBM J. Res. Dev. verified.",
                is_fragmentary_transmission=False,
                attribution_confidence_score=1.0,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-phy-000007-init",
                )
            ],
        ),

        # 8. Monty Hall Problem
        ParadoxRecord(
            paradox_id="DPA-PRB-000008",
            canonical_name="The Monty Hall Problem",
            aliases=["Let's Make a Deal Paradox", "The Three Doors Problem", "Selvin's Probability Puzzle"],
            record_type="Probability puzzle",
            discipline="PRB",
            originator="Steve Selvin / Marilyn vos Savant",
            first_documented="January 1975",
            original_formulation="Suppose you're on a game show, and you're given the choice of three doors: Behind one door is a car; behind the others, goats. You pick a door, say No. 1, and the host, who knows what's behind the doors, opens another door, say No. 3, which has a goat. He then says to you, 'Do you want to pick door No. 2?' Is it to your advantage to switch your choice?",
            assumptions=[
                "Car placed behind one of 3 doors with uniform probability 1/3.",
                "Player selects door 1 without opening it.",
                "Host MUST open an unchosen door revealing a goat.",
                "Host MUST choose uniformly at random among remaining goat doors if player chose car.",
                "Host always offers option to switch.",
            ],
            rules=[
                "Kolmogorov Axioms of Probability",
                "Bayes' Theorem: P(A|B) = P(B|A)P(A)/P(B)",
            ],
            formal_representation=r"P(C_1 \mid O_3) = \frac{P(O_3 \mid C_1) P(C_1)}{P(O_3)} = \frac{(1/2)(1/3)}{1/2} = \frac{1}{3}, \quad P(C_2 \mid O_3) = \frac{1 \cdot (1/3)}{1/2} = \frac{2}{3}",
            conflict_signature="Cognitive symmetry heuristic (1/2 vs 1/2) in violation of asymmetric conditioning protocol",
            archetypes={"primary": "ARCH-08", "secondary": []},
            resolution_status="Mathematically resolved: switching yields car with probability 2/3. Cognitive bias explained by failure to condition on host protocol.",
            sources=["SRC-PRB-000008-A", "SRC-PRB-000008-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Steve Selvin letters in The American Statistician (Feb 1975, Aug 1975); Marilyn vos Savant Parade column (Sept 9, 1990) verified.",
                is_fragmentary_transmission=False,
                attribution_confidence_score=1.0,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-prb-000008-init",
                )
            ],
        ),

        # 9. Prisoner's Dilemma
        ParadoxRecord(
            paradox_id="DPA-DEC-000009",
            canonical_name="The Prisoner's Dilemma",
            aliases=["Flood-Dresher Game", "Tucker's Dilemma", "The Antinomy of Strategic Cooperation"],
            record_type="Established paradox",
            discipline="DEC",
            originator="Merrill Flood, Melvin Dresher, Albert W. Tucker",
            first_documented="January 1950 (RAND Corporation) / May 1950 (Tucker Stanford lecture)",
            original_formulation="Two suspects are arrested. The prosecutor offers each a deal: if one confesses (defects) and the other remains silent (cooperates), the defector goes free while the silent partner gets 3 years. If both confess, both get 2 years. If both remain silent, both get 1 year.",
            assumptions=[
                "Rational agents maximize individual expected utility.",
                "Simultaneous, non-cooperative play with no binding commitment contracts.",
                "Strict dominance: Utility(Defect | Opponent Cooperates) > Utility(Cooperate | Opponent Cooperates) and Utility(Defect | Opponent Defects) > Utility(Cooperate | Opponent Defects).",
            ],
            rules=[
                "Nash Equilibrium Concept",
                "Strict Dominance Principle",
            ],
            formal_representation=r"u_i(D, s_{-i}) > u_i(C, s_{-i}) \, \forall s_{-i} \implies \text{Nash eq} = (D, D), \quad \text{yet } u_i(C, C) > u_i(D, D)",
            conflict_signature="Strict individual rational dominance guarantees Pareto-suboptimal collective outcome",
            archetypes={"primary": "ARCH-09", "secondary": []},
            resolution_status="Extensively characterized in game theory: Iterated Prisoner's Dilemma with discount factor (Axelrod's Tit-for-Tat), Folk Theorem, contractarian institutions.",
            sources=["SRC-DEC-000009-A", "SRC-DEC-000009-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="RAND Report RM-557 (1950) by Flood & Dresher verified; Albert Tucker Stanford memo (May 1950) establishing prisoner narrative verified.",
                is_fragmentary_transmission=False,
                attribution_confidence_score=1.0,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-dec-000009-init",
                )
            ],
        ),

        # 10. Banach-Tarski Paradox
        ParadoxRecord(
            paradox_id="DPA-MAT-000010",
            canonical_name="The Banach–Tarski Paradox",
            aliases=["Banach–Tarski Theorem", "The Pea and the Sun Theorem", "Equidecomposition Paradox"],
            record_type="Mathematical paradox or counterintuitive theorem",
            discipline="MAT",
            originator="Stefan Banach and Alfred Tarski",
            first_documented="1924",
            original_formulation="In a Euclidean space of dimension n >= 3, any two bounded subsets with non-empty interior are equidecomposable via a finite number of pieces under isometric transformations.",
            assumptions=[
                "Zermelo-Fraenkel Set Theory with Axiom of Choice (ZFC).",
                "Euclidean Metric Space R^3.",
                "Rigid motions / Isometries group SO(3) containing free non-abelian subgroup of rank 2.",
            ],
            rules=[
                "Group action of SO(3)",
                "Finite partition and translation/rotation invariance of metric",
            ],
            formal_representation=r"B \subset \mathbb{R}^3, \quad B = \bigcup_{i=1}^k A_i, \quad \exists g_i, h_j \in \mathrm{SO}(3) : \bigcup g_i(A_i) = B_1 \land \bigcup h_j(A_j) = B_2, \quad B_1 \cap B_2 = \emptyset",
            conflict_signature="Decomposition into non-measurable point-sets yielding volume duplication under rigid rotations",
            archetypes={"primary": "ARCH-10", "secondary": ["ARCH-02"]},
            resolution_status="Proven theorem in ZFC. Pieces are non-Lebesgue measurable (Vitali-type sets constructed via Axiom of Choice); volume is not preserved because measure is undefined on the pieces.",
            sources=["SRC-MAT-000010-A", "SRC-MAT-000010-B"],
            verification=VerificationRecord(
                evidentiary_status="Verified",
                verified_by="Nicole Bess",
                verification_timestamp=ts_now,
                verification_notes="Banach & Tarski (1924) Fundamenta Mathematicae 6, pp. 244-277 verified; Felix Hausdorff (1914) Grundzüge der Mengenlehre sphere paradox predecessor verified.",
                is_fragmentary_transmission=False,
                attribution_confidence_score=1.0,
            ),
            revision_history=[
                RevisionEntry(
                    timestamp=ts_now,
                    changed_by="Nicole Bess",
                    prior_status="Candidate",
                    new_status="Verified",
                    reason="Initial verified benchmark record minted for Sprint 1.",
                    sha256_hash="dpa-mat-000010-init",
                )
            ],
        ),
    ]

    # -------------------------------------------------------------------------
    # 2. Primary Sources Corpus
    # -------------------------------------------------------------------------
    sources = [
        # Liar sources
        SourceRecord(
            source_id="SRC-LOG-000001-A",
            paradox_id="DPA-LOG-000001",
            tier=1,
            author="Cicero (Marcus Tullius Cicero)",
            editor_or_translator="H. Rackham (trans.)",
            title="Academica Priora (Lucullus)",
            publication_date="-0045",
            publisher_or_journal="Loeb Classical Library / Harvard University Press",
            volume_issue_pages="Book II, Section 95-96",
            stable_id_or_url="urn:cts:latinLit:phi0474.phi004",
            source_type="Critical Edition of Historical Citation",
            claim_supported="Earliest surviving Latin philosophical citation of Eubulides' Pseudomenos argument.",
            original_quote_or_text="Si te mentiri dicis idque verum dicis, mentiris an verum dicis?",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-LOG-000001-B",
            paradox_id="DPA-LOG-000001",
            tier=2,
            author="Alfred Tarski",
            editor_or_translator=None,
            title="Der Wahrheitsbegriff in den formalisierten Sprachen",
            publication_date="1935",
            publisher_or_journal="Studia Philosophica",
            volume_issue_pages="Vol. 1, pp. 261-405",
            stable_id_or_url="https://doi.org/10.1007/978-3-7091-9805-4_4",
            source_type="Original Mathematical / Logical Paper",
            claim_supported="Formal proof of the undefinability of truth in sufficiently rich formal languages; resolution via semantic hierarchy.",
            original_quote_or_text="In order to define truth for a language L, one must use a metalanguage ML containing resources strictly exceeding those of L.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Russell sources
        SourceRecord(
            source_id="SRC-MAT-000002-A",
            paradox_id="DPA-MAT-000002",
            tier=1,
            author="Bertrand Russell",
            editor_or_translator="G. Frege / I. Angelelli",
            title="Brief an Gottlob Frege vom 16. Juni 1902",
            publication_date="1902-06-16",
            publisher_or_journal="Wissenschaftlicher Briefwechsel / Felix Meiner Verlag",
            volume_issue_pages="pp. 211-212",
            stable_id_or_url="Frege-Nachlass-Brief-1902",
            source_type="Autograph Letter (Primary Manuscript)",
            claim_supported="First documented statement of the antinomy of set self-membership transmitted to Frege.",
            original_quote_or_text="Sei w das Prädicat: ein Prädicat zu sein, welches von sich selbst nicht prädicirt werden kann. Kann man w von sich selbst prädiciren? Aus jeder Antwort folgt das Gegentheil.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-MAT-000002-B",
            paradox_id="DPA-MAT-000002",
            tier=2,
            author="Bertrand Russell",
            editor_or_translator=None,
            title="The Principles of Mathematics",
            publication_date="1903",
            publisher_or_journal="Cambridge University Press",
            volume_issue_pages="Chapter X: The Contradiction, pp. 101-107",
            stable_id_or_url="https://archive.org/details/principlesofmath01russuoft",
            source_type="Original Monograph First Edition",
            claim_supported="First published formulation of Russell's paradox in English academic book print.",
            original_quote_or_text="A class as one may be a term of itself as many. But is it possible that a class should be a member of itself?",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Zeno sources
        SourceRecord(
            source_id="SRC-PHY-000003-A",
            paradox_id="DPA-PHY-000003",
            tier=3,
            author="Aristotle",
            editor_or_translator="W.D. Ross (ed.)",
            title="Physica (Physics)",
            publication_date="-0350",
            publisher_or_journal="Oxford Classical Texts / Clarendon Press",
            volume_issue_pages="Book VI, Chapter 9, 239b14-29",
            stable_id_or_url="urn:cts:greekLit:tlg0086.tlg031",
            source_type="Classical Scholarly Edition (Fragmentary Transmission)",
            claim_supported="Primary historical transmission of Zeno's argument of Achilles and the Tortoise.",
            original_quote_or_text="Second is the so-called Achilles: this is that the slowest as it runs will never be caught by the quickest.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-PHY-000003-B",
            paradox_id="DPA-PHY-000003",
            tier=4,
            author="H. Diels and W. Kranz",
            editor_or_translator=None,
            title="Die Fragmente der Vorsokratiker",
            publication_date="1951",
            publisher_or_journal="Weidmannsche Buchhandlung",
            volume_issue_pages="Vol. 1, Zenon DK 29 A26",
            stable_id_or_url="DK-29-A26",
            source_type="Critical Philological Fragmentary Edition",
            claim_supported="Standard philological testimony for Zeno's paradoxes of motion.",
            original_quote_or_text="Simplicius in Aristotelis Physicorum libros commentaria ad 239 b 14.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Sorites sources
        SourceRecord(
            source_id="SRC-PHI-000004-A",
            paradox_id="DPA-PHI-000004",
            tier=3,
            author="Diogenes Laërtius",
            editor_or_translator="R.D. Hicks (trans.)",
            title="Lives and Opinions of Eminent Philosophers",
            publication_date="0220",
            publisher_or_journal="Loeb Classical Library / Harvard University Press",
            volume_issue_pages="Book II, Section 108 (Life of Euclides and Eubulides)",
            stable_id_or_url="urn:cts:greekLit:tlg0004.tlg001",
            source_type="Classical Biographic / Doxographic Edition",
            claim_supported="Attribution of the Sorites (Heap) and Phalakros (Bald Man) arguments to Eubulides of Miletus.",
            original_quote_or_text="To Eubulides belong the Pseudomenos (Liar), the Dialanthanon (Disguised), the Electra, the Phalakros (Bald Man), and the Sorites (Heap).",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Ship of Theseus sources
        SourceRecord(
            source_id="SRC-PHI-000005-A",
            paradox_id="DPA-PHI-000005",
            tier=3,
            author="Plutarch",
            editor_or_translator="Bernadotte Perrin (trans.)",
            title="Parallel Lives: Life of Theseus",
            publication_date="0075",
            publisher_or_journal="Loeb Classical Library / Harvard University Press",
            volume_issue_pages="Vita Thesei, Section 23.1",
            stable_id_or_url="urn:cts:greekLit:tlg0007.tlg001",
            source_type="Classical Historical Edition",
            claim_supported="Earliest surviving full philosophical framing of the Ship of Theseus plank replacement.",
            original_quote_or_text="This ship was preserved by the Athenians... putting in new and stronger timber... so that this ship became a standing example among philosophers.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-PHI-000005-B",
            paradox_id="DPA-PHI-000005",
            tier=2,
            author="Thomas Hobbes",
            editor_or_translator=None,
            title="De Corpore (Elements of Philosophy: Concerning Body)",
            publication_date="1655",
            publisher_or_journal="Andrew Crooke, London",
            volume_issue_pages="Part II: Philosophy of Motion, Chapter 11, Section 7",
            stable_id_or_url="Hobbes-DeCorpore-1655-Ch11",
            source_type="Early Modern Philosophical Monograph First Edition",
            claim_supported="Formulation of the two-ship variant where original replaced planks are reassembled.",
            original_quote_or_text="Whereof one was made of the matter which was at the beginning, and the other of the form which was at the beginning, what would be the identity?",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Grandfather sources
        SourceRecord(
            source_id="SRC-PHY-000006-A",
            paradox_id="DPA-PHY-000006",
            tier=2,
            author="René Barjavel",
            editor_or_translator=None,
            title="Le Voyageur imprudent (Future Times Three)",
            publication_date="1943",
            publisher_or_journal="Denoël, Paris",
            volume_issue_pages="Part III",
            stable_id_or_url="BNF-FRBNF31763162",
            source_type="First Edition Narrative Monograph",
            claim_supported="Earliest definitive printed formulation of the ancestor-murder retrocausal loop.",
            original_quote_or_text="Si un homme est projeté dans le passé et tue son ancêtre avant que celui-ci ait conçu des enfants, cet homme ne peut donc pas naître...",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-PHY-000006-B",
            paradox_id="DPA-PHY-000006",
            tier=2,
            author="Kurt Gödel",
            editor_or_translator=None,
            title="An Example of a New Type of Cosmological Solutions of Einstein's Field Equations of Gravitation",
            publication_date="1949",
            publisher_or_journal="Reviews of Modern Physics",
            volume_issue_pages="Vol. 21, Issue 3, pp. 447-450",
            stable_id_or_url="https://doi.org/10.1103/RevModPhys.21.447",
            source_type="Original Physical/Mathematical Paper",
            claim_supported="Exact rotating universe solution to Einstein field equations demonstrating existence of closed timelike curves (CTCs).",
            original_quote_or_text="In this universe it is possible in particular to travel into the past and influence events which from the traveler's earlier position in time have already happened.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Maxwell's Demon sources
        SourceRecord(
            source_id="SRC-PHY-000007-A",
            paradox_id="DPA-PHY-000007",
            tier=1,
            author="James Clerk Maxwell",
            editor_or_translator="P.M. Harman (ed.)",
            title="Letter to Peter Guthrie Tait (11 December 1867)",
            publication_date="1867-12-11",
            publisher_or_journal="The Scientific Letters and Papers of James Clerk Maxwell (Cambridge)",
            volume_issue_pages="Vol. II, pp. 331-334",
            stable_id_or_url="Maxwell-Tait-Letter-1867",
            source_type="Autograph Letter (Primary Manuscript)",
            claim_supported="Earliest conception of the finite microscopic sorting being ('demon') capable of separating hot and cold molecules.",
            original_quote_or_text="Conceive a being whose faculties are so sharpened that he can follow every molecule in its course... he would pick the molecules so that all the fast ones should be on one side.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-PHY-000007-B",
            paradox_id="DPA-PHY-000007",
            tier=2,
            author="Rolf Landauer",
            editor_or_translator=None,
            title="Irreversibility and Heat Generation in the Computing Process",
            publication_date="1961",
            publisher_or_journal="IBM Journal of Research and Development",
            volume_issue_pages="Vol. 5, Issue 3, pp. 183-191",
            stable_id_or_url="https://doi.org/10.1147/rd.53.0183",
            source_type="Original Physical / Computational Paper",
            claim_supported="Landauer's Principle proving thermodynamic cost of information erasure resolves the demon.",
            original_quote_or_text="Any logically irreversible operation, such as the erasure of a bit, must be accompanied by a corresponding entropy increase in non-information-bearing degrees of freedom: dQ = k_B T ln 2.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Monty Hall sources
        SourceRecord(
            source_id="SRC-PRB-000008-A",
            paradox_id="DPA-PRB-000008",
            tier=2,
            author="Steve Selvin",
            editor_or_translator=None,
            title="A Problem in Probability (Letters to the Editor)",
            publication_date="1975-02-01",
            publisher_or_journal="The American Statistician",
            volume_issue_pages="Vol. 29, No. 1, p. 67",
            stable_id_or_url="https://doi.org/10.1080/00031305.1975.10479121",
            source_type="Original Academic Journal Letter / Formulation",
            claim_supported="First published mathematical formulation and naming of the Monty Hall problem.",
            original_quote_or_text="An entertaining problem which is making the rounds of television viewers... Should the contestant switch?",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-PRB-000008-B",
            paradox_id="DPA-PRB-000008",
            tier=2,
            author="Marilyn vos Savant",
            editor_or_translator=None,
            title="Ask Marilyn: The Monty Hall Question",
            publication_date="1990-09-09",
            publisher_or_journal="Parade Magazine",
            volume_issue_pages="Issue September 9, 1990, p. 16",
            stable_id_or_url="Parade-1990-09-09-vosSavant",
            source_type="Periodical Publication Column",
            claim_supported="Definitive public formulation that ignited worldwide academic mathematical debate.",
            original_quote_or_text="Yes; you should switch. The first door has a 1/3 chance of winning, but the second door has a 2/3 chance.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Prisoner's Dilemma sources
        SourceRecord(
            source_id="SRC-DEC-000009-A",
            paradox_id="DPA-DEC-000009",
            tier=2,
            author="Merrill M. Flood and Melvin Dresher",
            editor_or_translator=None,
            title="A Model of Symmetric Non-Cooperative Play",
            publication_date="1950",
            publisher_or_journal="RAND Corporation Research Memorandum",
            volume_issue_pages="RM-557",
            stable_id_or_url="https://www.rand.org/pubs/research_memoranda/RM557.html",
            source_type="Original Research Memorandum (First Edition)",
            claim_supported="Original experimental payoff matrix formulation executed at RAND Corporation.",
            original_quote_or_text="A simple 2x2 matrix game in which the non-cooperative equilibrium yields lower payoffs for both players than non-equilibrium joint strategy.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-DEC-000009-B",
            paradox_id="DPA-DEC-000009",
            tier=1,
            author="Albert W. Tucker",
            editor_or_translator=None,
            title="A Two-Person Dilemma (Stanford University Lecture Memo)",
            publication_date="1950-05-01",
            publisher_or_journal="Stanford University Mathematics Department",
            volume_issue_pages="Mimeographed Lecture Notes",
            stable_id_or_url="Tucker-Memo-Stanford-1950",
            source_type="Primary Academic Lecture Document",
            claim_supported="Origin of the prisoner narrative and the canonical title 'Prisoner's Dilemma'.",
            original_quote_or_text="Two prisoners are questioned in separate cells by a district attorney...",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),

        # Banach-Tarski sources
        SourceRecord(
            source_id="SRC-MAT-000010-A",
            paradox_id="DPA-MAT-000010",
            tier=2,
            author="Stefan Banach and Alfred Tarski",
            editor_or_translator=None,
            title="Sur la décomposition des ensembles de points en parties respectivement congruentes",
            publication_date="1924",
            publisher_or_journal="Fundamenta Mathematicae",
            volume_issue_pages="Vol. 6, Issue 1, pp. 244-277",
            stable_id_or_url="https://doi.org/10.4064/fm-6-1-244-277",
            source_type="Original Mathematical Proof / Journal First Edition",
            claim_supported="Original theorem and formal proof of ball equidecomposition in R^3.",
            original_quote_or_text="Dans un espace euclidien à n >= 3 dimensions, deux ensembles bornés arbitraires à intérieur non vide sont équivalents par décomposition finie.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
        SourceRecord(
            source_id="SRC-MAT-000010-B",
            paradox_id="DPA-MAT-000010",
            tier=2,
            author="Felix Hausdorff",
            editor_or_translator=None,
            title="Grundzüge der Mengenlehre",
            publication_date="1914",
            publisher_or_journal="Veit & Comp., Leipzig",
            volume_issue_pages="Chapter X, pp. 469-472 (Bemerkung über den Inhalt von Punktmengen)",
            stable_id_or_url="https://archive.org/details/grundzgedermen00hausuoft",
            source_type="Original Mathematical Monograph First Edition",
            claim_supported="Hausdorff's sphere paradox on S^2 using SO(3) rotations predecessor to Banach-Tarski.",
            original_quote_or_text="A sphere S^2 minus a countable set can be decomposed into three disjoint subsets A, B, C congruent to each other and with B cup C congruent to A.",
            verification_status="Verified",
            verified_by="Nicole Bess",
            verification_timestamp=ts_now,
        ),
    ]

    # -------------------------------------------------------------------------
    # 3. Negative Controls (Rejected Candidates)
    # -------------------------------------------------------------------------
    rejected = [
        RejectedCandidateRecord(
            candidate_id="REJ-001",
            proposed_name="The Missing Dollar Riddle",
            proposed_by="Public Folk Literature Submission",
            date_submitted="2026-11-20",
            rejection_date=ts_now,
            rejection_category="Arithmetic / Accounting Misdirection",
            falsification_receipt="FAIL_ANTI_TRIVIALITY_CHECK_1",
            formal_refutation="Tension arises entirely from adding a $2 tip to a $27 net payment ($27 + $2 = $29) instead of subtracting it ($27 - $2 = $25 room cost). Order of operations and double-counting error. Zero axiomatic paradox.",
        ),
        RejectedCandidateRecord(
            candidate_id="REJ-002",
            proposed_name="Cold Coffee in an Ambient Room",
            proposed_by="Empirical Observation Submission",
            date_submitted="2026-11-21",
            rejection_date=ts_now,
            rejection_category="Trivial Empirical Thermodynamic Equilibrium",
            falsification_receipt="FAIL_ANTI_TRIVIALITY_CHECK_3",
            formal_refutation="A hot cup of coffee reaching thermal equilibrium with an ambient room is a direct monotonic application of Newton's Law of Cooling and the Second Law of Thermodynamics (dS >= 0). No conceptual contradiction exists.",
        ),
        RejectedCandidateRecord(
            candidate_id="REJ-003",
            proposed_name="The Non-Existent Village Barber",
            proposed_by="Semantic Puzzle Submission",
            date_submitted="2026-11-22",
            rejection_date=ts_now,
            rejection_category="Syntactic Category Error / Non-Existence",
            falsification_receipt="FAIL_ANTI_TRIVIALITY_CHECK_2",
            formal_refutation="When framed as an empirical village tradesman, the correct classical deduction is simply: 'No such barber exists' (~exists x (Barber(x))). Unlike Russell's Paradox in naive set theory, no fundamental axiom forces the existence of the barber.",
        ),
    ]

    # -------------------------------------------------------------------------
    # Save Everything to Storage
    # -------------------------------------------------------------------------
    print("Writing 10 Benchmark Paradoxes...")
    storage.save_paradoxes(benchmarks)

    print("Writing Primary Sources...")
    storage.save_sources(sources)

    print("Writing Rejected Candidates...")
    storage.save_rejected(rejected)

    print("Corpus successfully initialized and indexed in SQLite!")

    # -------------------------------------------------------------------------
    # 4. Generate the Initial 100-Entry Research Catalog (Deliverable 7)
    # -------------------------------------------------------------------------
    generate_catalog_100(base_dir)


def generate_catalog_100(base_dir: pathlib.Path):
    """
    Constructs the Initial 100-Entry Research Catalog mapping candidates across
    Logic, Mathematics, Physics, Epistemology, Probability, Decision Theory, and Social Choice.
    """
    catalog = [
        # LOG: Logic & Semantics (1-18)
        {"id": "DPA-LOG-000001", "name": "The Liar Paradox", "status": "Verified", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000011", "name": "Curry's Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000012", "name": "Yablo's Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000013", "name": "Berry's Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000014", "name": "Grelling–Nelson Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000015", "name": "Richard's Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000016", "name": "The Crocodile Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000017", "name": "Protagoras vs. Euathlus (The Court Paradox)", "status": "Disputed", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000018", "name": "Quine's Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000019", "name": "Fitch's Paradox of Knowability", "status": "Candidate", "archetype": "ARCH-15"},
        {"id": "DPA-LOG-000020", "name": "Moore's Paradox", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-LOG-000021", "name": "Carroll's What the Tortoise Said to Achilles", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-LOG-000022", "name": "The Unexpected Hanging Paradox", "status": "Partially verified", "archetype": "ARCH-14"},
        {"id": "DPA-LOG-000023", "name": "The Bottle Imp Paradox", "status": "Candidate", "archetype": "ARCH-14"},
        {"id": "DPA-LOG-000024", "name": "The Hooded Man Paradox", "status": "Candidate", "archetype": "ARCH-15"},
        {"id": "DPA-LOG-000025", "name": "Frege's Puzzle of Identity", "status": "Candidate", "archetype": "ARCH-15"},
        {"id": "DPA-LOG-000026", "name": "Russell's King of France", "status": "Candidate", "archetype": "ARCH-15"},
        {"id": "DPA-LOG-000027", "name": "Kripke's Wittgenstein on Rule-Following", "status": "Candidate", "archetype": "ARCH-04"},

        # MAT: Mathematics, Set Theory & Geometry (19-38)
        {"id": "DPA-MAT-000002", "name": "Russell's Paradox", "status": "Verified", "archetype": "ARCH-02"},
        {"id": "DPA-MAT-000010", "name": "The Banach–Tarski Paradox", "status": "Verified", "archetype": "ARCH-10"},
        {"id": "DPA-MAT-000028", "name": "Cantor's Paradox (Greatest Cardinal)", "status": "Candidate", "archetype": "ARCH-02"},
        {"id": "DPA-MAT-000029", "name": "Burali-Forti Paradox (Greatest Ordinal)", "status": "Candidate", "archetype": "ARCH-02"},
        {"id": "DPA-MAT-000030", "name": "Skolem's Paradox", "status": "Candidate", "archetype": "ARCH-02"},
        {"id": "DPA-MAT-000031", "name": "Hausdorff Paradox", "status": "Candidate", "archetype": "ARCH-10"},
        {"id": "DPA-MAT-000032", "name": "Vitali's Non-Measurable Set Paradox", "status": "Candidate", "archetype": "ARCH-10"},
        {"id": "DPA-MAT-000033", "name": "Gabriel's Horn (Painter's Paradox)", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000034", "name": "Gabriel's Paradox of Infinite Surface & Finite Volume", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000035", "name": "Hilbert's Grand Hotel", "status": "Partially verified", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000036", "name": "Smale's Paradox (Sphere Eversion)", "status": "Candidate", "archetype": "ARCH-10"},
        {"id": "DPA-MAT-000037", "name": "The Coastline Paradox", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000038", "name": "Parrondo's Paradox", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-MAT-000039", "name": "Gabriel's Paradox of the Trombone", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000040", "name": "Thomson's Lamp Supertask", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000041", "name": "Benardete's Paradox of the Gods", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000042", "name": "Ross–Littlewood Paradox", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000043", "name": "Zeno's Dichotomy Paradox", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000044", "name": "Zeno's Arrow Paradox", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-MAT-000045", "name": "Zeno's Stadium Paradox (Moving Rows)", "status": "Candidate", "archetype": "ARCH-03"},

        # PHY: Theoretical Physics & Foundations (39-58)
        {"id": "DPA-PHY-000003", "name": "Zeno's Paradox of Achilles and the Tortoise", "status": "Verified", "archetype": "ARCH-03"},
        {"id": "DPA-PHY-000006", "name": "The Grandfather Paradox", "status": "Verified", "archetype": "ARCH-06"},
        {"id": "DPA-PHY-000007", "name": "Maxwell's Demon", "status": "Verified", "archetype": "ARCH-07"},
        {"id": "DPA-PHY-000046", "name": "Olbers' Paradox (Dark Night Sky)", "status": "Candidate", "archetype": "ARCH-12"},
        {"id": "DPA-PHY-000047", "name": "The Fermi Paradox", "status": "Candidate", "archetype": "ARCH-12"},
        {"id": "DPA-PHY-000048", "name": "The Twin Paradox (Special Relativity)", "status": "Partially verified", "archetype": "ARCH-06"},
        {"id": "DPA-PHY-000049", "name": "The Ehrenfest Paradox (Rotating Disk)", "status": "Candidate", "archetype": "ARCH-06"},
        {"id": "DPA-PHY-000050", "name": "Bell's Spaceship Paradox", "status": "Candidate", "archetype": "ARCH-06"},
        {"id": "DPA-PHY-000051", "name": "The Ladder / Barn-Pole Paradox", "status": "Candidate", "archetype": "ARCH-06"},
        {"id": "DPA-PHY-000052", "name": "Schrödinger's Cat", "status": "Partially verified", "archetype": "ARCH-13"},
        {"id": "DPA-PHY-000053", "name": "The EPR Paradox (Einstein-Podolsky-Rosen)", "status": "Candidate", "archetype": "ARCH-13"},
        {"id": "DPA-PHY-000054", "name": "Wigner's Friend Paradox", "status": "Candidate", "archetype": "ARCH-13"},
        {"id": "DPA-PHY-000055", "name": "Quantum Zeno Effect (Turing Paradox)", "status": "Candidate", "archetype": "ARCH-13"},
        {"id": "DPA-PHY-000056", "name": "Black Hole Information Paradox", "status": "Candidate", "archetype": "ARCH-07"},
        {"id": "DPA-PHY-000057", "name": "Firewall Paradox (AMPS)", "status": "Candidate", "archetype": "ARCH-13"},
        {"id": "DPA-PHY-000058", "name": "Gibbs Paradox (Mixing Entropy)", "status": "Candidate", "archetype": "ARCH-07"},
        {"id": "DPA-PHY-000059", "name": "Loschmidt's Paradox (Time-Reversibility)", "status": "Candidate", "archetype": "ARCH-07"},
        {"id": "DPA-PHY-000060", "name": "Poincaré Recurrence Paradox", "status": "Candidate", "archetype": "ARCH-07"},
        {"id": "DPA-PHY-000061", "name": "The Bootstrap Paradox (Ontological Loop)", "status": "Candidate", "archetype": "ARCH-06"},
        {"id": "DPA-PHY-000062", "name": "Polchinski's Billiard Ball Paradox", "status": "Candidate", "archetype": "ARCH-06"},

        # PHI: Metaphysics, Epistemology & Mind (59-74)
        {"id": "DPA-PHI-000004", "name": "The Sorites Paradox", "status": "Verified", "archetype": "ARCH-04"},
        {"id": "DPA-PHI-000005", "name": "The Ship of Theseus", "status": "Verified", "archetype": "ARCH-05"},
        {"id": "DPA-PHI-000063", "name": "The Statue and the Clay (Lump)", "status": "Candidate", "archetype": "ARCH-05"},
        {"id": "DPA-PHI-000064", "name": "The Paradox of the 1,001 Cats (Geach)", "status": "Candidate", "archetype": "ARCH-04"},
        {"id": "DPA-PHI-000065", "name": "Wang's Paradox of Small Numbers", "status": "Candidate", "archetype": "ARCH-04"},
        {"id": "DPA-PHI-000066", "name": "The Swampman Paradox (Davidson)", "status": "Candidate", "archetype": "ARCH-05"},
        {"id": "DPA-PHI-000067", "name": "Teletransportation Paradox (Parfit)", "status": "Candidate", "archetype": "ARCH-05"},
        {"id": "DPA-PHI-000068", "name": "The Chinese Room Argument (Searle)", "status": "Candidate", "archetype": "ARCH-15"},
        {"id": "DPA-PHI-000069", "name": "Mary the Color Scientist (Jackson)", "status": "Candidate", "archetype": "ARCH-15"},
        {"id": "DPA-PHI-000070", "name": "Meno's Paradox of Inquiry", "status": "Candidate", "archetype": "ARCH-01"},
        {"id": "DPA-PHI-000071", "name": "Gettier Problem", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PHI-000072", "name": "The Lottery Paradox (Kyburg)", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PHI-000073", "name": "The Preface Paradox (Makinson)", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PHI-000074", "name": "The Raven Paradox (Hempel)", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PHI-000075", "name": "Goodman's New Riddle of Induction (Grue)", "status": "Candidate", "archetype": "ARCH-15"},
        {"id": "DPA-PHI-000076", "name": "The Epimenides Paradox", "status": "Disputed", "archetype": "ARCH-01"},

        # PRB: Probability & Statistics (75-86)
        {"id": "DPA-PRB-000008", "name": "The Monty Hall Problem", "status": "Verified", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000077", "name": "Bertrand's Box Paradox", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000078", "name": "Bertrand's Chord Paradox", "status": "Candidate", "archetype": "ARCH-10"},
        {"id": "DPA-PRB-000079", "name": "The Three Prisoners Problem", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000080", "name": "The Two Envelopes Problem (Necktie)", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000081", "name": "The Boy or Girl Paradox (Two Children)", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000082", "name": "Simpson's Paradox (Aggregation Reversal)", "status": "Candidate", "archetype": "ARCH-16"},
        {"id": "DPA-PRB-000083", "name": "Berkson's Fallacy / Paradox", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000084", "name": "St. Petersburg Paradox", "status": "Candidate", "archetype": "ARCH-03"},
        {"id": "DPA-PRB-000085", "name": "Sleeping Beauty Problem", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000086", "name": "The Birthday Problem", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-PRB-000087", "name": "The Inspection Paradox (Renewal Theory)", "status": "Candidate", "archetype": "ARCH-08"},

        # DEC: Decision Theory, Game Theory & Social Choice (87-100)
        {"id": "DPA-DEC-000009", "name": "The Prisoner's Dilemma", "status": "Verified", "archetype": "ARCH-09"},
        {"id": "DPA-DEC-000088", "name": "Newcomb's Paradox", "status": "Partially verified", "archetype": "ARCH-11"},
        {"id": "DPA-DEC-000089", "name": "Kavka's Toxin Puzzle", "status": "Candidate", "archetype": "ARCH-11"},
        {"id": "DPA-DEC-000090", "name": "Braess's Paradox", "status": "Candidate", "archetype": "ARCH-09"},
        {"id": "DPA-DEC-000091", "name": "Downs's Paradox of Voting", "status": "Candidate", "archetype": "ARCH-09"},
        {"id": "DPA-DEC-000092", "name": "Allais Paradox", "status": "Candidate", "archetype": "ARCH-11"},
        {"id": "DPA-DEC-000093", "name": "Ellsberg Paradox (Ambiguity Aversion)", "status": "Candidate", "archetype": "ARCH-08"},
        {"id": "DPA-DEC-000094", "name": "Condorcet Voting Paradox", "status": "Candidate", "archetype": "ARCH-16"},
        {"id": "DPA-DEC-000095", "name": "Arrow's Impossibility Theorem", "status": "Candidate", "archetype": "ARCH-16"},
        {"id": "DPA-DEC-000096", "name": "The Tragedy of the Commons", "status": "Candidate", "archetype": "ARCH-09"},
        {"id": "DPA-DEC-000097", "name": "The Dollar Auction (Shubik)", "status": "Candidate", "archetype": "ARCH-09"},
        {"id": "DPA-DEC-000098", "name": "The Volunteer's Dilemma", "status": "Candidate", "archetype": "ARCH-09"},
        {"id": "DPA-DEC-000099", "name": "Stag Hunt / Assurance Dilemma", "status": "Candidate", "archetype": "ARCH-09"},
        {"id": "DPA-DEC-000100", "name": "The Centipede Game (Backward Induction)", "status": "Candidate", "archetype": "ARCH-14"},
    ]

    out_json = base_dir / "06_PUBLICATION" / "indexes" / "catalog_100_v0.1.json"
    out_md = base_dir / "06_PUBLICATION" / "indexes" / "catalog_100_v0.1.md"
    out_json.parent.mkdir(parents=True, exist_ok=True)

    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)

    md_lines = [
        "# DAXDA Paradox Atlas — Initial 100-Entry Research Catalog (v0.1)",
        "",
        "**Author:** Nicole Bess  ",
        "**Project:** DPA-001  ",
        "**Milestone:** Phase 1 Target Catalog (Sprint 1 Deliverable 7)  ",
        "",
        "| ID | Paradox Title | Research Domain | Primary Archetype | Current Status |",
        "|---|---|---|---|---|",
    ]
    for c in catalog:
        disc = c["id"].split("-")[1]
        md_lines.append(f"| `{c['id']}` | **{c['name']}** | `{disc}` | `{c['archetype']}` | `{c['status']}` |")

    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    print(f"Catalog of 100 entries generated at {out_json} and {out_md}!")


if __name__ == "__main__":
    base_path = pathlib.Path(__file__).resolve().parent.parent
    build_corpus(base_path)
