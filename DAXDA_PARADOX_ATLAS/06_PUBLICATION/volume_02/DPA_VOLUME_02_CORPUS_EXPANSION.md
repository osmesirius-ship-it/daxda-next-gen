<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas: A Structural Corpus of Human and Formal Antinomies

## Volume II: Phase 1 Corpus Expansion (Records 011–065), Independent Validation Gate & Equivalence Audit

**Author & Principal Investigator:** Nicole Bess  
**Series:** DAXDA Research Publications (Monograph DPA-001, Vol. II)  
**Publication Version:** 0.3.0 (Sprint 2 — 65 Verified Corpus Milestone)  
**Platform:** DAXDA Hybrid Research System  
**Authoritative Corpus Scope:** 65 Verified Records (10 Vol. I + 55 Vol. II) | 76 Primary Historical Sources | 2 Quarantined Disputed | 5 Rejected Controls  

---

## Abstract

Volume I of the *DAXDA Paradox Atlas* established the epistemological charter and the initial ten benchmark records. Volume II documents the first two expansion tranches of Phase 1, scaling the verified corpus from 10 to **65 primary-source-verified entries** across seven domains: Mathematical Logic (`LOG`), Computation & Algorithmic Information Theory (`CMP`), Set Theory & Pure Mathematics (`MAT`), Theoretical Physics (`PHY`), Metaphysics & Epistemology (`PHI`), Probability (`PRB`), and Decision & Game Theory (`DEC`).

