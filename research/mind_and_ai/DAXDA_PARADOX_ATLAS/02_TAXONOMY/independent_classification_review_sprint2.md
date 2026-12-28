<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas — Independent Classification & Taxonomy Reassessment (Sprint 2)

**Project ID:** DPA-001  
**Sprint:** Phase 1 Expansion — Tranche 2 (Workstream B)  
**Research Owner:** Nicole Bess  
**Corpus Scope Evaluated:** 65 Verified Records + 2 Quarantined Disputed Records + 5 Rejected Controls  
**Reference Baselines:** `archetypes_v0.1.json` (16 provisional archetypes) $\longrightarrow$ `archetypes_v0.2.json`  

---

## 1. Purpose of Independent Reassessment

Sprint 1 provisionally defined 16 archetypes (`ARCH-01`–`ARCH-16`) and pre-populated tentative archetype guesses across the 100-entry candidate list (`catalog_100_v0.1.json`). As the Atlas scales from 35 to 65 verified records, accepting those tentative labels uncritically would allow the initial classification architecture to distort the evidence.

Every Sprint 2 candidate—and all 35 prior records—was subjected to an independent predicate-level audit asking:
1. Does the record genuinely satisfy the formal conflict predicate of an `ARCH-01`–`ARCH-16` category?
2. Does it conflate a **consistent mathematical theorem** with an **inconsistent antinomy** (Constraint 4)?
3. If it fails `ARCH-01`–`ARCH-16`, is it a singleton anomaly (`ARCH-UNCLASSIFIED`) or part of a corroborated $\ge 2$-member structural cluster warranting a provisional `v0.2` candidate archetype?

---

## 2. Provisional Catalog Assignments Overturned by Independent Review

Twelve Sprint 2 candidates failed their tentative Sprint 1 catalog guesses upon primary-source and formal inspection:

| Record ID | Canonical Name | Sprint 1 Tentative Guess | Independent Audit Finding | Sprint 2 Verified Assignment |
|---|---|---|---|---|
| `DPA-MAT-000030` | **Skolem's Paradox** | `ARCH-02` (Unrestricted Comprehension) | **Overturned.** First-order ZFC uses restricted separation and has no comprehension antinomy; tension arises from Löwenheim–Skolem non-categoricity (missing internal bijection). Singleton at $N=65$. | **`ARCH-UNCLASSIFIED`** |
| `DPA-LOG-000021` | **Carroll's Tortoise** | `ARCH-03` (Infinitary Supertasks) | **Overturned.** Not a continuum/kinematic limit; exposes metalogical detachment regress when Modus Ponens is treated as an axiomatic premise. Singleton at $N=65$. | **`ARCH-UNCLASSIFIED`** |
| `DPA-PHI-000066` | **The Swampman** | `ARCH-05` (Mereological Identity) | **Overturned.** Davidson (1987) targets causal-historical semantic externalism vs. narrow physical supervenience of intentional content, not mereological part-replacement. Singleton at $N=65$. | **`ARCH-UNCLASSIFIED`** (Sec: `ARCH-05`) |
| `DPA-CMP-000103` | **Turing's Halting Problem** | *(New Computation Entry)* | **Separated from `ARCH-01`.** Consistent diagonal *reductio* theorem proving undecidability, not a semantic contradiction. | **`ARCH-17`** (Sec: `ARCH-01`) |
| `DPA-CMP-000104` | **Gödel's First Incompleteness** | *(New Computation/Logic Entry)* | **Separated from `ARCH-01`.** Replaces undefinable truth $T$ with definable provability $\mathrm{Prov}_T$, converting Liar-type self-reference into syntactic incompleteness in consistent theories. | **`ARCH-17`** (Sec: `ARCH-01`) |
| `DPA-CMP-000105` | **Löb's Theorem** | *(New Computation/Logic Entry)* | **Separated from `ARCH-01`.** Modalized provability counterpart to Curry's Paradox; a consistent theorem of Peano Arithmetic rather than deductive triviality. | **`ARCH-17`** (Sec: `ARCH-01`) |
| `DPA-PHI-000072` | **The Lottery Paradox** | `ARCH-08` (Epistemic Conditioning) | **Overturned.** No conditional probability error or protocol asymmetry exists; Lockean belief threshold ($p \ge 1-\epsilon$) collides with deductive conjunctive closure. | **`ARCH-18`** |
| `DPA-PHI-000073` | **The Preface Paradox** | `ARCH-08` (Epistemic Conditioning) | **Overturned.** Epistemic meta-fallibility collides with conjunctive closure over rationally accepted propositions $\{s_1, \dots, s_n\}$. | **`ARCH-18`** |
| `DPA-DEC-000092` | **Allais Paradox** | `ARCH-11` (Predictive Decision) | **Overturned.** Involves zero predictor or causal/evidential split; violates von Neumann–Morgenstern Independence under objective risk via certainty effect. | **`ARCH-19`** |
| `DPA-DEC-000093` | **Ellsberg Paradox** | `ARCH-08` (Epistemic Conditioning) | **Overturned.** Violates Savage's Sure-Thing Principle under Knightian ambiguity; preferences admit no additive subjective probability prior. | **`ARCH-19`** |
| `DPA-PRB-000084` | **St. Petersburg Paradox** | `ARCH-03` (Infinitary Convergence) | **Reassigned Primary.** While payoff expectation uses a divergent series (`ARCH-03` secondary), the core decision anomaly is unbounded linear expected monetary value vs. concave utility. | **`ARCH-19`** (Sec: `ARCH-03`) |
| `DPA-PHI-000074` & `000075` | **Raven Paradox** & **Goodman's Grue** | `ARCH-08` / `ARCH-15` | **Overturned.** Neither is Bayesian protocol conditioning nor intensional opacity; both prove purely syntactic confirmation fails without projectibility/background constraints. | **`ARCH-20`** |

