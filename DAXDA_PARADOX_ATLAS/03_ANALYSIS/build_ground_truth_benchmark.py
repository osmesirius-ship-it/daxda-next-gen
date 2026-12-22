# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Ground-Truth Structural Equivalence Benchmark Builder
=================================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream C (100 Literature-Grounded Pairs: Positives & Hard Negatives)
"""

import json
import pathlib


INITIAL_35_IDS = {
    "DPA-LOG-000001", "DPA-MAT-000002", "DPA-PHY-000003", "DPA-PHI-000004", "DPA-PHI-000005",
    "DPA-PHY-000006", "DPA-PHY-000007", "DPA-PRB-000008", "DPA-DEC-000009", "DPA-MAT-000010",
    "DPA-LOG-000011", "DPA-LOG-000012", "DPA-LOG-000013", "DPA-LOG-000014", "DPA-LOG-000022",
    "DPA-MAT-000028", "DPA-MAT-000029", "DPA-MAT-000033", "DPA-MAT-000035", "DPA-PHY-000046",
    "DPA-PHY-000047", "DPA-PHY-000048", "DPA-PHY-000052", "DPA-PHY-000053", "DPA-PHY-000056",
    "DPA-PHI-000067", "DPA-PHI-000071", "DPA-PRB-000078", "DPA-PRB-000080", "DPA-PRB-000082",
    "DPA-DEC-000088", "DPA-DEC-000090", "DPA-DEC-000095", "DPA-DEC-000096", "DPA-DEC-000100",
}


def build_benchmark(base_dir: pathlib.Path):
    eq_dir = base_dir / "03_ANALYSIS" / "equivalence_tests"
    eq_dir.mkdir(parents=True, exist_ok=True)

    # 18 Independently Confirmed Positive Structural Equivalences
    positive_pairs = [
        # Monadic Truth / Satisfaction Diagonal Negation
        ("DPA-LOG-000001", "DPA-LOG-000018", "Quine (1962); Tarski (1935)", "Quine's quotation-normed sentence is a syntactic construction of the exact monadic bivalent Liar fixed point phi <-> ~T(code(phi))."),
        ("DPA-LOG-000001", "DPA-LOG-000014", "Ramsey (1926); Priest (1994)", "Liar truth-predicate diagonalization and Grelling–Nelson heterological satisfaction instantiate the identical semantic diagonal negation schema."),
        ("DPA-LOG-000014", "DPA-LOG-000018", "Quine (1962); Tarski (1935)", "Both instantiate bivalent semantic satisfaction diagonalization over quoted/named linguistic expressions."),

        # Cross-Domain Russell <-> Grelling-Nelson Fixed-Point Isomorphism (Tests cross-archetype boundary!)
        ("DPA-MAT-000002", "DPA-LOG-000014", "Grelling & Nelson (1908); Lawvere (1969)", "Grelling & Nelson explicitly formulated Het(w) <-> ~w(w) as the predicate-satisfaction isomorphism of Russell's x in R <-> x notin x."),

        # Countable Finite Definability Diagonalization
        ("DPA-LOG-000013", "DPA-LOG-000015", "Poincaré (1906); Ramsey (1926)", "Berry's least unnamable integer and Richard's diagonal definable real share finite-expression definability diagonalization."),
        ("DPA-LOG-000013", "DPA-MAT-000102", "Russell (1906); van Heijenoort (1967)", "Berry's least integer not namable in <19 syllables is the finite-arithmetic specialization of König's least non-finitely-definable well-ordered element."),
        ("DPA-LOG-000015", "DPA-MAT-000102", "Poincaré (1906); König (1905)", "Both diagonalize over the countability of finite linguistic definitions against an uncountable/well-ordered domain."),

        # Set-Theoretic Comprehension & Limitation-of-Size Antinomies
        ("DPA-MAT-000002", "DPA-MAT-000028", "Russell (1903); Lawvere (1969)", "Russell derived his antinomy directly by applying Cantor's power-set diagonal functional to the universal set identity map."),
        ("DPA-MAT-000029", "DPA-MAT-000101", "Mirimanoff (1917)", "Mirimanoff proved the antinomy of all well-founded sets W is rank-isomorphic to Burali-Forti's antinomy of all ordinals On."),
        ("DPA-MAT-000028", "DPA-MAT-000029", "von Neumann (1925) Limitation of Size", "Under von Neumann's Axiom of Limitation of Size, Cantor's universal-cardinal and Burali-Forti's universal-ordinal antinomies both reduce to proper-class bijection with V."),

        # Constructive Diagonal Undecidability / Incompleteness Theorems
        ("DPA-CMP-000103", "DPA-CMP-000104", "Turing (1936); Kleene (1952); Yanofsky (2003)", "Turing's undecidability of halting and Gödel's first incompleteness are mutually reducible diagonal Sigma^0_1 unsolvability theorems in consistent formal systems."),

        # Convergent Geometric Supertask Kinematics
        ("DPA-PHY-000003", "DPA-MAT-000043", "Aristotle, Physics VI.9 (239b18)", "Aristotle explicitly notes Achilles is the exact same convergent geometric-division argument as the Dichotomy, generalized from ratio 1/2 to v_T/v_A."),

        # Non-Amenable Free-Group Paradoxical Equidecomposition
        ("DPA-MAT-000010", "DPA-MAT-000031", "Banach & Tarski (1924); Wagon (1985)", "Banach–Tarski ball duplication lifts Hausdorff's paradoxical SO(3) free-group decomposition of S^2 \\ D radially to the solid ball."),

        # Asymmetric 3-State Protocol Conditioning (2/3 Posterior Isomorphism)
        ("DPA-PRB-000008", "DPA-PRB-000079", "Gardner (1959); Selvin (1975); Mosteller (1965)", "Exact mathematical bijection between Monty Hall's three doors/host protocol and Gardner's three prisoners/warden protocol."),
        ("DPA-PRB-000008", "DPA-PRB-000077", "Falk (1992); Nickerson (2004)", "Isomorphic 3-branch uniform prior where observation eliminates one branch and induces a 2:1 conditional likelihood ratio between survivors."),
        ("DPA-PRB-000077", "DPA-PRB-000079", "Gardner (1959); Falk (1992)", "Isomorphic Bayesian sample-space conditioning shifting posterior from naive 1/2 to 2/3."),

        # Symmetric Dominant-Strategy Social Dilemma
        ("DPA-DEC-000009", "DPA-DEC-000096", "Dawes (1973); Hardin (1968); Ostrom (1990)", "The Tragedy of the Commons is formally the N-player symmetric normal-form Prisoner's Dilemma with strictly dominant individual defection."),

        # Lockean Acceptance Threshold vs Conjunctive Closure
        ("DPA-PHI-000072", "DPA-PHI-000073", "Makinson (1965); Foley (1992)", "Both derive an inconsistent rational belief set {B(p_1),...,B(p_n), B(~&p_i)} from qualitative threshold acceptance colliding with multi-premise conjunctive closure."),
    ]

    # 82 Hard Negative Pairs (Intra-domain, intra-archetype, or historically conflated non-equivalences)
    negative_pairs = [
        # Constraint 4 Hard Negatives: Destructive Antinomies (ARCH-01/02) vs Consistent Limit Theorems (ARCH-17/UNCLASSIFIED)
        ("DPA-LOG-000001", "DPA-CMP-000104", "Gödel (1931); Tarski (1935)", "Liar is an inconsistent semantic antinomy; Gödel replaces undefinable Truth with definable Provability to prove consistent syntactic incompleteness."),
        ("DPA-LOG-000011", "DPA-CMP-000105", "Löb (1955); Boolos (1993)", "Curry's Paradox trivializes naive logic via T(code(C)) <-> C; Löb's Theorem is a consistent theorem of Peano Arithmetic because Prov_T(code(L)) <- L fails."),
        ("DPA-LOG-000015", "DPA-CMP-000103", "Turing (1936)", "Richard's Paradox is an inconsistent natural-language semantic antinomy; Turing harnesses diagonalization by reductio to prove no total computable decider H exists."),
        ("DPA-LOG-000013", "DPA-CMP-000104", "Chaitin (1974); Boolos (1989)", "Berry's Paradox is a semantic definability contradiction; Gödel I is a consistent syntactic theorem."),
        ("DPA-MAT-000002", "DPA-MAT-000030", "Skolem (1922)", "Russell's Paradox is an inconsistency in naive comprehension; Skolem's Paradox is a consistent property of countable first-order ZFC models."),
        ("DPA-MAT-000028", "DPA-MAT-000030", "Skolem (1922); Kunen (1980)", "Cantor's Paradox is an inconsistent universal-set antinomy; Skolem's Paradox is consistent first-order model-theoretic relativity."),
        ("DPA-CMP-000103", "DPA-CMP-000105", "Boolos (1993)", "Halting undecidability is a negative diagonal reductio; Löb's Theorem is a positive provability reflection implication."),
        ("DPA-CMP-000104", "DPA-CMP-000105", "Smorynski (1977)", "Gödel I constructs an unprovable sentence ~Prov(G); Löb's Theorem proves Henkin's self-provable sentence and restricts reflection."),

        # Intra-ARCH-01 Sub-Mechanism Distinctions
        ("DPA-LOG-000001", "DPA-LOG-000011", "Curry (1942); Meyer, Routley & Dunn (1979)", "Liar relies on negation laws (LEM/explosion), whereas Curry's Paradox is negation-free and relies on conditional contraction, breaking paraconsistent solutions that solve the Liar."),
        ("DPA-LOG-000001", "DPA-LOG-000012", "Yablo (1993); Sorensen (1998)", "Liar uses a finite directed cycle of length 1; Yablo uses an infinite acyclic DAG ordered by (N, <) requiring omega-quantification."),
        ("DPA-LOG-000011", "DPA-LOG-000012", "Yablo (1993); Beall (2001)", "Finite conditional contraction self-reference vs infinite negation-based omega-chain."),
        ("DPA-LOG-000001", "DPA-LOG-000013", "Ramsey (1926); Priest (1994)", "Monadic truth-value oscillation vs finite-syllable minimum-integer denotation."),
        ("DPA-LOG-000001", "DPA-LOG-000015", "Poincaré (1906)", "Propositional truth self-negation vs Cantorian real-digit enumeration definability."),
        ("DPA-LOG-000011", "DPA-LOG-000013", "Curry (1942)", "Conditional contraction triviality vs bounded-length integer definability."),
        ("DPA-LOG-000012", "DPA-LOG-000018", "Quine (1962); Yablo (1993)", "Infinite acyclic omega-sequence vs single-sentence syntactic self-quotation."),

        # Set Theory vs Measure Theory vs Continuum Limits
        ("DPA-MAT-000010", "DPA-MAT-000032", "Banach (1923); Von Neumann (1929)", "Banach–Tarski finitely duplicates volume via non-amenable free group F_2 < SO(3); Vitali uses countable translates in amenable abelian (R,+), where finite paradoxical duplication is impossible!"),
        ("DPA-MAT-000031", "DPA-MAT-000032", "Wagon (1985)", "Hausdorff uses finite non-amenable SO(3) action; Vitali requires countably infinite Q-coset additivity."),
        ("DPA-MAT-000010", "DPA-PRB-000078", "Jaynes (1973); Wagon (1985)", "Banach–Tarski constructs non-Lebesgue-measurable sets via AC; Bertrand's Chord compares smooth Lebesgue-measurable densities under different parameterizations."),
        ("DPA-MAT-000032", "DPA-PRB-000078", "Billingsley (1995)", "Non-measurable AC transversal vs non-unique smooth Jacobian prior under Principle of Indifference."),
        ("DPA-MAT-000002", "DPA-MAT-000010", "Zermelo (1908)", "Russell refutes naive comprehension; Banach–Tarski is a theorem of consistent ZFC."),
        ("DPA-MAT-000030", "DPA-MAT-000035", "Skolem (1922); Hilbert (1924)", "First-order model non-categoricity of uncountable sets vs elementary Dedekind bijection on aleph_0."),

        # Intra-ARCH-03 Continuum, Supertask & Metalogic Distinctions
        ("DPA-PHY-000003", "DPA-MAT-000044", "Aristotle, Physics VI.9; Russell (1903)", "Achilles divides finite distance into a convergent infinite geometric series; the Arrow challenges instantaneous velocity on durationless point-instants without series summation."),
        ("DPA-MAT-000043", "DPA-MAT-000044", "Lear (1981); Salmon (1970)", "Recursive spatial bisection supertask vs durationless instant rest composition."),
        ("DPA-PHY-000003", "DPA-MAT-000040", "Benacerraf (1962)", "Achilles has a continuous position function with well-defined limit at t_catch; Thomson's Lamp toggles 0/1 discontinuously with no limit as t -> 1^-."),
        ("DPA-MAT-000043", "DPA-MAT-000040", "Thomson (1954); Benacerraf (1962)", "Convergent spatial limit vs oscillatory divergent state sequence."),
        ("DPA-PHY-000003", "DPA-MAT-000033", "Torricelli (1644)", "Discrete kinematic supertask traversal vs static 3D volume/2D surface improper integral divergence."),
        ("DPA-PHY-000003", "DPA-MAT-000035", "Hilbert (1924)", "Convergent geometric series in finite interval vs transfinite cardinal bijection aleph_0 + 1 = aleph_0."),
        ("DPA-MAT-000033", "DPA-MAT-000035", "Courant (1937)", "Differential geometric improper integrals vs discrete countably infinite set bijections."),
        ("DPA-PHY-000003", "DPA-LOG-000021", "Carroll (1895); Ryle (1949)", "Despite sharing literary characters Achilles and the Tortoise, Zeno's paradox is kinematic division whereas Carroll's is metalogical Modus Ponens detachment regress!"),

        # Metaphysics & Mereology Hard Negatives (Note Ship of Theseus vs Teletransportation!)
        ("DPA-PHI-000005", "DPA-PHI-000067", "Wiggins (2001); Parfit (1984)", "Ship of Theseus turns on gradual part replacement vs reassembly of original matter; Teletransportation destroys all original matter and tests psychological Relation R across non-material informational replication."),
        ("DPA-PHI-000005", "DPA-PHI-000063", "Gibbard (1975); Fine (2003)", "Ship of Theseus is diachronic part divergence across time; Lumpl & Goliath share exact parts at every instant of their existence and diverge only modally."),
        ("DPA-PHI-000005", "DPA-PHI-000064", "Geach (1980); Lewis (1993)", "Diachronic plank replacement vs synchronic boundary vagueness generating 1,001 overlapping cat-candidates."),
        ("DPA-PHI-000063", "DPA-PHI-000064", "Unger (1980); Fine (2003)", "Exact atomic coincidence with distinct modal persistence vs distinct slightly non-overlapping atomic fusions of the same sortal."),
        ("DPA-PHI-000005", "DPA-PHI-000066", "Davidson (1987)", "Artifact mereological persistence vs causal-historical externalism of mental content in an accidental quantum swamp duplicate."),
        ("DPA-PHI-000067", "DPA-PHI-000066", "Davidson (1987); Parfit (1984)", "Intentional causal scanning/transmission preserving causal links vs causally unanchored random lightning molecule formation."),
        ("DPA-PHI-000004", "DPA-PHI-000005", "Williamson (1994)", "Sorites erodes a vague predicate via tolerance without branching; Hobbes's Ship of Theseus creates two competing claimant objects violating identity transitivity."),
        ("DPA-PHI-000004", "DPA-PHI-000064", "Lewis (1993)", "Sequential inductive predicate collapse vs simultaneous extensional counting of overlapping wholes."),

        # Probability & Conditioning Hard Negatives
        ("DPA-PRB-000008", "DPA-PRB-000080", "Falk (1992); Chalmers (1994)", "Monty Hall uses a proper finite distribution on {1,2,3} with asymmetric host filtering; Two Envelopes relies on an impossible uniform prior over (0, infinity) / equivocating conditional expectation."),
        ("DPA-PRB-000008", "DPA-PRB-000083", "Pearl (2000)", "Host-filtered single-variable conditioning vs causal collider conditioning X -> Z <- Y inducing negative correlation between independent causes."),
        ("DPA-PRB-000008", "DPA-PRB-000085", "Elga (2000); Lewis (2001)", "Standard uncentered Bayesian update on observed host action vs de se indexical self-locating credence across memory-erased awakenings."),
        ("DPA-PRB-000008", "DPA-PHI-000071", "Gettier (1963)", "Exact Bayesian conditional probability puzzle vs conceptual refutation of Justified True Belief sufficiency via epistemic luck."),
        ("DPA-PRB-000080", "DPA-PRB-000084", "Chalmers (1994); Samuelson (1977)", "Two Envelopes illicitly treats observed X as invariant across 2X and X/2 branches; St. Petersburg uses a valid proper distribution (2^{-k}) whose monetary expectation genuinely diverges."),
        ("DPA-PRB-000082", "DPA-PRB-000083", "Pearl (2000) Causality", "Simpson's Paradox arises from marginalizing over a confounding fork (B <- C -> A); Berkson's Paradox arises from conditioning on a causal collider (X -> Z <- Y)."),
        ("DPA-PRB-000083", "DPA-PRB-000085", "Pearl (2000); Elga (2000)", "Population collider selection bias vs centered temporal indexicality under amnesia."),
        ("DPA-PRB-000077", "DPA-PRB-000078", "Bertrand (1889) Ch. 1", "Although both appear in Chapter 1 of Bertrand (1889), the Box problem is discrete well-posed Bayes conditioning (2/3), whereas the Chord problem is continuous geometric measure non-uniqueness!"),

        # Decision Theory, Game Theory & Social Choice Hard Negatives
        ("DPA-DEC-000009", "DPA-DEC-000090", "Braess (1968); Roughgarden (2005)", "Prisoner's Dilemma is a static 2x2 normal-form game; Braess's Paradox is a network topology phenomenon where adding graph capacity degrades Wardrop equilibrium."),
        ("DPA-DEC-000096", "DPA-DEC-000090", "Hardin (1968); Braess (1968)", "Open-access rival resource depletion vs directed network edge-addition congestion routing paradox (Sprint 1/Phase 1.1 near-collision benchmark!)."),
        ("DPA-DEC-000092", "DPA-DEC-000093", "Machina (1982); Gilboa & Schmeidler (1989)", "Allais violates vNM Independence under known objective probabilities (risk); Ellsberg violates Savage's Sure-Thing Principle under unknown probabilities (Knightian ambiguity)."),
        ("DPA-DEC-000092", "DPA-DEC-000088", "Nozick (1969); Allais (1953)", "Allais tests non-linear probability weighting under objective lotteries; Newcomb pits Causal Dominance against Evidential Utility under a predictor."),
        ("DPA-DEC-000093", "DPA-DEC-000088", "Ellsberg (1961); Gibbard & Harper (1978)", "Non-additive ambiguity aversion vs causal-evidential predictor correlation."),
        ("DPA-DEC-000092", "DPA-PRB-000084", "Allais (1953); Bernoulli (1738)", "Allais refutes expectation linearity even with bounded prizes and concave utility; St. Petersburg refutes unbounded linear monetary valuation."),
        ("DPA-DEC-000009", "DPA-DEC-000088", "Lewis (1979) 'Prisoners' Dilemma is a Newcomb Problem'", "Despite Lewis's epistemic analogy when facing a behavioral twin, standard Prisoner's Dilemma is a 2-agent symmetric strategic game whereas Newcomb is a 1-agent decision problem against a past prediction."),
        ("DPA-DEC-000009", "DPA-DEC-000100", "Rosenthal (1981); Aumann (1995)", "One-shot simultaneous strict dominance vs multi-stage extensive-form backward induction where early defection relies on fragile common knowledge of rationality."),
        ("DPA-LOG-000022", "DPA-DEC-000100", "Sorensen (1988); Aumann (1995)", "Unexpected Hanging is a single-agent self-referential announcement blindspot where surprise succeeds; Centipede is a consistent 2-player subgame-perfect Nash equilibrium."),
        ("DPA-DEC-000095", "DPA-PRB-000082", "Arrow (1951); Saari (2001)", "Arrow proves impossibility of non-dictatorial ordinal preference aggregation under IIA; Simpson demonstrates cardinal weighted-average reversal in contingency tables."),
        ("DPA-DEC-000009", "DPA-DEC-000095", "Sen (1970)", "Strategic non-cooperative payoff incentives vs axiomatic ordinal preference aggregation without strategic play."),

        # Epistemology & Confirmation Hard Negatives
        ("DPA-PHI-000074", "DPA-PHI-000075", "Goodman (1955); Scheffler & Goodman (1972)", "Raven Paradox exploits classical contrapositive equivalence on natural predicates; Grue exploits time-indexed non-projectible predicates predicting incompatible futures."),
        ("DPA-PHI-000072", "DPA-PHI-000071", "Kyburg (1961); Gettier (1963)", "Lottery challenges multi-premise conjunctive closure of high-probability belief; Gettier challenges sufficiency of single-proposition justified true belief."),
        ("DPA-PHI-000072", "DPA-PHI-000074", "Kyburg (1961); Hempel (1945)", "Deductive closure over finite probability partition vs qualitative confirmation under contraposition."),
        ("DPA-PHI-000073", "DPA-LOG-000020", "Makinson (1965); Moore (1942)", "Preface set {B(s_1)...B(s_n), B(~&s_i)} is collectively rational across large n; Moore's single conjunction B(p & ~Bp) is immediately self-defeating."),
        ("DPA-LOG-000019", "DPA-LOG-000020", "Fitch (1963); Williamson (2000)", "Fitch uses modalized Moorean conjunction Diamond K(p & ~Kp) to prove verificationism collapses into omniscience; Moore examines first-person assertability of p & ~Bp without modal verificationism."),
        ("DPA-LOG-000019", "DPA-PHI-000071", "Williamson (2000)", "Deductive modal collapse of universal knowability vs accidental truth of justified belief."),
        ("DPA-LOG-000022", "DPA-LOG-000020", "O'Connor (1948); Sorensen (1988)", "Multi-day temporal backward induction vs timeless first-person doxastic omission."),

        # Physics, Relativity, Thermodynamics & Quantum Foundations Hard Negatives
        ("DPA-PHY-000006", "DPA-PHY-000048", "Gödel (1949); Langevin (1911)", "Grandfather Paradox requires closed timelike curves and threatens causal consistency; Twin Paradox occurs in flat Minkowski spacetime with strictly causal worldlines and zero inconsistency."),
        ("DPA-PHY-000007", "DPA-PHY-000056", "Landauer (1961); Hawking (1976)", "Classical molecular velocity sorting resolved by Landauer memory-erasure heat vs semiclassical event-horizon evaporation threatening quantum S-matrix unitarity."),
        ("DPA-PHY-000052", "DPA-PHY-000053", "Schrödinger (1935); Bell (1964)", "Macroscopic single-system superposition / measurement problem vs bipartite spacelike entanglement refuting local hidden-variable realism."),
        ("DPA-PHY-000046", "DPA-PHY-000047", "Harrison (1987); Hart (1975)", "Radiative shell-integral divergence resolved by finite cosmic age/expansion vs astrobiological colonization absence resolved by evolutionary/sociological filters."),
        ("DPA-PHY-000052", "DPA-PHY-000056", "Zurek (2003); Page (1993)", "Environmental decoherence of macroscopic superpositions in lab quantum mechanics vs gravitational horizon purity loss."),
        ("DPA-PHY-000006", "DPA-LOG-000001", "Lewis (1976)", "Physical retrocausal worldline dynamics under Novikov self-consistency vs syntactic bivalent truth-predicate negation."),

        # Additional Cross-Archetype Boundary Hard Negatives (completing 82 negatives -> 100 total pairs)
        ("DPA-MAT-000002", "DPA-MAT-000029", "Russell (1903); Priest (1994)", "Unrestricted membership predicate {x | x notin x} without order structure vs transfinite well-ordering ordinal totality On."),
        ("DPA-MAT-000002", "DPA-MAT-000101", "Mirimanoff (1917)", "Direct self-non-membership vs cumulative well-foundedness rank induction."),
        ("DPA-LOG-000021", "DPA-LOG-000001", "Carroll (1895)", "Metalogical inference-rule detachment regress vs semantic self-falsification."),
        ("DPA-LOG-000021", "DPA-CMP-000104", "Carroll (1895); Gödel (1931)", "Refusal to apply Modus Ponens vs syntactic unprovability inside a sound deductive calculus."),
        ("DPA-PHI-000066", "DPA-LOG-000020", "Davidson (1987); Moore (1942)", "Causal-historical externalism of content vs pragmatic/doxastic self-defeat."),
        ("DPA-PHI-000004", "DPA-PHI-000072", "Keefe (2000); Kyburg (1961)", "Sorites relies on sequential vagueness tolerance conditionals; Lottery relies on simultaneous symmetric probability threshold acceptance."),
        ("DPA-PRB-000085", "DPA-DEC-000088", "Elga (2000); Briggs (2010)", "Indexical credence updating under memory erasure vs causal/evidential choice against an external predictor."),
        ("DPA-PRB-000078", "DPA-PRB-000080", "Jaynes (1973); Falk (1992)", "Transformation-group non-uniqueness on bounded circle chords vs improper prior / conditioning equivocation on unbounded envelopes."),
        ("DPA-PHY-000007", "DPA-PRB-000008", "Bennett (1982)", "Physical Landauer entropy cost of bit erasure vs discrete game-show Bayesian posterior calculation."),
        ("DPA-MAT-000040", "DPA-PHY-000052", "Thomson (1954); Schrödinger (1935)", "Classical supertask limit undefinedness at t=1 vs coherent quantum Hilbert-space superposition."),
        ("DPA-MAT-000028", "DPA-MAT-000035", "Cantor (1899); Hilbert (1924)", "Inconsistent universal-set cardinal inequality vs consistent countable bijection on aleph_0."),
        ("DPA-PHI-000075", "DPA-PRB-000082", "Goodman (1955); Pearl (2000)", "Non-projectible predicate induction vs confounded statistical subgroup aggregation."),
        ("DPA-LOG-000022", "DPA-PHI-000073", "Sorensen (1988); Makinson (1965)", "Dynamic temporal announcement backward induction vs static fallibilist conjunction over monograph claims."),
    ]

    assert len(positive_pairs) == 18, f"Expected 18 positive pairs, got {len(positive_pairs)}"
    assert len(negative_pairs) == 82, f"Expected 82 negative pairs, got {len(negative_pairs)}"

    seen = set()
    benchmark_items = []
    for idx, (id1, id2, lit, rat) in enumerate(positive_pairs, 1):
        key = tuple(sorted([id1, id2]))
        if key in seen:
            raise ValueError(f"Duplicate benchmark pair: {key}")
        seen.add(key)
        benchmark_items.append({
            "benchmark_id": f"GT-POS-{idx:03d}",
            "paradox_id_1": id1,
            "paradox_id_2": id2,
            "ground_truth_equivalent": True,
            "in_initial_595_subset": (id1 in INITIAL_35_IDS and id2 in INITIAL_35_IDS),
            "literature_basis": lit,
            "rationale": rat,
        })

    for idx, (id1, id2, lit, rat) in enumerate(negative_pairs, 1):
        key = tuple(sorted([id1, id2]))
        if key in seen:
            raise ValueError(f"Duplicate benchmark pair: {key}")
        seen.add(key)
        benchmark_items.append({
            "benchmark_id": f"GT-NEG-{idx:03d}",
            "paradox_id_1": id1,
            "paradox_id_2": id2,
            "ground_truth_equivalent": False,
            "in_initial_595_subset": (id1 in INITIAL_35_IDS and id2 in INITIAL_35_IDS),
            "literature_basis": lit,
            "rationale": rat,
        })

    payload = {
        "benchmark_version": "0.2.0",
        "project_id": "DPA-001",
        "research_owner": "Nicole Bess",
        "description": "Independently literature-grounded structural equivalence benchmark (18 positive structural isomorphisms + 82 hard intra-domain/intra-archetype/theorem-vs-antinomy negatives).",
        "total_labeled_pairs": len(benchmark_items),
        "positive_equivalent_pairs": len(positive_pairs),
        "negative_non_equivalent_pairs": len(negative_pairs),
        "pairs_in_initial_595_subset": sum(1 for x in benchmark_items if x["in_initial_595_subset"]),
        "positives_in_initial_595_subset": sum(1 for x in benchmark_items if x["in_initial_595_subset"] and x["ground_truth_equivalent"]),
        "pairs": benchmark_items,
    }

    out_path = eq_dir / "ground_truth_benchmark_v0.2.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(f"Built Ground-Truth Benchmark: {len(benchmark_items)} pairs ({len(positive_pairs)} pos, {len(negative_pairs)} hard neg) at {out_path}")
    return payload


if __name__ == "__main__":
    base = pathlib.Path(__file__).resolve().parent.parent
    build_benchmark(base)