To prevent pre-committed taxonomic categories from biasing incoming evidence, Sprint 2 introduced a **Five-Stage Independent Validation Gate** prior to corpus admission. Independent review overturned twelve tentative candidate classifications, preserved three singleton mechanisms as `ARCH-UNCLASSIFIED` (*Skolem's Paradox*, *Carroll's Tortoise*, *Davidson's Swampman*), proposed four multi-member candidate archetypes (`ARCH-17`–`ARCH-20`), strictly separated consistent limitative theorems from inconsistent antinomies (Constraint 4), and quarantined two historically or formally disputed entries (*Protagoras vs. Euathlus*, *The Epimenides Paradox*).

Finally, Volume II audits and replaces the Sprint 1 exact-hash collision metric—which achieved zero false positives only by predicting zero equivalences (`0.00%` recall)—with a decoupled **Structural Mechanism Classifier (`v0.2`)** evaluated against an independently literature-labeled 100-pair benchmark, achieving **94.12% Precision**, **88.89% Recall**, and **0.9143 F1** across $\binom{65}{2} = 2,080$ pairwise comparisons. In accordance with project governance, no universal minimal conflict basis is claimed prior to completion of the 100-record foundational corpus.

---

## Part I — Tranche 1 Extensions (Records 011–035)

### 11. `DPA-LOG-000011`: Curry's Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `LOG` | **Archetype:** `ARCH-01` | **Topology Mode:** `NEGATION_FREE_CONDITIONAL_CONTRACTION`
- **Originator & Earliest Documentation:** Haskell Curry (1942)
- **Primary Sources:** Haskell B. Curry (1942), *The Inconsistency of Certain Formal Logics*, Vol. 7, No. 3, pp. 115-117 [`SRC-LOG-000011-A`, Tier 2]
- **Historical / Canonical Formulation:** *"If this sentence is true, then Germany borders China. From this, it follows logically that Germany borders China."*
- **Formal Expression:**
  $$C \leftrightarrow (C \to Y) \vdash (C \to (C \to Y)) \implies (C \to Y) \equiv C \implies Y$$
- **Conflict Signature:** Trivialization of formal system deriving arbitrary proposition Y without using negation
- **Resolution & Epistemic Status:** Paraconsistent logics rejecting contraction; substructural logics; hierarchical typing.

### 12. `DPA-LOG-000012`: Yablo's Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `LOG` | **Archetype:** `ARCH-01` (Secondary: `ARCH-03`) | **Topology Mode:** `ACYCLIC_INFINITE_DAG_CHAIN`
- **Originator & Earliest Documentation:** Stephen Yablo (1985 / 1993)
- **Primary Sources:** Stephen Yablo (1993), *Paradox Without Self-Reference*, Vol. 53, No. 4, pp. 251-252 [`SRC-LOG-000012-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Consider an infinite sequence of sentences S_0, S_1, S_2... where each S_n states: 'For all k > n, S_k is false.' Contradiction arises without cyclic reference."*
- **Formal Expression:**
  $$\forall n \in \mathbb{N}, \quad S_n \leftrightarrow \forall k > n \, (\neg S_k) \implies S_n \land \neg S_n$$
- **Conflict Signature:** Infinite well-founded chain generating cyclic-free semantic antinomy
- **Resolution & Epistemic Status:** Contested: Dialetheism, infinitary semantic fixed points, debate over implicit self-reference.

### 13. `DPA-LOG-000013`: Berry's Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `LOG` | **Archetype:** `ARCH-01` (Secondary: `ARCH-15`) | **Topology Mode:** `FINITE_DEFINABILITY_DIAGONALIZATION`
- **Originator & Earliest Documentation:** G.G. Berry / Bertrand Russell (1906)
- **Primary Sources:** Bertrand Russell (1906), *Les paradoxes de la logique*, Vol. 14, No. 5, pp. 627-650 [`SRC-LOG-000013-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Consider the phrase: 'The least integer not namable in fewer than nineteen syllables.' The phrase itself has eighteen syllables, naming the number."*
- **Formal Expression:**
  $$n = \min \{x \in \mathbb{N} \mid \text{DefinableSyllables}(x) \ge 19\} \implies \text{DefinableSyllables}(n) \le 18$$
- **Conflict Signature:** Meta-linguistic definability diagonal contradiction
- **Resolution & Epistemic Status:** Resolved via Kolmogorov complexity and Tarskian distinction between object language and meta-language.

### 14. `DPA-LOG-000014`: Grelling–Nelson Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `LOG` | **Archetype:** `ARCH-01` (Secondary: `ARCH-02`) | **Topology Mode:** `MONADIC_TRUTH_SATISFACTION_DIAGONAL`
- **Originator & Earliest Documentation:** Kurt Grelling and Leonard Nelson (1908)
- **Primary Sources:** Kurt Grelling and Leonard Nelson (1908), *Bemerkungen zu den Paradoxien von Russell und Burali-Forti*, Vol. II, pp. 301-334 [`SRC-LOG-000014-A`, Tier 2]
- **Historical / Canonical Formulation:** *"An adjective is heterological if it does not apply to itself. Is the word 'heterological' heterological?"*
- **Formal Expression:**
  $$\mathrm{Het}(w) \leftrightarrow \neg w(w) \implies \mathrm{Het}(\text{'heterological'}) \leftrightarrow \neg \mathrm{Het}(\text{'heterological'})$$
- **Conflict Signature:** Semantic predicate self-application inversion
- **Resolution & Epistemic Status:** Resolved by Ramsey's division into formal logical vs semantic antinomies; semantic level hierarchies.

### 15. `DPA-LOG-000022`: The Unexpected Hanging Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `LOG` | **Archetype:** `ARCH-14` (Secondary: `ARCH-01`) | **Topology Mode:** `FINITE_HORIZON_BACKWARD_INDUCTION`
- **Originator & Earliest Documentation:** D.J. O'Connor (1948)
- **Primary Sources:** D.J. O'Connor (1948), *Pragmatic Paradoxes*, Vol. 57, No. 227, pp. 358-359 [`SRC-LOG-000022-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A judge decrees a prisoner will be hanged at noon on a weekday next week, but the execution will be a surprise. The prisoner uses backward induction to conclude it can never occur."*
- **Formal Expression:**
  $$K(Hang \land Surprise) \land (t \le 5) \vdash K(\neg Hang(5)) \implies \dots \implies K(\forall t, \, \neg Hang(t)) \vdash Hang(Wed) \land Surprise(Wed)$$
- **Conflict Signature:** Epistemic collapse of surprise conditions under backward induction
- **Resolution & Epistemic Status:** Contested: Epistemic self-referential blind spots; defeat of knowledge retention upon learning premises.

### 16. `DPA-MAT-000028`: Cantor's Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-02` (Secondary: `ARCH-10`) | **Topology Mode:** `UNRESTRICTED_MEMBERSHIP_COMPREHENSION`
- **Originator & Earliest Documentation:** Georg Cantor (1899)
- **Primary Sources:** Georg Cantor (1899-07-28), *Brief an Richard Dedekind vom 28. Juli 1899*, pp. 443-447 [`SRC-MAT-000028-A`, Tier 1]
- **Historical / Canonical Formulation:** *"If there were a set U of all sets, its power set P(U) must have strictly greater cardinality by Cantor's theorem, yet P(U) must be a subset of U."*
- **Formal Expression:**
  $$U = \{x \mid x=x\} \implies \mathcal{P}(U) \subseteq U \implies |\mathcal{P}(U)| \le |U| \quad \text{vs.} \quad |\mathcal{P}(U)| > |U|$$
- **Conflict Signature:** Cardinality inequality contradiction from universal set existence
- **Resolution & Epistemic Status:** Resolved in ZFC: No universal set exists; collections of all sets are proper classes.

### 17. `DPA-MAT-000029`: Burali-Forti Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-02` | **Topology Mode:** `WELL_FOUNDED_ORDINAL_RANK_TOTALITY`
- **Originator & Earliest Documentation:** Cesare Burali-Forti (1897)
- **Primary Sources:** Cesare Burali-Forti (1897), *Una questione sui numeri transfiniti*, Vol. 11, pp. 154-164 [`SRC-MAT-000029-A`, Tier 2]
- **Historical / Canonical Formulation:** *"The set Omega of all ordinal numbers is well-ordered and thus has an ordinal number Omega. But every ordinal is strictly less than its successor, so Omega < Omega + 1, yet Omega + 1 is an ordinal."*
- **Formal Expression:**
  $$\Omega = \{\alpha \mid \alpha \text{ is ordinal}\} \implies \text{ord}(\Omega) = \Omega \implies \Omega < \Omega + 1 \in \Omega \implies \Omega < \Omega$$
- **Conflict Signature:** Well-ordered totality yielding strictly self-exceeding ordinal number
- **Resolution & Epistemic Status:** Resolved in axiomatic set theory: The collection of all ordinals is a proper class (On), not a set.

### 18. `DPA-MAT-000033`: Gabriel's Horn
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-03` | **Topology Mode:** `ASYMPTOTIC_IMPROPER_INTEGRAL`
- **Originator & Earliest Documentation:** Evangelista Torricelli (1644)
- **Primary Sources:** Evangelista Torricelli (1644), *Opera Geometrica (De solido hyperbolico acuto)*, pp. 115-125 [`SRC-MAT-000033-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A surface of revolution formed by rotating y = 1/x for x >= 1 about the x-axis has finite volume (pi) but infinite surface area. It can be filled with paint, but cannot be painted."*
- **Formal Expression:**
  $$V = \pi \int_1^\infty \frac{1}{x^2} dx = \pi < \infty, \quad A = 2\pi \int_1^\infty \frac{1}{x}\sqrt{1 + \frac{1}{x^4}} dx > 2\pi \int_1^\infty \frac{1}{x} dx = \infty$$
- **Conflict Signature:** Asymptotic divergence of 2D boundary measure enclosing finite 3D volume measure
- **Resolution & Epistemic Status:** Mathematically sound: No contradiction in real analysis. The 'painter' puzzle is physical, as physical paint has non-zero molecular thickness.

### 19. `DPA-MAT-000035`: Hilbert's Grand Hotel
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-03` (Secondary: `ARCH-02`) | **Topology Mode:** `DEDEKIND_TRANSFINITE_BIJECTION`
- **Originator & Earliest Documentation:** David Hilbert (1924 / 1947)
- **Primary Sources:** George Gamow (1947), *One Two Three... Infinity: Facts and Speculations of Science*, Chapter 1: Big Numbers, pp. 16-19 [`SRC-MAT-000035-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A hotel with countably infinite rooms is completely full. Yet an infinite number of new guests can easily be accommodated by shifting room n to 2n."*
- **Formal Expression:**
  $$f(n) = n + 1 \implies \aleph_0 + 1 = \aleph_0, \quad g(n) = 2n \implies 2\aleph_0 = \aleph_0$$
- **Conflict Signature:** Equipotent bijection between infinite totality and its strictly proper subcollections
- **Resolution & Epistemic Status:** Mathematical theorem: Characteristic property of infinite sets (Dedekind infinite). Defies finite pigeonhole intuition.

### 20. `DPA-PHY-000046`: Olbers' Paradox
- **Research Object Type:** `Empirical anomaly` | **Consistency Regime:** `PHYSICAL_OR_HORIZON_TENSION`
- **Discipline:** `PHY` | **Archetype:** `ARCH-12` (Secondary: `ARCH-03`) | **Topology Mode:** `PHOTOMETRIC_SHELL_INTEGRATION_HORIZON`
- **Originator & Earliest Documentation:** Heinrich Wilhelm Olbers / Johannes Kepler (1823)
- **Primary Sources:** Heinrich Wilhelm Olbers (1823), *Über die Durchsichtigkeit des Weltraums*, pp. 110-121 [`SRC-PHY-000046-A`, Tier 2]
- **Historical / Canonical Formulation:** *"In an infinite, static, homogeneous universe populated by stars, every line of sight must end on the surface of a star, making the night sky blindingly bright."*
- **Formal Expression:**
  $$J = \int_0^\infty n L \cdot 4\pi r^2 \left(\frac{1}{4\pi r^2}\right) dr = \int_0^\infty n L \, dr = \infty \quad \text{vs.} \quad J_{\text{observed}} \approx 0$$
- **Conflict Signature:** Integral divergence of integrated cosmic starlight vs nocturnal darkness observation
- **Resolution & Epistemic Status:** Resolved via Modern Big Bang Cosmology: Finite age of the universe (13.8 Gyr), cosmic expansion causing cosmological redshift, and finite speed of light creating a particle horizon.

### 21. `DPA-PHY-000047`: The Fermi Paradox
- **Research Object Type:** `Historical or unresolved problem` | **Consistency Regime:** `PHYSICAL_OR_HORIZON_TENSION`
- **Discipline:** `PHY` | **Archetype:** `ARCH-12` | **Topology Mode:** `ASTROBIOLOGICAL_COLONIZATION_HORIZON`
- **Originator & Earliest Documentation:** Enrico Fermi (1950)
- **Primary Sources:** Michael H. Hart (1975), *An Explanation for the Absence of Extraterrestrials on Earth*, Vol. 16, pp. 128-135 [`SRC-PHY-000047-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Given the age and size of the galaxy, intelligent technological life should have colonized or broadcast across the Milky Way millions of years ago. Where is everybody?"*
- **Formal Expression:**
  $$N = R_* f_p n_e f_l f_i f_c L \gg 1 \land t_{\text{colonize}} \ll t_{\text{galaxy}} \implies \text{Observed}(AlienCivilizations) \gg 0 \quad \text{vs.} \quad \text{Observed} = \emptyset$$
- **Conflict Signature:** Discrepancy between high probabilistic expectation and null empirical detection
- **Resolution & Epistemic Status:** Actively debated: Great Filter hypothesis (Hanson), Rare Earth hypothesis (Ward & Brownlee), Zoo hypothesis, self-destruction, limitations of detection.

### 22. `DPA-PHY-000048`: The Twin Paradox
- **Research Object Type:** `Thought experiment` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHY` | **Archetype:** `ARCH-06` | **Topology Mode:** `MINKOWSKI_PROPER_TIME_ASYMMETRY`
- **Originator & Earliest Documentation:** Paul Langevin / Albert Einstein (1911)
- **Primary Sources:** Paul Langevin (1911), *L'Évolution de l'espace et du temps*, Vol. 10, pp. 31-54 [`SRC-PHY-000048-A`, Tier 2]
- **Historical / Canonical Formulation:** *"One twin travels at near light speed on a rocket and returns to Earth. Since velocity is relative, each twin sees the other moving; yet upon return, the traveling twin is physically younger."*
- **Formal Expression:**
  $$\Delta \tau_{\text{traveler}} = \int_0^T \sqrt{1 - \frac{v(t)^2}{c^2}} \, dt < \Delta \tau_{\text{stay}} = T$$
- **Conflict Signature:** Apparent kinematic symmetry broken by worldline acceleration asymmetry
- **Resolution & Epistemic Status:** Fully resolved in Special Relativity: The traveling twin's worldline accelerates, changing inertial reference frames. Spacetime path length (proper time) is geometric invariant.

### 23. `DPA-PHY-000052`: Schrödinger's Cat
- **Research Object Type:** `Thought experiment` | **Consistency Regime:** `PHYSICAL_OR_HORIZON_TENSION`
- **Discipline:** `PHY` | **Archetype:** `ARCH-13` | **Topology Mode:** `MACROSCOPIC_UNITARY_SUPERPOSITION`
- **Originator & Earliest Documentation:** Erwin Schrödinger (1935)
- **Primary Sources:** Erwin Schrödinger (1935), *Die gegenwärtige Situation in der Quantenmechanik*, Vol. 23, Issue 48, pp. 807-812 [`SRC-PHY-000052-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A cat is penned up in a steel chamber with a radioactive atom, Geiger counter, poison vial, and hammer. If the atom decays, the cat dies. Quantum mechanics describes the system as in a superposition of dead and alive."*
- **Formal Expression:**
  $$|\Psi\rangle = \frac{1}{\sqrt{2}}(|e\rangle \otimes |\text{decayed}\rangle \otimes |\text{dead}\rangle + |g\rangle \otimes |\text{undecayed}\rangle \otimes |\text{alive}\rangle)$$
- **Conflict Signature:** Linear quantum superposition coupling into mutually exclusive macroscopic states
- **Resolution & Epistemic Status:** Major interpretations: Decoherence theory (Zurek: environmental entanglement destroys off-diagonal interference); Many-Worlds (Everett); Objective Collapse (GRW); De Broglie-Bohm.

### 24. `DPA-PHY-000053`: The EPR Paradox
- **Research Object Type:** `Thought experiment` | **Consistency Regime:** `PHYSICAL_OR_HORIZON_TENSION`
- **Discipline:** `PHY` | **Archetype:** `ARCH-13` (Secondary: `ARCH-15`) | **Topology Mode:** `NONLOCAL_BELL_ENTANGLEMENT_CORRELATION`
- **Originator & Earliest Documentation:** Albert Einstein, Boris Podolsky, Nathan Rosen (May 15, 1935)
- **Primary Sources:** A. Einstein, B. Podolsky, and N. Rosen (1935-05-15), *Can Quantum-Mechanical Description of Physical Reality be Considered Complete?*, Vol. 47, Issue 10, pp. 777-780 [`SRC-PHY-000053-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Two spatially separated particles prepared in an entangled state allow precise prediction of both position and momentum of one particle by measuring the other, implying elements of reality not captured by quantum mechanics."*
- **Formal Expression:**
  $$\Delta(x_1 - x_2) = 0 \land \Delta(p_1 + p_2) = 0 \implies [x_1, p_1] = 0 \text{ under remote element of reality}$$
- **Conflict Signature:** Local realism tension with quantum entanglement and non-commuting observables
- **Resolution & Epistemic Status:** Experimentally resolved by Bell's Theorem (1964) and Aspect/Zeilinger experiments (Nobel Prize 2022): Nature violates Bell inequalities. Local realism is false; quantum entanglement is non-locally correlated without superluminal signaling.

### 25. `DPA-PHY-000056`: Black Hole Information Paradox
- **Research Object Type:** `Thought experiment` | **Consistency Regime:** `PHYSICAL_OR_HORIZON_TENSION`
- **Discipline:** `PHY` | **Archetype:** `ARCH-07` (Secondary: `ARCH-13`) | **Topology Mode:** `HORIZON_UNITARITY_ENTANGLEMENT`
- **Originator & Earliest Documentation:** Stephen W. Hawking (1976)
- **Primary Sources:** S. W. Hawking (1976), *Breakdown of Predictability in Gravitational Collapse*, Vol. 14, Issue 10, pp. 2460-2473 [`SRC-PHY-000056-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A pure quantum state collapsing into a black hole completely evaporates via thermal Hawking radiation, leaving behind a mixed state. This violates the unitarity of quantum mechanics."*
- **Formal Expression:**
  $$\rho_{\text{pure}} \xrightarrow{\text{evaporation}} \rho_{\text{thermal}} \implies \text{Tr}(\rho^2) < 1 \quad \text{vs.} \quad U^\dagger U = \mathbf{1}$$
- **Conflict Signature:** Pure-to-mixed density matrix evolution violating quantum unitarity in gravitational collapse
- **Resolution & Epistemic Status:** Active frontier: Holographic principle (AdS/CFT correspondence), black hole complementarity (Susskind), Page curve entanglement islands (Penington, Almheiri et al. 2019).

### 26. `DPA-PHI-000067`: Teletransportation Paradox
- **Research Object Type:** `Thought experiment` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHI` | **Archetype:** `ARCH-05` (Secondary: `ARCH-15`) | **Topology Mode:** `DIACHRONIC_CONTINUITY_FISSION`
- **Originator & Earliest Documentation:** Derek Parfit (1984)
- **Primary Sources:** Derek Parfit (1984), *Reasons and Persons*, Part III: Personal Identity, Chapter 10, pp. 199-201 [`SRC-PHI-000067-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A teletransporter scans your atomic structure, destroys your original body on Earth, and beams the blueprint to Mars where an exact replica is constructed. Did you survive or die?"*
- **Formal Expression:**
  $$\mathrm{Scan}(A) \land \mathrm{Destroy}(A) \land \mathrm{Reconstruct}(B) \implies \text{Identity}(A, B)? \quad \text{vs.} \quad \mathrm{Duplicate}(B) \land \mathrm{Duplicate}(C)$$
- **Conflict Signature:** Psychological continuity bifurcation conflicting with numerical identity
- **Resolution & Epistemic Status:** Parfit's Reductionism: Identity is not what matters in survival; Relation R (psychological connectedness and continuity) is what matters.

### 27. `DPA-PHI-000071`: The Gettier Problem
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHI` | **Archetype:** `ARCH-08` | **Topology Mode:** `ACCIDENTAL_JUSTIFICATION_LUCK`
- **Originator & Earliest Documentation:** Edmund L. Gettier (1963)
- **Primary Sources:** Edmund L. Gettier (1963), *Is Justified True Belief Knowledge?*, Vol. 23, No. 6, pp. 121-123 [`SRC-PHI-000071-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A person has a justified true belief, but the truth of the belief is entirely accidental relative to the justification, failing our intuitive concept of knowledge."*
- **Formal Expression:**
  $$K(S, P) \iff (P \land B(S, P) \land J(S, P)) \quad \text{vs.} \quad \exists P \, (P \land B(S, P) \land J(S, P) \land \neg K(S, P))$$
- **Conflict Signature:** Accidental epistemic alignment defeating justified true belief sufficiency
- **Resolution & Epistemic Status:** Extensively analyzed: No-false-belief lemma, causal theories of knowledge (Goldman), sensitivity/tracking theories (Nozick), virtue epistemology (Sosa).

### 28. `DPA-PRB-000078`: Bertrand's Paradox (Probability)
- **Research Object Type:** `Probability puzzle` | **Consistency Regime:** `PROBABILISTIC_CONDITIONING`
- **Discipline:** `PRB` | **Archetype:** `ARCH-10` (Secondary: `ARCH-08`) | **Topology Mode:** `GEOMETRIC_INDIFFERENCE_PRIOR_AMBIGUITY`
- **Originator & Earliest Documentation:** Joseph Bertrand (1889)
- **Primary Sources:** Joseph Bertrand (1889), *Calcul des probabilités*, Chapter 1, pp. 4-5 [`SRC-PRB-000078-A`, Tier 2]
- **Historical / Canonical Formulation:** *"What is the probability that a random chord in a circle is longer than the side of an inscribed equilateral triangle? Three distinct intuitive methods yield 1/3, 1/2, and 1/4."*
- **Formal Expression:**
  $$P(L > \sqrt{3}R) = \begin{cases} 1/3 & \text{random endpoints} \\ 1/2 & \text{random radial distance} \\ 1/4 & \text{random midpoint in circle} \end{cases}$$
- **Conflict Signature:** Incompatible probability distributions under non-isomorphic symmetry measures
- **Resolution & Epistemic Status:** Jaynes' Maximum Entropy Principle (1973): Under scale and translational invariance, only the 1/2 radial measure is invariant under affine transformation.

### 29. `DPA-PRB-000080`: The Two Envelopes Problem
- **Research Object Type:** `Probability puzzle` | **Consistency Regime:** `PROBABILISTIC_CONDITIONING`
- **Discipline:** `PRB` | **Archetype:** `ARCH-08` (Secondary: `ARCH-03`) | **Topology Mode:** `IMPROPER_UNIFORM_PRIOR_EXCHANGE`
- **Originator & Earliest Documentation:** Maurice Kraitchik (1953)
- **Primary Sources:** Maurice Kraitchik (1953), *La mathématique des jeux (ou Récréations mathématiques)*, pp. 133-134 [`SRC-PRB-000080-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Two envelopes contain money; one has twice the other. You pick one and see amount X. The other has either 2X or X/2 with equal probability. Expected value is 1.25X, so you should always switch."*
- **Formal Expression:**
  $$E(\text{other} \mid X) = \frac{1}{2}(2X) + \frac{1}{2}\left(\frac{X}{2}\right) = \frac{5}{4}X > X \implies \text{Always Switch}$$
- **Conflict Signature:** Improper uniform prior across infinite interval producing perpetual expected utility increase
- **Resolution & Epistemic Status:** Mathematically resolved: An improper uniform prior on (0, infinity) violates Kolmogorov axioms. For any valid proper prior, P(2X | X) is not uniformly 1/2.

### 30. `DPA-PRB-000082`: Simpson's Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `PRB` | **Archetype:** `ARCH-16` (Secondary: `ARCH-08`) | **Topology Mode:** `WEIGHTED_CONTINGENCY_MARGINAL_REVERSAL`
- **Originator & Earliest Documentation:** Edward H. Simpson / Karl Pearson (1951)
- **Primary Sources:** Edward H. Simpson (1951), *The Interpretation of Interaction in Contingency Tables*, Vol. 13, No. 2, pp. 238-241 [`SRC-PRB-000082-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A statistical trend appears in several groups of data, but completely disappears or reverses when the groups are combined into an aggregate total."*
- **Formal Expression:**
  $$P(A \mid B, C) > P(A \mid \neg B, C) \land P(A \mid B, \neg C) > P(A \mid \neg B, \neg C) \quad \text{yet} \quad P(A \mid B) < P(A \mid \neg B)$$
- **Conflict Signature:** Directional reversal between marginal and conditional distributions due to confounding weights
- **Resolution & Epistemic Status:** Fully understood in causal inference: Judea Pearl's do-calculus and DAGs resolve whether to condition on C or use marginal distribution.

### 31. `DPA-DEC-000088`: Newcomb's Paradox
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `AXIOMATIC_DECISION_VIOLATION`
- **Discipline:** `DEC` | **Archetype:** `ARCH-11` | **Topology Mode:** `PREDICTIVE_CAUSAL_EVIDENTIAL_BIFURCATION`
- **Originator & Earliest Documentation:** William Newcomb / Robert Nozick (1969)
- **Primary Sources:** Robert Nozick (1969), *Newcomb's Problem and Two Principles of Choice*, pp. 114-146 [`SRC-DEC-000088-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Two boxes: Box A has $1,000; Box B has $1,000,000 or $0. An almost infallible predictor placed $1M in B if it predicted you take only B. Do you take both boxes or only B?"*
- **Formal Expression:**
  $$\text{Dominance}(2\text{-Box}) > \text{Dominance}(1\text{-Box}) \quad \text{vs.} \quad E(U \mid 1\text{-Box}) \gg E(U \mid 2\text{-Box})$$
- **Conflict Signature:** Divergence between causal dominance principle and evidential expected utility
- **Resolution & Epistemic Status:** Central foundational divide in modern decision theory: Causal Decision Theory (Gibbard & Harper, Lewis) favors 2-box; Evidential Decision Theory (Jeffrey) favors 1-box.

### 32. `DPA-DEC-000090`: Braess's Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `STRATEGIC_EQUILIBRIUM_TENSION`
- **Discipline:** `DEC` | **Archetype:** `ARCH-09` | **Topology Mode:** `DIRECTED_NETWORK_CONGESTION_FLOW`
- **Originator & Earliest Documentation:** Dietrich Braess (1968)
- **Primary Sources:** Dietrich Braess (1968), *Über ein Paradoxon aus der Verkehrsplanung*, Vol. 12, pp. 258-268 [`SRC-DEC-000090-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Adding a new road to a congested traffic network can increase the travel time for all drivers when each driver selfishly chooses the optimal route."*
- **Formal Expression:**
  $$G' = G \cup \{e\}, \quad \text{Cost}(e) \approx 0 \implies T_{\text{Nash}}(G') > T_{\text{Nash}}(G)$$
- **Conflict Signature:** Non-cooperative routing equilibrium degradation upon capacity enhancement
- **Resolution & Epistemic Status:** Mathematically proven: Nash equilibrium in non-cooperative routing games does not optimize socially optimal flow (Price of Anarchy).

### 33. `DPA-DEC-000095`: Arrow's Impossibility Theorem
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `DEC` | **Archetype:** `ARCH-16` | **Topology Mode:** `ORDINAL_WELFARE_AXIOM_IMPOSSIBILITY`
- **Originator & Earliest Documentation:** Kenneth J. Arrow (1951)
- **Primary Sources:** Kenneth J. Arrow (1951), *Social Choice and Individual Values*, Chapter 5: The General Possibility Theorem, pp. 46-60 [`SRC-DEC-000095-A`, Tier 2]
- **Historical / Canonical Formulation:** *"No ranked-voting electoral system can satisfy Unrestricted Domain, Non-Dictatorship, Pareto Efficiency, and Independence of Irrelevant Alternatives simultaneously."*
- **Formal Expression:**
  $$\forall F: \mathcal{L}^N \to \mathcal{L}, \quad (\text{Domain} \land \text{Pareto} \land \text{IIA}) \implies \exists i : F(P) = P_i \quad (\text{Dictator})$$
- **Conflict Signature:** Combinatorial impossibility of non-dictatorial ordinal preference aggregation
- **Resolution & Epistemic Status:** Proven theorem: Groundbreaking foundation of modern social choice theory (Nobel Prize in Economics 1972).

### 34. `DPA-DEC-000096`: The Tragedy of the Commons
- **Research Object Type:** `Established paradox` | **Consistency Regime:** `STRATEGIC_EQUILIBRIUM_TENSION`
- **Discipline:** `DEC` | **Archetype:** `ARCH-09` | **Topology Mode:** `SYMMETRIC_DOMINANT_DEFECTION_GAME`
- **Originator & Earliest Documentation:** William Forster Lloyd / Garrett Hardin (1833 / 1968)
- **Primary Sources:** Garrett Hardin (1968-12-13), *The Tragedy of the Commons*, Vol. 162, Issue 3859, pp. 1243-1248 [`SRC-DEC-000096-A`, Tier 2]
- **Historical / Canonical Formulation:** *"In a shared pasture open to all, each herdsman rationalizes adding another cow to capture +1 private profit while sharing only a fraction of the overgrazing degradation, destroying the commons."*
- **Formal Expression:**
  $$\Delta u_i(\text{add}) = +1, \quad \Delta C_i(\text{degradation}) = -\frac{1}{N} \implies \text{Nash} = \sum \text{overgraze} \implies \text{Total Utility} \to 0$$
- **Conflict Signature:** Asymmetry between private marginal gain and shared socialized degradation
- **Resolution & Epistemic Status:** Elinor Ostrom (Nobel Prize 2009): Common pool resources are successfully governed through localized community institutions and polycentric design principles without state coercion or complete privatization.

### 35. `DPA-DEC-000100`: The Centipede Game
- **Research Object Type:** `Established paradox` | **Consistency Regime:** `STRATEGIC_EQUILIBRIUM_TENSION`
- **Discipline:** `DEC` | **Archetype:** `ARCH-14` (Secondary: `ARCH-09`) | **Topology Mode:** `FINITE_HORIZON_BACKWARD_INDUCTION`
- **Originator & Earliest Documentation:** Robert W. Rosenthal (1981)
- **Primary Sources:** Robert W. Rosenthal (1981), *Games of Perfect Information, Predots and Subgame Perfection*, Vol. 10, Issue 3, pp. 133-140 [`SRC-DEC-000100-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Two players take turns choosing to continue or take the larger share of an escalating pile of money. Backward induction proves Player 1 must defect on turn 1, forfeiting massive mutual payoff."*
- **Formal Expression:**
  $$\text{SPE}(G_{\text{centipede}}) = (\text{Take}_1, \text{Take}_2) \implies \text{Payoff} = (1, 1) \quad \text{vs.} \quad \text{Cooperative Payoff} = (100, 100)$$
- **Conflict Signature:** Common knowledge of rationality forcing Pareto-ruinous immediate defection
- **Resolution & Epistemic Status:** Behavioral economics and epistemic game theory: Humans consistently cooperate for many rounds; slight perturbation in common knowledge of rationality sustains cooperative play.

---

## Part II — Sprint 2 Validated Extensions (Records 036–065)

All thirty records below were admitted through the Five-Stage Independent Validation Gate across Set Theory, Metaphysics, Probability, Epistemology, Logic, and Computation.

### 36. `DPA-MAT-000030`: Skolem's Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-UNCLASSIFIED` | **Topology Mode:** `UNCLASSIFIED_SINGLETON_MECHANISM`
- **Originator & Earliest Documentation:** Thoralf Skolem (1922 (Helsinki Congress) / 1923)
- **Primary Sources:** Thoralf Skolem (1923), *Einige Bemerkungen zur axiomatischen Begründung der Mengenlehre*, pp. 217-232 [`SRC-MAT-000030-A`, Tier 2]
- **Historical / Canonical Formulation:** *"If axiomatic set theory (ZFC) is consistent in first-order logic, it admits a model whose domain is countably infinite, even though ZFC proves the existence of uncountable sets."*
- **Formal Expression:**
  $$|\mathfrak{M}| = \aleph_0 \land \mathfrak{M} \models \exists x \, \neg \mathrm{Countable}(x) \iff \neg \exists f \in \mathfrak{M} \, (f: \mathbb{N}^{\mathfrak{M}} \xrightarrow{\sim} x)$$
- **Conflict Signature:** Model-theoretic non-categoricity separating internal uncountability from external meta-theoretic countability
- **Resolution & Epistemic Status:** Consistent mathematical theorem of first-order logic: 'uncountable' in M means no enumerating bijection is an element of M; the external enumeration lives in the metatheory. Overturned tentative ARCH-02 guess.

### 37. `DPA-MAT-000031`: Hausdorff Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-10` (Secondary: `ARCH-02`) | **Topology Mode:** `NON_AMENABLE_FREE_GROUP_ISOMETRY`
- **Originator & Earliest Documentation:** Felix Hausdorff (1914)
- **Primary Sources:** Felix Hausdorff (1914), *Grundzüge der Mengenlehre (Bemerkung über den Inhalt von Punktmengen)*, Anhang, pp. 469-472 [`SRC-MAT-000031-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Except for a countable set of points D, the unit sphere S^2 in R^3 can be partitioned into three disjoint sets A, B, C that are pairwise congruent via SO(3) rotations and where A is also congruent to B union C."*
- **Formal Expression:**
  $$S^2 \setminus D = A \sqcup B \sqcup C, \quad A \cong_{\mathrm{SO}(3)} B \cong_{\mathrm{SO}(3)} C \cong_{\mathrm{SO}(3)} (B \sqcup C)$$
- **Conflict Signature:** Free-group rotational orbit decomposition precluding finitely additive rotation-invariant measure on S^2
- **Resolution & Epistemic Status:** Proven theorem in ZFC: rules out any finitely additive SO(3)-invariant measure defined on all subsets of S^2; direct precursor to Banach–Tarski.

### 38. `DPA-MAT-000032`: Vitali's Non-Measurable Set Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-10` (Secondary: `ARCH-03`) | **Topology Mode:** `AMENABLE_QUOTIENT_SIGMA_OBSTRUCTION`
- **Originator & Earliest Documentation:** Giuseppe Vitali (1905)
- **Primary Sources:** Giuseppe Vitali (1905), *Sul problema della misura dei gruppi di punti di una retta*, pp. 1-5 [`SRC-MAT-000032-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Using the Axiom of Choice to pick one real number in [0,1] from each coset of R/Q yields a subset V whose countably infinite rational translates in [-1,1] cover [0,1] inside [-1,2], making any translation-invariant sigma-additive measure impossible."*
- **Formal Expression:**
  $$[0,1] \subseteq \bigsqcup_{q \in \mathbb{Q} \cap [-1,1]} (V + q) \subseteq [-1,2] \implies 1 \le \sum_{k=1}^\infty \mu(V) \le 3 \quad (\text{impossible for } \mu(V) \in [0,\infty])$$
- **Conflict Signature:** Quotient coset transversal obstructing countably additive translation-invariant measure on R
- **Resolution & Epistemic Status:** Proven theorem in ZFC: Vitali sets are non-Lebesgue measurable. Because (R,+) is abelian/amenable (Banach 1923), finitely additive invariant measure still exists on R^1, separating Vitali from Banach–Tarski.

### 39. `DPA-MAT-000101`: Mirimanoff's Paradox
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-02` (Secondary: `ARCH-01`) | **Topology Mode:** `WELL_FOUNDED_ORDINAL_RANK_TOTALITY`
- **Originator & Earliest Documentation:** Dmitry Mirimanoff (1917)
- **Primary Sources:** Dmitry Mirimanoff (1917), *Les antinomies de Russell et de Burali-Forti et le problème fondamental de la théorie des ensembles*, Vol. 19, pp. 37-52 [`SRC-MAT-000101-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Call a set 'ordinary' (well-founded) if it admits no infinite descending membership sequence x_0 ni x_1 ni x_2... Let W be the set of all ordinary sets. Then W has no infinite descending chain, so W is ordinary, whence W in W, producing W ni W ni W..."*
- **Formal Expression:**
  $$W = \{x \mid \neg \exists (x_k)_{k \in \mathbb{N}} \, (x \ni x_1 \ni x_2 \ni \dots)\} \implies (W \in W \leftrightarrow W \notin W)$$
- **Conflict Signature:** Well-founded rank totality generating infinite descending self-membership contradiction
- **Resolution & Epistemic Status:** Resolved in ZFC (with Axiom of Regularity / Foundation): the cumulative hierarchy V of all well-founded sets is a proper class, not a set.

### 40. `DPA-MAT-000102`: König's Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `MAT` | **Archetype:** `ARCH-01` (Secondary: `ARCH-02, ARCH-15`) | **Topology Mode:** `FINITE_DEFINABILITY_DIAGONALIZATION`
- **Originator & Earliest Documentation:** Julius König (1905)
- **Primary Sources:** Julius König (1905), *Über die Grundlagen der Mengenlehre und das Kontinuumproblem*, Vol. 61, Issue 1, pp. 156-160 [`SRC-MAT-000102-A`, Tier 2]
- **Historical / Canonical Formulation:** *"In any uncountable well-ordered set (such as a well-ordering of the continuum), only countably many elements can be finitely defined; thus the non-finitely-definable elements form a non-empty subset having a least element—defined in finitely many words by this very specification."*
- **Formal Expression:**
  $$\alpha_* = \min \{\alpha \in W \mid \neg \mathrm{FinDef}(\alpha)\} \implies \mathrm{FinDef}(\alpha_*) \land \neg \mathrm{FinDef}(\alpha_*)$$
- **Conflict Signature:** Well-ordered least-element selection diagonalizing over countable finite definability
- **Resolution & Epistemic Status:** Resolved via Tarski's undefinability of truth/definability within the object language: 'finitely definable in L' is only expressible in a strictly stronger metalanguage ML.

### 41. `DPA-MAT-000040`: Thomson's Lamp Supertask
- **Research Object Type:** `Thought experiment` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `MAT` | **Archetype:** `ARCH-03` | **Topology Mode:** `OSCILLATORY_DIVERGENT_SUPERTASK`
- **Originator & Earliest Documentation:** James F. Thomson (1954)
- **Primary Sources:** James F. Thomson (1954), *Tasks and Super-Tasks*, Vol. 15, No. 1, pp. 1-13 [`SRC-MAT-000040-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A reading lamp is switched ON at t=0, OFF at t=1/2, ON at t=1/4 remaining (t=3/4), OFF at t=7/8, and so forth. At t=1 minute, after infinitely many toggles, is the lamp ON or OFF?"*
- **Formal Expression:**
  $$t_n = 1 - 2^{-n}, \quad S(t_n) = \frac{1 + (-1)^n}{2} \implies \lim_{n \to \infty} S(t_n) \text{ does not exist at } t = 1$$
- **Conflict Signature:** Oscillatory binary sequence lacking Cesàro-independent topological limit at supertask completion
- **Resolution & Epistemic Status:** Clarified by Paul Benacerraf (1962): the supertask description specifies S(t) only for t < 1 and logically underdetermines S(1); no formal contradiction follows unless an unstated continuity axiom is imposed on a discontinuous toggle function.

### 42. `DPA-PHI-000063`: The Statue and the Clay
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHI` | **Archetype:** `ARCH-05` (Secondary: `ARCH-15`) | **Topology Mode:** `SYNCHRONIC_MODAL_COINCIDENCE`
- **Originator & Earliest Documentation:** Allan Gibbard (building on Aristotelian hylomorphism) (1975)
- **Primary Sources:** Allan Gibbard (1975), *Contingent Identity*, Vol. 4, No. 2, pp. 187-221 [`SRC-PHI-000063-A`, Tier 2]
- **Historical / Canonical Formulation:** *"A piece of clay (Lumpl) and a statue (Goliath) are created simultaneously by joining two clay halves already shaped as statue halves, and later shattered simultaneously. They occupy the exact same spacetime region and atoms, yet Lumpl could have survived flattening whereas Goliath could not."*
- **Formal Expression:**
  $$\forall t \, (\mathrm{Parts}(\mathrm{Lumpl}, t) = \mathrm{Parts}(\mathrm{Goliath}, t)) \land \Diamond \mathrm{Flattened}(\mathrm{Lumpl}) \land \neg \Diamond \mathrm{Flattened}(\mathrm{Goliath}) \vdash \mathrm{Lumpl} \neq \mathrm{Goliath}$$
- **Conflict Signature:** Synchronic spatiotemporal coincidence colliding with modal persistence indiscernibility
- **Resolution & Epistemic Status:** Debated across metaphysics: Contingent identity / counterpart theory (Gibbard 1975, Lewis), Dualist co-location / constitution-is-not-identity (Wiggins, Fine), Mereological nihilism.

### 43. `DPA-PHI-000064`: The Paradox of the 1,001 Cats
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHI` | **Archetype:** `ARCH-05` (Secondary: `ARCH-04`) | **Topology Mode:** `EXTENSIONAL_BOUNDARY_MULTIPLICITY`
- **Originator & Earliest Documentation:** Peter T. Geach / Peter Unger (1980)
- **Primary Sources:** Peter Thomas Geach (1980), *Reference and Generality: An Examination of Some Medieval and Modern Theories (3rd ed.)*, pp. 215-218 [`SRC-PHI-000064-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Tibbles the cat sits on a mat with 1,000 loose hairs h_1...h_1000. Let c be the whole mass including all 1,000 hairs, and c_i be c minus hair h_i. Each c_i equally qualifies as a cat, and no two c_i are identical, implying at least 1,001 cats sit on the mat."*
- **Formal Expression:**
  $$\forall i \in \{1,\dots,1000\}, \, \mathrm{Cat}(c \setminus \{h_i\}) \land (i \neq j \implies c_i \neq c_j) \vdash |\{x \mid \mathrm{Cat}(x) \land \mathrm{OnMat}(x)\}| \ge 1001$$
- **Conflict Signature:** Extensional mereological boundary multiplicity inflating object counts from one to thousands
- **Resolution & Epistemic Status:** Debated: Supervaluationism over admissible precisifications (Lewis 1993: 'almost-identity' counting), epistemicism (one unknown exact boundary), relative identity (Geach).

### 44. `DPA-PHI-000066`: The Swampman Thought Experiment
- **Research Object Type:** `Thought experiment` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHI` | **Archetype:** `ARCH-UNCLASSIFIED` (Secondary: `ARCH-05`) | **Topology Mode:** `UNCLASSIFIED_SINGLETON_MECHANISM`
- **Originator & Earliest Documentation:** Donald Davidson (1987)
- **Primary Sources:** Donald Davidson (1987-01-01), *Knowing One's Own Mind*, Vol. 60, No. 3, pp. 441-458 [`SRC-PHI-000066-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Lightning vaporizes Davidson in a swamp while simultaneously rearranging a dead tree's molecules by sheer quantum accident into an exact physical replica (Swampman). Swampman walks out, speaks fluent English sounds, and greets Davidson's friends—yet has never causally interacted with anything."*
- **Formal Expression:**
  $$\mathrm{MicroIdentical}(\mathrm{Swampman}, \mathrm{Davidson}) \land \mathrm{CausalHistory}(\mathrm{Swampman}) = \emptyset \implies \neg \mathrm{HasThoughts}(\mathrm{Swampman}) \text{ vs. Narrow Supervenience}$$
- **Conflict Signature:** Causal-historical semantic externalism colliding with narrow physical supervenience of mental content
- **Resolution & Epistemic Status:** Active divide in philosophy of mind: Externalists/teleosemanticists (Davidson 1987, Millikan) deny Swampman intentional thoughts initially; Narrow-content theorists and phenomenal intentionality theorists reject historical externalism.

### 45. `DPA-MAT-000043`: Zeno's Dichotomy Paradox
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `MAT` | **Archetype:** `ARCH-03` | **Topology Mode:** `CONVERGENT_GEOMETRIC_SUPERTASK`
- **Originator & Earliest Documentation:** Zeno of Elea (c. 450 BCE) *(Fragmentary transmission; attribution confidence = 0.90)*
- **Primary Sources:** Aristotle (-0350), *Physica (Physics)*, Book VI, Chapter 9, 239b11-14 [`SRC-MAT-000043-A`, Tier 3]
- **Historical / Canonical Formulation:** *"That which is in locomotion must arrive at the half-way stage before it arrives at the goal, and before that at the quarter-way stage, ad infinitum, so motion can neither start nor finish."*
- **Formal Expression:**
  $$d = \sum_{n=1}^{\infty} \frac{d}{2^n} = d \quad \text{vs.} \quad \mathrm{card}(\{[d(1-2^{-n+1}), d(1-2^{-n})]\}_{n \in \mathbb{N}}) = \aleph_0$$
- **Conflict Signature:** Countable recursive bisection supertask vs finite convergent geometric sum
- **Resolution & Epistemic Status:** Mathematically resolved via convergent geometric series Sum_{n=1}^inf 2^{-n} = 1 and measure theory; philosophically studied in supertask kinematics.

### 46. `DPA-MAT-000044`: Zeno's Arrow Paradox
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `MAT` | **Archetype:** `ARCH-03` | **Topology Mode:** `DURATIONLESS_INSTANT_LOCUS`
- **Originator & Earliest Documentation:** Zeno of Elea (c. 450 BCE) *(Fragmentary transmission; attribution confidence = 0.90)*
- **Primary Sources:** Aristotle (-0350), *Physica (Physics)*, Book VI, Chapter 9, 239b5-9, 239b30-33 [`SRC-MAT-000044-A`, Tier 3]
- **Historical / Canonical Formulation:** *"If everything when it occupies an equal space is at rest, and if that which is in locomotion is always occupying such a space at any durationless moment, the flying arrow is therefore motionless."*
- **Formal Expression:**
  $$\forall t_0 \in [a,b], \, \Delta x(\{t_0\}) = 0 \quad \text{vs.} \quad v(t_0) = \lim_{\Delta t \to 0} \frac{x(t_0 + \Delta t) - x(t_0)}{\Delta t} \neq 0$$
- **Conflict Signature:** Durationless instantaneous rest locus vs neighborhood differential velocity
- **Resolution & Epistemic Status:** Resolved in standard Weierstrassian calculus ('at-at' theory of motion, Russell 1903): motion is a functional mapping t -> x(t) across open neighborhoods, not an intrinsic property of isolated durationless instants.

### 47. `DPA-PRB-000077`: Bertrand's Box Paradox
- **Research Object Type:** `Probability puzzle` | **Consistency Regime:** `PROBABILISTIC_CONDITIONING`
- **Discipline:** `PRB` | **Archetype:** `ARCH-08` | **Topology Mode:** `DISCRETE_PROTOCOL_POSTERIOR_ASYMMETRY`
- **Originator & Earliest Documentation:** Joseph Bertrand (1889)
- **Primary Sources:** Joseph Bertrand (1889), *Calcul des probabilités*, Chapter 1, Section 2, pp. 2-3 [`SRC-PRB-000077-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Three identical chests have two drawers each: Chest 1 has two gold coins, Chest 2 has two silver coins, Chest 3 has one gold and one silver. One chest is chosen at random and one drawer opened reveals a gold coin. What is the probability the other drawer holds gold?"*
- **Formal Expression:**
  $$P(\text{Chest}_{GG} \mid G_1) = \frac{P(G_1 \mid \text{Chest}_{GG}) P(\text{Chest}_{GG})}{P(G_1)} = \frac{1 \cdot (1/3)}{1/2} = \frac{2}{3} \neq \frac{1}{2}$$
- **Conflict Signature:** Equiprobability illusion over remaining boxes ignoring 2:1 drawer-level likelihood ratio
- **Resolution & Epistemic Status:** Mathematically resolved: three equally likely gold drawers exist (two in GG, one in GS), so two out of three belong to the double-gold chest (2/3).

### 48. `DPA-PRB-000079`: The Three Prisoners Problem
- **Research Object Type:** `Probability puzzle` | **Consistency Regime:** `PROBABILISTIC_CONDITIONING`
- **Discipline:** `PRB` | **Archetype:** `ARCH-08` | **Topology Mode:** `DISCRETE_PROTOCOL_POSTERIOR_ASYMMETRY`
- **Originator & Earliest Documentation:** Martin Gardner (October 1959)
- **Primary Sources:** Martin Gardner (1959-10-01), *Mathematical Games: Problems Involving Questions of Probability and Ambiguity*, Vol. 201, No. 4, pp. 174-182 [`SRC-PRB-000079-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Three prisoners A, B, C learn that one has been pardoned and two will be executed. A begs the honest warden to name one of {B, C} who will be executed (flipping a fair coin if A is pardoned). The warden names B. Does A's survival probability rise from 1/3 to 1/2?"*
- **Formal Expression:**
  $$P(\text{Pardon}_A \mid W_B) = \frac{(1/2)(1/3)}{1/2} = \frac{1}{3}, \quad P(\text{Pardon}_C \mid W_B) = \frac{1 \cdot (1/3)}{1/2} = \frac{2}{3}$$
- **Conflict Signature:** Asymmetric warden-naming protocol concentrating 2/3 survival posterior onto unmentioned prisoner C
- **Resolution & Epistemic Status:** Mathematically resolved: A remains at 1/3 while C rises to 2/3; strictly isomorphic to the Monty Hall Problem.

### 49. `DPA-PRB-000083`: Berkson's Paradox
- **Research Object Type:** `Probability puzzle` | **Consistency Regime:** `PROBABILISTIC_CONDITIONING`
- **Discipline:** `PRB` | **Archetype:** `ARCH-08` (Secondary: `ARCH-16`) | **Topology Mode:** `CAUSAL_COLLIDER_SELECTION_BIAS`
- **Originator & Earliest Documentation:** Joseph Berkson (1946)
- **Primary Sources:** Joseph Berkson (1946-06-01), *Limitations of the Application of Fourfold Table Analysis to Hospital Data*, Vol. 2, No. 3, pp. 47-53 [`SRC-PRB-000083-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Two diseases X and Y that are completely independent in the general population appear negatively correlated among hospitalized patients simply because having either X or Y suffices for hospital admission."*
- **Formal Expression:**
  $$X \perp Y \land Z = (X \lor Y) \implies P(X \mid Y, Z) = P(X) < \frac{P(X)}{P(X \lor Y)} = P(X \mid Z)$$
- **Conflict Signature:** Causal collider conditioning inducing spurious negative association between independent causes
- **Resolution & Epistemic Status:** Mathematically resolved in epidemiology and Judea Pearl's causal DAG framework: conditioning on a common effect (collider Z) opens a non-causal path X -> Z <- Y.

### 50. `DPA-PRB-000084`: St. Petersburg Paradox
- **Research Object Type:** `Probability puzzle` | **Consistency Regime:** `AXIOMATIC_DECISION_VIOLATION`
- **Discipline:** `PRB` | **Archetype:** `ARCH-19` (Secondary: `ARCH-03`) | **Topology Mode:** `UNBOUNDED_MONETARY_EXPECTATION_SERIES`
- **Originator & Earliest Documentation:** Nicolaus Bernoulli / Daniel Bernoulli (1713 (Nicolaus) / 1738 (Daniel))
- **Primary Sources:** Nicolaus Bernoulli (in Pierre Rémond de Montmort) (1713), *Essay d'analyse sur les jeux de hazard (2nd ed.)*, Letter of 9 September 1713, p. 402 [`SRC-PRB-000084-A`, Tier 2]; Daniel Bernoulli (1738), *Specimen theoriae novae de mensura sortis*, Vol. 5 (1730-1731, pub. 1738), pp. 175-192 [`SRC-PRB-000084-B`, Tier 2]
- **Historical / Canonical Formulation:** *"Peter tosses a fair coin repeatedly until Heads first appears on toss k, paying Paul 2^k ducats. The expected monetary value is 1 + 1 + 1 + ... = infinity, yet no sensible person would pay more than a modest finite sum to enter."*
- **Formal Expression:**
  $$E[X] = \sum_{k=1}^{\infty} 2^{-k} \cdot 2^k = \infty \quad \text{vs.} \quad E[\ln(w_0 + 2^k)] = \sum_{k=1}^{\infty} 2^{-k} \ln(w_0 + 2^k) < \infty$$
- **Conflict Signature:** Divergent linear monetary expectation colliding with bounded rational willingness-to-pay
- **Resolution & Epistemic Status:** Catalyzed Daniel Bernoulli's (1738) diminishing marginal utility (log utility); note Menger (1934) showed unbounded utility functions recreate super-St. Petersburg lotteries unless utility itself is bounded.

### 51. `DPA-PRB-000085`: The Sleeping Beauty Problem
- **Research Object Type:** `Probability puzzle` | **Consistency Regime:** `PROBABILISTIC_CONDITIONING`
- **Discipline:** `PRB` | **Archetype:** `ARCH-08` (Secondary: `ARCH-15`) | **Topology Mode:** `CENTERED_INDEXICAL_CREDENCE_SPLIT`
- **Originator & Earliest Documentation:** Arnold Zuboff / Adam Elga (1990 (Zuboff) / 2000 (Elga))
- **Primary Sources:** Adam Elga (2000-04-01), *Self-locating Belief and the Sleeping Beauty Problem*, Vol. 60, No. 2, pp. 143-147 [`SRC-PRB-000085-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Researchers put Sleeping Beauty to sleep Sunday and toss a fair coin. If Heads, they wake her Monday only; if Tails, they wake her Monday, erase her memory of Monday via amnesia drug, and wake her again Tuesday. Upon awakening, what credence should she assign to Heads: 1/2 or 1/3?"*
- **Formal Expression:**
  $$P_{\mathrm{Halfer}}(H \mid \text{Awake}) = \frac{1}{2} \quad \text{vs.} \quad P_{\mathrm{Thirder}}(H \mid \text{Awake}_{\text{now}}) = \frac{1}{3}$$
- **Conflict Signature:** Indexical self-locating credence split between uncentered reflection (1/2) and centered awakening frequency (1/3)
- **Resolution & Epistemic Status:** Actively debated in formal epistemology: Thirders (Elga 2000) condition over three centered worlds {(H,Mon),(T,Mon),(T,Tue)}; Halfers (Lewis 2001) uphold Reflection since Beauty knew on Sunday she would wake at least once.

### 52. `DPA-DEC-000092`: Allais Paradox
- **Research Object Type:** `Established paradox` | **Consistency Regime:** `AXIOMATIC_DECISION_VIOLATION`
- **Discipline:** `DEC` | **Archetype:** `ARCH-19` | **Topology Mode:** `OBJECTIVE_RISK_INDEPENDENCE_VIOLATION`
- **Originator & Earliest Documentation:** Maurice Allais (1953)
- **Primary Sources:** Maurice Allais (1953-10-01), *Le comportement de l'homme rationnel devant le risque: critique des postulats et axiomes de l'école américaine*, Vol. 21, No. 4, pp. 503-546 [`SRC-DEC-000092-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Presented with Gamble 1A ($1M certain) vs 1B (10% $5M, 89% $1M, 1% $0), people strictly prefer 1A; yet presented with 2A (11% $1M, 89% $0) vs 2B (10% $5M, 90% $0), the same people strictly prefer 2B, violating expected utility."*
- **Formal Expression:**
  $$u(1) > 0.10 u(5) + 0.89 u(1) + 0.01 u(0) \iff 0.11 u(1) + 0.89 u(0) > 0.10 u(5) + 0.90 u(0) \quad (\text{contradicted by } 2B \succ 2A)$$
- **Conflict Signature:** Objective risk certainty effect violating von Neumann–Morgenstern Independence linearity
- **Resolution & Epistemic Status:** Foundational driver of non-expected utility theories: Kahneman & Tversky's Prospect Theory (probability weighting) and Quiggin's Rank-Dependent Expected Utility.

### 53. `DPA-DEC-000093`: Ellsberg Paradox
- **Research Object Type:** `Established paradox` | **Consistency Regime:** `AXIOMATIC_DECISION_VIOLATION`
- **Discipline:** `DEC` | **Archetype:** `ARCH-19` | **Topology Mode:** `KNIGHTIAN_AMBIGUITY_NON_ADDITIVE_PRIOR`
- **Originator & Earliest Documentation:** Daniel Ellsberg (1961)
- **Primary Sources:** Daniel Ellsberg (1961-11-01), *Risk, Ambiguity, and the Savage Axioms*, Vol. 75, No. 4, pp. 643-669 [`SRC-DEC-000093-A`, Tier 2]
- **Historical / Canonical Formulation:** *"An urn holds 30 red balls and 60 balls that are black or yellow in unknown proportion. Decision-makers strictly prefer betting on Red over Black (known 1/3 vs ambiguous), yet strictly prefer betting on Black-or-Yellow over Red-or-Yellow (known 2/3 vs ambiguous)."*
- **Formal Expression:**
  $$f_R \succ f_B \implies P(R) > P(B), \quad \text{while} \quad f_{B \cup Y} \succ f_{R \cup Y} \implies P(B) + P(Y) > P(R) + P(Y) \implies P(B) > P(R)$$
- **Conflict Signature:** Knightian ambiguity aversion precluding any additive subjective probability representation
- **Resolution & Epistemic Status:** Resolved via non-additive Choquet expected utility (Schmeidler 1989) and Maxmin Expected Utility with multiple priors (Gilboa & Schmeidler 1989).

### 54. `DPA-PHI-000074`: The Raven Paradox
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHI` | **Archetype:** `ARCH-20` | **Topology Mode:** `CONTRAPOSITIVE_EQUIVALENCE_CONFIRMATION`
- **Originator & Earliest Documentation:** Carl G. Hempel (1945)
- **Primary Sources:** Carl G. Hempel (1945-01-01), *Studies in the Logic of Confirmation (I.)*, New Series, Vol. 54, No. 213, pp. 1-26 [`SRC-PHI-000074-A`, Tier 2]
- **Historical / Canonical Formulation:** *"'All ravens are black' is logically equivalent to 'All non-black things are non-ravens.' Since observing a non-black non-raven (such as a white shoe) confirms the latter, equivalence entails that observing a white shoe indoors confirms that all ravens are black."*
- **Formal Expression:**
  $$(\forall x \, (Rx \to Bx)) \equiv (\forall x \, (\neg Bx \to \neg Rx)) \land \mathrm{Conf}(\neg Ba \land \neg Ra, \forall x (\neg Bx \to \neg Rx)) \vdash \mathrm{Conf}(\neg Ba \land \neg Ra, \forall x (Rx \to Bx))$$
- **Conflict Signature:** Contrapositive syntactic equivalence allowing arbitrary non-instances to confirm universal empirical laws
- **Resolution & Epistemic Status:** Bayesian confirmation resolution (Good, Maher, Fitelson): in our universe |~B| >> |R|, so observing a non-black non-raven provides minuscule but strictly positive Bayesian confirmation P(H|E) = P(H) + epsilon; Hempel himself accepted positive confirmation while diagnosing the illusion as unauthorized background knowledge.

### 55. `DPA-PHI-000075`: Goodman's New Riddle of Induction
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `PHI` | **Archetype:** `ARCH-20` (Secondary: `ARCH-15`) | **Topology Mode:** `TIME_INDEXED_NON_PROJECTIBLE_PREDICATE`
- **Originator & Earliest Documentation:** Nelson Goodman (1955)
- **Primary Sources:** Nelson Goodman (1955), *Fact, Fiction, and Forecast*, Chapter III: The New Riddle of Induction, pp. 72-81 [`SRC-PHI-000075-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Define 'grue' as applying to all things examined before future time t_0 just in case they are green, and to other things just in case they are blue. Every emerald examined before t_0 is both green and grue, giving equal enumerative inductive support to 'all emeralds after t_0 are blue.'"*
- **Formal Expression:**
  $$\mathrm{Grue}(x) \iff ((t(x) < t_0 \land \mathrm{Green}(x)) \lor (t(x) \ge t_0 \land \mathrm{Blue}(x))) \implies \forall e \in E_{<t_0}, \, \mathrm{Green}(e) \land \mathrm{Grue}(e)$$
- **Conflict Signature:** Time-indexed non-projectible predicate underdetermining inductive law projection
- **Resolution & Epistemic Status:** Goodman's linguistic entrenchment theory; natural-kind metaphysics (Lewis); Bayesian nonuniform priors / Kolmogorov minimum description length.

### 56. `DPA-PHI-000072`: The Lottery Paradox
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `PHI` | **Archetype:** `ARCH-18` (Secondary: `ARCH-08`) | **Topology Mode:** `LOCKEAN_CONJUNCTIVE_CLOSURE_FAILURE`
- **Originator & Earliest Documentation:** Henry E. Kyburg Jr. (1961)
- **Primary Sources:** Henry E. Kyburg Jr. (1961), *Probability and the Logic of Rational Belief*, Chapter 10, p. 197 [`SRC-PHI-000072-A`, Tier 2]
- **Historical / Canonical Formulation:** *"In a fair 1,000,000-ticket lottery with one guaranteed winner, it is rational to accept 'Ticket i will lose' (p = 0.999999) for each i = 1...1,000,000. Yet conjoining all 1,000,000 accepted beliefs entails 'No ticket wins,' contradicting certainty that one ticket wins."*
- **Formal Expression:**
  $$\forall i \in \{1,\dots,N\}, \, P(\neg W_i) = 1 - \frac{1}{N} \ge t \implies B(\neg W_i) \vdash B\left(\bigwedge_{i=1}^N \neg W_i\right) \land B\left(\bigvee_{i=1}^N W_i\right) \vdash \bot$$
- **Conflict Signature:** Lockean high-probability acceptance threshold colliding with deductive conjunctive closure
- **Resolution & Epistemic Status:** Requires rejecting either Lockean threshold sufficiency (Williamson: knowledge/belief requires normic support or p=1), or multi-premise conjunctive closure (Kyburg 1961, Foley), or contextualizing thresholds (Leitgeb's stability theory).

### 57. `DPA-PHI-000073`: The Preface Paradox
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `PHI` | **Archetype:** `ARCH-18` | **Topology Mode:** `LOCKEAN_CONJUNCTIVE_CLOSURE_FAILURE`
- **Originator & Earliest Documentation:** David C. Makinson (1965)
- **Primary Sources:** D. C. Makinson (1965-06-01), *The Paradox of the Preface*, Vol. 25, No. 6, pp. 205-207 [`SRC-PHI-000073-A`, Tier 2]
- **Historical / Canonical Formulation:** *"An academic author has strong independent evidence for every factual assertion s_1...s_n in a lengthy monograph, rationally believing each one. Yet aware of universal human fallibility, in the preface the author rationally believes ~(s_1 & ... & s_n)—rendering the total belief set logically inconsistent."*
- **Formal Expression:**
  $$\{B(s_1), \dots, B(s_n), B(\neg(s_1 \land \dots \land s_n))\} \vdash B(s_1 \land \dots \land s_n) \land B(\neg(s_1 \land \dots \land s_n))$$
- **Conflict Signature:** Reflective epistemic fallibilism colliding with deductive conjunctive closure over accepted claims
- **Resolution & Epistemic Status:** Supports epistemic dialetheism/non-adjunctive belief revision (Makinson 1965, Christensen 2004: rational full belief need not be deductively consistent across large sets).

### 58. `DPA-LOG-000019`: Fitch's Paradox of Knowability
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `LOG` | **Archetype:** `ARCH-15` (Secondary: `ARCH-01`) | **Topology Mode:** `MODAL_EPISTEMIC_OMNISCIENCE_COLLAPSE`
- **Originator & Earliest Documentation:** Frederic B. Fitch / Alonzo Church (1945 (Church referee report) / 1963 (Fitch publication))
- **Primary Sources:** Frederic B. Fitch (1963-06-01), *A Logical Analysis of Some Value Concepts*, Vol. 28, No. 2, pp. 135-142 (Theorem 5) [`SRC-LOG-000019-A`, Tier 2]
- **Historical / Canonical Formulation:** *"In bimodal epistemic logic, the modest verificationist thesis 'Every truth is possibly known' (p -> Diamond K p) entails the extreme omniscience thesis 'Every truth is already actually known' (p -> K p)."*
- **Formal Expression:**
  $$\forall q (q \to \Diamond K q), \text{ let } q = (p \land \neg K p) \implies \Diamond K(p \land \neg K p) \implies \Diamond(K p \land \neg K p) \implies \bot \vdash \forall p (p \to K p)$$
- **Conflict Signature:** Modal epistemic knowability collapsing into actual omniscience via Moorean unknown-truth substitution
- **Resolution & Epistemic Status:** Rigorous modal-epistemic theorem: anti-realists respond via intuitionistic logic rejecting double-negation elimination (Dummett, Tennant's Cartesian restriction to consistent propositions).

### 59. `DPA-LOG-000020`: Moore's Paradox
- **Research Object Type:** `Philosophical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `LOG` | **Archetype:** `ARCH-15` | **Topology Mode:** `MODAL_EPISTEMIC_OMNISCIENCE_COLLAPSE`
- **Originator & Earliest Documentation:** G. E. Moore (1942)
- **Primary Sources:** G. E. Moore (1942), *A Reply to My Critics (in The Philosophy of G. E. Moore)*, p. 543 [`SRC-LOG-000020-A`, Tier 2]
- **Historical / Canonical Formulation:** *"To say 'I went to the pictures last Tuesday, but I don't believe that I did' (p & ~B_i p) is absurd to assert or believe, even though what is asserted may quite easily be true."*
- **Formal Expression:**
  $$\Diamond(p \land \neg B_i p) \quad \text{yet} \quad B_i(p \land \neg B_i p) \vdash B_i p \land B_i \neg B_i p \vdash B_i \bot$$
- **Conflict Signature:** Truth-consistent conjunction becoming doxastically self-defeating under first-person belief or assertion
- **Resolution & Epistemic Status:** Resolved via Hintikka's (1962) doxastic logic (Moore sentences are 'doxastically indefensible') and speech-act theory (knowledge/belief norm of assertion).

### 60. `DPA-LOG-000015`: Richard's Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `LOG` | **Archetype:** `ARCH-01` (Secondary: `ARCH-15`) | **Topology Mode:** `FINITE_DEFINABILITY_DIAGONALIZATION`
- **Originator & Earliest Documentation:** Jules Richard (1905)
- **Primary Sources:** Jules Richard (1905-06-30), *Les principes des mathématiques et le problème des ensembles*, Vol. 16, p. 541 [`SRC-LOG-000015-A`, Tier 2]
- **Historical / Canonical Formulation:** *"Order alphabetically and by length all finite French phrases that define a real number in (0,1), forming sequence E_1, E_2... Construct real number N whose n-th decimal digit alters the n-th digit of E_n. This finite French paragraph defines N, so N = E_k, yet N differs from E_k in the k-th place."*
- **Formal Expression:**
  $$d_n(N) = \mathrm{alter}(d_n(E_n)) \land N = \mathrm{Denote}(\ulcorner \text{this definition} \urcorner) = E_k \implies d_k(N) \neq d_k(N)$$
- **Conflict Signature:** Cantorian diagonalization over finitely definable real numbers self-refuting its own enumeration membership
- **Resolution & Epistemic Status:** Resolved by separating object-language arithmetic definitions from meta-linguistic semantic satisfaction (Poincaré 1906, Tarski 1935); directly inspired Gödel (1931) and Turing (1936).

### 61. `DPA-LOG-000018`: Quine's Paradox
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `ANTINOMY_INCONSISTENT`
- **Discipline:** `LOG` | **Archetype:** `ARCH-01` | **Topology Mode:** `MONADIC_TRUTH_SATISFACTION_DIAGONAL`
- **Originator & Earliest Documentation:** Willard Van Orman Quine (1962)
- **Primary Sources:** W. V. Quine (1962-04-01), *Paradox*, Vol. 206, No. 4, pp. 84-96 [`SRC-LOG-000018-A`, Tier 2]
- **Historical / Canonical Formulation:** *"'Yields falsehood when preceded by its quotation' yields falsehood when preceded by its quotation."*
- **Formal Expression:**
  $$Q = \text{'yields falsehood when preceded by its quotation'}, \quad S = \ulcorner Q \urcorner \frown Q \implies (T(\ulcorner S \urcorner) \leftrightarrow \neg T(\ulcorner S \urcorner))$$
- **Conflict Signature:** Indexical-free syntactic self-quotation reproducing monadic truth-predicate diagonal negation
- **Resolution & Epistemic Status:** Demonstrates that banning demonstrative indexicals ('this sentence') or circular definitions cannot block the Liar, because Gödelian syntactic substitution suffices; requires Tarskian hierarchy or non-classical truth theories.

### 62. `DPA-LOG-000021`: Carroll's What the Tortoise Said to Achilles
- **Research Object Type:** `Logical paradox` | **Consistency Regime:** `METAPHYSICAL_OR_EPISTEMIC_TENSION`
- **Discipline:** `LOG` | **Archetype:** `ARCH-UNCLASSIFIED` | **Topology Mode:** `UNCLASSIFIED_SINGLETON_MECHANISM`
- **Originator & Earliest Documentation:** Lewis Carroll (Charles Lutwidge Dodgson) (April 1895)
- **Primary Sources:** Lewis Carroll (Charles L. Dodgson) (1895-04-01), *What the Tortoise Said to Achilles*, New Series, Vol. 4, No. 14, pp. 278-280 [`SRC-LOG-000021-A`, Tier 2]
- **Historical / Canonical Formulation:** *"The Tortoise accepts Euclid's premises A and B ('If A and B are true, Z must be true'), yet declines to accept Z until Achilles writes down C ('If A and B and (if A and B then Z) are true, Z must be true') as a premise—generating an infinite regress of hypothetical premises without ever detaching Z."*
- **Formal Expression:**
  $$\Gamma_0 = \{A, A \to Z\}, \quad \Gamma_{k+1} = \Gamma_k \cup \left\{\big(\bigwedge \Gamma_k\big) \to Z\right\} \implies \bigcup_{k=0}^\infty \Gamma_k \text{ never detaches } Z \text{ without Modus Ponens}$$
- **Conflict Signature:** Infinite metalogical regress triggered by reducing Modus Ponens detachment to an axiomatic premise
- **Resolution & Epistemic Status:** Foundational lesson of modern proof theory (Russell 1903, Ryle 1949, Gentzen): formal systems require at least one primitive rule of inference ('knowing how') irreducible to static axioms ('knowing that'). Held as ARCH-UNCLASSIFIED singleton.

### 63. `DPA-CMP-000103`: Turing's Halting Problem
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `CMP` | **Archetype:** `ARCH-17` (Secondary: `ARCH-01`) | **Topology Mode:** `DIAGONAL_UNDECIDABILITY_REDUCTIO`
- **Originator & Earliest Documentation:** Alan M. Turing / Martin Davis (1936 (Turing) / 1958 (Davis halting formulation))
- **Primary Sources:** Alan M. Turing (1936-11-12), *On Computable Numbers, with an Application to the Entscheidungsproblem*, Series 2, Vol. 42, Part 3-4, pp. 230-265 (Section 8) [`SRC-CMP-000103-A`, Tier 2]; Martin Davis (1958), *Computability and Unsolvability*, Chapter 5, Section 2, p. 70 [`SRC-CMP-000103-B`, Tier 2]
- **Historical / Canonical Formulation:** *"Suppose a total computable decider H(<M>, x) determines whether arbitrary program M halts on input x. Construct spoiler program D(<M>) that loops forever if H(<M>, <M>) says 'halts' and halts if H says 'loops.' Feeding D its own code <D> forces D(<D>) to halt iff it loops forever."*
- **Formal Expression:**
  $$D(\langle M \rangle) = \begin{cases} \uparrow & \text{if } H(\langle M \rangle, \langle M \rangle) = 1 \\ \downarrow & \text{if } H(\langle M \rangle, \langle M \rangle) = 0 \end{cases} \implies (D(\langle D \rangle)\downarrow \iff D(\langle D \rangle)\uparrow) \vdash \neg \exists \text{ computable } H$$
- **Conflict Signature:** Diagonal self-application reductio proving recursive undecidability of program termination
- **Resolution & Epistemic Status:** Rigorous cornerstone theorem of computability theory (NOT an inconsistency): the reductio refutes the existence of total computable H, proving the halting set K is recursively enumerable (Sigma^0_1) but not computable.

### 64. `DPA-CMP-000104`: Gödel's First Incompleteness Theorem
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `CMP` | **Archetype:** `ARCH-17` (Secondary: `ARCH-01`) | **Topology Mode:** `DIAGONAL_UNDECIDABILITY_REDUCTIO`
- **Originator & Earliest Documentation:** Kurt Gödel (1931)
- **Primary Sources:** Kurt Gödel (1931), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*, Vol. 38, Issue 1, pp. 173-198 [`SRC-CMP-000104-A`, Tier 2]
- **Historical / Canonical Formulation:** *"In any consistent, effectively axiomatized formal system T capable of expressing elementary arithmetic, Gödel numbering constructs an arithmetical sentence G_T equivalent to 'G_T is not provable in T'—proving T is incomplete."*
- **Formal Expression:**
  $$T \vdash G_T \leftrightarrow \neg \mathrm{Prov}_T(\ulcorner G_T \urcorner) \implies (\mathrm{Con}(T) \implies T \nvdash G_T) \land (\omega\text{-}\mathrm{Con}(T) \implies T \nvdash \neg G_T)$$
- **Conflict Signature:** Diagonalization of syntactic provability converting Liar self-reference into formal incompleteness
- **Resolution & Epistemic Status:** Rigorous metamathematical theorem (NOT an inconsistency): Gödel explicitly noted the analogy to the Liar and Richard's Paradox, escaping contradiction because arithmetical truth T(x) is undefinable whereas syntactic provability Prov_T(x) is definable and strictly weaker than truth.

### 65. `DPA-CMP-000105`: Löb's Theorem
- **Research Object Type:** `Mathematical paradox or counterintuitive theorem` | **Consistency Regime:** `LIMITATIVE_THEOREM_CONSISTENT`
- **Discipline:** `CMP` | **Archetype:** `ARCH-17` (Secondary: `ARCH-01`) | **Topology Mode:** `MODAL_PROVABILITY_REFLECTION`
- **Originator & Earliest Documentation:** Martin Hugo Löb (1955)
- **Primary Sources:** M. H. Löb (1955-06-01), *Solution of a Problem of Leon Henkin*, Vol. 20, No. 2, pp. 115-118 [`SRC-CMP-000105-A`, Tier 2]
- **Historical / Canonical Formulation:** *"In Peano Arithmetic (or any theory T satisfying Hilbert–Bernays–Löb derivability conditions), if T proves 'If phi is provable in T, then phi is true' (Prov_T(code(phi)) -> phi), then T already proves phi outright!"*
- **Formal Expression:**
  $$T \vdash L \leftrightarrow (\mathrm{Prov}_T(\ulcorner L \urcorner) \to \phi) \implies \Big(T \vdash (\mathrm{Prov}_T(\ulcorner \phi \urcorner) \to \phi) \implies T \vdash \phi\Big)$$
- **Conflict Signature:** Arithmetized Curry conditional restricting formal soundness reflection to already-provable sentences
- **Resolution & Epistemic Status:** Rigorous theorem of provability logic GL (NOT an inconsistency): resolves Leon Henkin's (1952) question (a Henkin sentence asserting its own provability IS provable) and yields Gödel's Second Incompleteness Theorem upon setting phi = bot.

---

## Part III — Quarantined Disputed Candidates & Rejected Negative Controls

### 3.1 Quarantined Disputed Records (`01_CORPUS/disputed_candidates.jsonl`)

#### `DISP-001` / `DPA-LOG-000017`: Protagoras vs. Euathlus (The Court Paradox)
- **Attributed Originators:** Disputed: Protagoras & Euathlus (Athens) vs. Corax & Tisias (Syracuse, 5th c. BCE)
- **Earliest Attestation:** Aulus Gellius, Noctes Atticae V.10 (2nd c. CE); Sextus Empiricus, Adv. Math. II.96-99; Diogenes Laërtius IX.56
- **Dispute Category:** Contested Historical Attribution & Jurisdictional Non-Antinomy Dispute
- **Competing Scholarly Accounts:**
  - Account A (Roman/Greek Doxography — Gellius V.10 & Diogenes Laërtius IX.56): Attributes the fee-upon-first-victory lawsuit to Protagoras and his pupil Euathlus in Athens.
  - Account B (Rhetorical Tradition — Sextus Empiricus Adv. Math. II.96-99): Attributes the identical crow-and-bad-egg courtroom dilemma to Corax and Tisias in Syracuse.
  - Account C (Modern Legal-Logical Analysis — Leibniz 1667, Lenzen 1977, Smullyan): Argues no logical contradiction exists; at the time of Lawsuit 1 Euathlus has not yet won a case (so Protagoras loses Lawsuit 1 on premature claim), after which Protagoras may validly file Lawsuit 2 to collect.
- **Formal Gate Assessment:** Quarantined at Gate 2: Both historical originator and whether the dilemma is a genuine self-referential antinomy vs. a temporally premature contract suit remain disputed in scholarship.

#### `DISP-002` / `DPA-PHI-000076`: The Epimenides Paradox
- **Attributed Originators:** Epimenides of Knossos (6th/7th c. BCE) via Epistle to Titus 1:12
- **Earliest Attestation:** Epistle to Titus 1:12 (1st c. CE) quoting lost Cretica / Peri Chresmon; Clement of Alexandria, Stromata I.14
- **Dispute Category:** Misattributed Logical Antinomy / Contingent Empirical Falsehood
- **Competing Scholarly Accounts:**
  - Account A (Popular & Medieval Conflation): Treats Epimenides the Cretan's hexameter 'Cretans, always liars' (Kretes aei pseustai) as historically first version of the Liar Paradox.
  - Account B (Philological Context): Epimenides uttered a poetic invective condemning Cretans for claiming Zeus had a mortal tomb, with zero logical intent.
  - Account C (Formal Logical Analysis — Alonzo Church 1946, Arthur Prior 1958): Let C(x) = Cretan, U(x, p) = utters p. A Cretan uttering 'forall x, p (C(x) & U(x,p) -> ~p)' is NOT contradictory; it merely entails 'exists x, p (C(x) & U(x,p) & p)' (at least one Cretan once spoke truth), making Epimenides' statement contingently FALSE rather than paradoxical.
- **Formal Gate Assessment:** Quarantined at Gate 2 & Gate 3: Fails universal antinomy status unless supplemented by the empirically false auxiliary premise that no Cretan ever spoke a single truth.

### 3.2 Rejected Pseudo-Paradoxes & Fallacy Controls (`01_CORPUS/rejected_candidates.jsonl`)

| Control ID | Proposed Title | Rejection Category | Falsification Receipt | Formal Refutation Summary |
|---|---|---|---|---|
| `REJ-001` | **The Missing Dollar Riddle** | Arithmetic / Accounting Misdirection | `FAIL_ANTI_TRIVIALITY_CHECK_1` | Tension arises entirely from adding a $2 tip to a $27 net payment ($27 + $2 = $29) instead of subtracting it ($27 - $2 = $25 room cost). Order of operations and double-counting error. Zero axiomatic paradox. |
| `REJ-002` | **Cold Coffee in an Ambient Room** | Trivial Empirical Thermodynamic Equilibrium | `FAIL_ANTI_TRIVIALITY_CHECK_3` | A hot cup of coffee reaching thermal equilibrium with an ambient room is a direct monotonic application of Newton's Law of Cooling and the Second Law of Thermodynamics (dS >= 0). No conceptual contradiction exists. |
| `REJ-003` | **The Non-Existent Village Barber** | Syntactic Category Error / Non-Existence | `FAIL_ANTI_TRIVIALITY_CHECK_2` | When framed as an empirical village tradesman, the correct classical deduction is simply: 'No such barber exists' (~exists x (Barber(x))). Unlike Russell's Paradox in naive set theory, no fundamental axiom forces the existence of the barber. |
| `REJ-004` | **All Horses Are the Same Color (Pólya's Induction Puzzle)** | Invalid Deductive Step / Defective Mathematical Induction | `FAIL_ANTI_TRIVIALITY_CHECK_1_DEFECTIVE_INDUCTION` | George Pólya (1954, Induction and Analogy in Mathematics, p. 120) explicitly presented this as a pedagogical fallacy: in passing from n=1 to n=2, the two subsets {h_1} and {h_2} have empty overlap ({h_1} cap {h_2} = emptyset), invalidating the inductive step. Unlike the Sorites Paradox (where vague boundary tolerance holds locally), this is a simple formal proof error. |
| `REJ-005` | **The 0.999... != 1 Decimal Representation Puzzle** | Syntactic Notation Equivocation / Non-Unique Radix Expansion | `FAIL_ANTI_TRIVIALITY_CHECK_2_RADIX_EQUIVOCATION` | In standard real analysis (Archimedean complete ordered field R), the infinite decimal string '0.999...' denotes by definition lim_{N->inf} sum_{k=1}^N 9*10^{-k} = 1. Assuming distinct numeral strings must denote distinct reals mistakes non-injectivity of decimal notation on decimal rationals for a mathematical paradox. |

---

## Part IV — Independent Equivalence Validation & Ground-Truth Audit

In Phase 1.1, a `0.0000%` false-equivalence collision rate was reported on 595 pairs using exact `fingerprint_hash` equality. Auditing that comparator against ground-truth isomorphisms proved that `v0.1` predicted **zero** positive equivalences (`0/595`), achieving zero false positives solely through `0.00%` recall.

In Sprint 2, record-level reproducibility hashing (`fingerprint_hash`) was decoupled from structural mechanism equivalence (`mechanism_hash`), and evaluated across $\binom{65}{2} = 2,080$ pairs against a 100-pair literature-grounded benchmark (18 positive structural isomorphisms and 82 intra-domain / theorem-vs-antinomy hard negatives):

| Comparator Model | Equiv Pairs (of 2,080) | TP | FP | TN | FN | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Model 1: `v0.1` Exact Fingerprint Hash** | 0 | 0 | 0 | 82 | 18 | 0.00% (0 predicted positives) | 0.00% | **0.0000** |
| **Model 2: Coarse Primary-Archetype Grouping** | 100 | 17 | 43 | 39 | 1 | 28.33% | 94.44% | **0.4359** |
| **Model 3: `v0.2` Structural Mechanism Classifier** | **17** | **16** | **1** | **81** | **2** | **94.12%** | **88.89%** | **0.9143** |

### Documented Boundary Errors Preserved for Phase 4 Formalization
- **False Positive (`1`):** `DPA-PHI-000005 <-> DPA-PHI-000067` (*Ship of Theseus* vs *Teletransportation*). Both share `DIACHRONIC_CONTINUITY_FISSION`, but material part-reassembly differs from non-material psychological replication.
- **False Negatives (`2`):** `DPA-MAT-000002 <-> DPA-LOG-000014` (*Russell* vs *Grelling–Nelson*, split across Ramsey's set-vs-semantic boundary) and `DPA-MAT-000028 <-> DPA-MAT-000029` (*Cantor* vs *Burali-Forti*, split across cardinal power-set vs ordinal well-ordering prior to von Neumann's Limitation of Size).

---

## Part V — Methodological Boundary on Minimal-Basis Claims

All 65 structural fingerprints, premise-rule dependency DAGs, topological invariants, and external algebraic staging notes are preserved in `03_ANALYSIS/`. Per Governance Constraint 5, **no universal minimal conflict basis is asserted at $N = 65$**. Reduction hypotheses (Phase 5) remain gated behind completion of the full 100-entry foundational corpus so that mathematical formalisms emerge strictly from audited historical and logical evidence.

---
*DAXDA Paradox Atlas — Project ID: DPA-001 — Nicole Bess, Research Owner.*