---

## 3. Reassessment of All 16 Original Archetypes (`ARCH-01`–`ARCH-16`)

| Archetype | $N$ (at 65) | Assessment Verdict | Structural Audit Notes |
|---|:---:|---|---|
| **`ARCH-01`** | 8 | **Supported (Boundary Tightened)** | High cohesion once consistent diagonal limit theorems (`ARCH-17`) are separated. Sub-topologies cleanly distinguish cyclic negation (*Liar*, *Quine*, *Grelling–Nelson*), negation-free contraction (*Curry*), acyclic $\omega$-chains (*Yablo*), and finite definability (*Berry*, *Richard*, *König*). |
| **`ARCH-02`** | 4 | **Supported (Boundary Tightened)** | Captures impredicative totality antinomies (*Russell*, *Cantor*, *Burali-Forti*, *Mirimanoff*). Strengthened by removing *Skolem's Paradox*. |
| **`ARCH-03`** | 6 | **Supported (Heterogeneous Sub-Modes)** | Encompasses convergent supertasks (*Achilles*, *Dichotomy*), oscillatory supertasks (*Thomson's Lamp*), instant-locus composition (*Zeno's Arrow*), improper integrals (*Gabriel's Horn*), and Dedekind bijections (*Hilbert's Hotel*). Candidate for sub-splitting at $N=100$. |
| **`ARCH-04`** | 1 | **Retained Provisionally (Low $N$)** | Currently only *Sorites* as primary (and secondary on *Theseus* & *1,001 Cats*). *Wang's Paradox* remains in queue for Sprint 3. |
| **`ARCH-05`** | 4 | **Supported** | Covers diachronic replacement/reassembly (*Theseus*), branching replication (*Teletransportation*), synchronic modal coincidence (*Statue & Clay*), and boundary multiplicity (*1,001 Cats*). |
| **`ARCH-06`** | 2 | **Retained with Sub-Mode Warning** | *Grandfather Paradox* is a retrocausal CTC consistency violation, whereas *Twin Paradox* is a consistent Minkowski proper-time asymmetry with no CTC. Kept distinct via `consistency_regime` and `topology_mode`; candidate for split in Sprint 3 when *Ehrenfest*, *Bell's Spaceship*, and *Polchinski* are ingested. |
| **`ARCH-07`** | 2 | **Supported** | *Maxwell's Demon* and *Black Hole Information* share physical information-entropy accounting constraints. |
| **`ARCH-08`** | 7 | **Supported (Purified)** | Removing *Lottery*, *Preface*, *Raven*, and *Ellsberg* leaves genuine conditioning, selection, and evidential-warrant asymmetries (*Monty Hall*, *Bertrand's Box*, *Three Prisoners*, *Two Envelopes*, *Berkson*, *Sleeping Beauty*, *Gettier*). Note: *Gettier* (epistemic justification luck) sits at the qualitative boundary of `ARCH-08`. |
| **`ARCH-09`** | 3 | **Supported** | *Prisoner's Dilemma*, *Tragedy of the Commons*, and *Braess's Paradox* share Pareto-inefficient Nash equilibria, differentiated by normal-form vs. network routing topology. |
| **`ARCH-10`** | 4 | **Supported (Sub-Modes Required)** | Distinguishes non-amenable $\mathrm{SO}(3)$ paradoxical duplication (*Banach–Tarski*, *Hausdorff*) from amenable $\mathbb{R}/\mathbb{Q}$ $\sigma$-additivity failure (*Vitali*) and transformation-group indifference (*Bertrand's Chord*). |
| **`ARCH-11`** | 1 | **Retained Provisionally (Low $N$)** | Purified to *Newcomb's Paradox* after moving *Allais* to `ARCH-19`; *Kavka's Toxin Puzzle* queued for Sprint 3. |
| **`ARCH-12`** | 2 | **Supported** | *Olbers* and *Fermi* share uniform cosmological integration vs. null observational sky tension. |
| **`ARCH-13`** | 2 | **Supported** | *Schrödinger's Cat* and *EPR* anchor quantum superposition and non-local entanglement. |
| **`ARCH-14`** | 2 | **Supported** | *Unexpected Hanging* and *Centipede Game* share finite-horizon backward-induction unraveling under common knowledge/announcement assumptions. |
| **`ARCH-15`** | 2 | **Supported (Refined)** | *Fitch's Knowability* and *Moore's Paradox* exhibit epistemic/doxastic operator opacity over $p \land \neg Kp$ / $p \land \neg Bp$. |
| **`ARCH-16`** | 2 | **Supported** | *Simpson's Paradox* and *Arrow's Impossibility* share non-preservation of subgroup/individual orderings under aggregation. |

---

## 4. Summary Distribution at $N = 65$ Verified Records

- **Original 16 Archetypes (`ARCH-01`–`ARCH-16`):** 52 records (80.0%)
- **New Candidate Archetypes (`ARCH-17`–`ARCH-20`):** 10 records (15.4%)
  - `ARCH-17` (Constructive Diagonal Limit Theorems): 3 records
  - `ARCH-18` (Lockean Threshold & Conjunctive Closure): 2 records
  - `ARCH-19` (Expected Utility Axiomatic Violations): 3 records
  - `ARCH-20` (Inductive Confirmation & Projectibility): 2 records
- **Explicitly Unclassified (`ARCH-UNCLASSIFIED`):** 3 records (4.6% — *Skolem's Paradox*, *Carroll's Tortoise*, *Swampman*)
- **Quarantined at Gate as `Disputed`:** 2 candidates (*Protagoras vs. Euathlus*, *Epimenides Paradox*)
- **Rejected at Gate as Fallacies/Controls:** 5 candidates (*Missing Dollar*, *Cold Coffee*, *Non-Existent Village Barber*, *Pólya's Same-Color Horses*, *$0.999\dots \neq 1$*)
