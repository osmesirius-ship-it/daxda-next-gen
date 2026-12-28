<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas — Classification Rules & Independent Validation Gate

**Project ID:** DPA-001  
**Author:** Nicole Bess  
**Status:** Canonical Standard v0.2 (Sprint 2 Hardened)  

---

## 1. Epistemic Safeguard: Evidence Before Architecture

At $N \ge 35$ records, a taxonomic system risks confirmation bias—shaping incoming historical candidates to fit pre-selected categories or treating mathematically sound limit theorems as logical contradictions. Version `0.2` introduces an **Independent Validation Gate** executed *prior* to corpus admission.

### 1.1 Five-Stage Independent Validation Gate

Every candidate investigated for corpus expansion must pass five sequential checks:

1. **Gate 1 — Anti-Triviality & Fallacy Screen:**
   - Rejects algebraic double-counting (*Missing Dollar*), invalid base-case mathematical inductions (*Pólya's All Horses Are the Same Color*, `REJ-004`), semantic puns, and radix notation equivocations (*$0.999\dots \neq 1$*, `REJ-005`).
   - Failed candidates are permanently archived in `01_CORPUS/rejected_candidates.jsonl` with a formal refutation receipt.
2. **Gate 2 — Primary-Source Provenance & Attribution Audit:**
   - Requires verified Tier 1 or Tier 2 primary sources (or Tier 3 critical editions with `is_fragmentary_transmission: true` and confidence $\le 0.95$ for ancient fragmentary texts).
   - Candidates with unresolved historical misattribution or contingent non-paradoxical formulations (*Protagoras vs. Euathlus*, `DPA-LOG-000017`; *Epimenides Paradox*, `DPA-PHI-000076`) are quarantined in `01_CORPUS/disputed_candidates.jsonl` rather than admitted as `Verified`.
3. **Gate 3 — Contradiction vs. Counterintuitive Theorem Audit (Constraint 4):**
   - **Strict Separation Rule:** Formal theorems established inside consistent axiomatic systems (e.g., *Skolem's Paradox*, *Banach–Tarski*, *Hausdorff*, *Vitali*, *Turing's Halting Problem*, *Gödel's First Incompleteness Theorem*, *Löb's Theorem*, *Arrow's Impossibility Theorem*, *Simpson's Paradox*) **must never** be classified as contradictions (`ANTINOMY_INCONSISTENT`).
   - They must be typed as `Mathematical paradox or counterintuitive theorem` (or `Probability puzzle`), explicitly documenting which intuitive heuristic fails while the formal proof remains consistent.
4. **Gate 4 — Duplicate & Alias Collision Screen:**
   - Automated exact, alias, and normalized Jaccard similarity check against all active corpus entries.
5. **Gate 5 — Anti-Force-Fit Taxonomic Review:**
   - Evaluates strict satisfaction of the archetype's `formal_predicate`.
   - **Singleton Rule:** If a verified entry fails all existing archetypes and has no corroborated structural sibling ($N = 1$), it **must** be assigned `ARCH-UNCLASSIFIED` rather than squeezed into a neighboring category.
   - **Candidate Archetype Rule:** A new provisional archetype (`ARCH-17`+) may be proposed only when $\ge 2$ verified records share a well-defined formal conflict predicate not captured by existing archetypes.

---

## 2. Consistency Regimes (Orthogonal to Domain)

To prevent false structural equivalences between destructive antinomies and consistent limitative theorems, every record's structural fingerprint distinguishes its **Consistency Regime**:

| Consistency Regime | Formal Meaning | Representative Examples |
|---|---|---|
| `ANTINOMY_INCONSISTENT` | Stated naive premises + valid inference rules derive $P \land \neg P$ or deductive explosion $\vdash \bot$. | *Liar*, *Russell*, *Curry*, *Burali-Forti*, *Mirimanoff*, *Lottery*, *Preface* |
| `LIMITATIVE_THEOREM_CONSISTENT` | Rigorous proof (often via diagonal *reductio* or ZFC construction) establishing impossibility, uncomputability, incompleteness, or non-measurability without inconsistency. | *Gödel I*, *Turing Halting*, *Löb*, *Banach–Tarski*, *Vitali*, *Skolem*, *Arrow* |
| `PROBABILISTIC_CONDITIONING` | Exact Kolmogorov/Bayesian calculation is consistent; apparent paradox stems from protocol asymmetry, collider conditioning, or improper priors. | *Monty Hall*, *Bertrand's Box*, *Three Prisoners*, *Berkson*, *Two Envelopes* |
| `STRATEGIC_EQUILIBRIUM_TENSION` | Individual rational equilibrium exists and is mathematically consistent, but strictly Pareto-suboptimal or backward-induction fragile. | *Prisoner's Dilemma*, *Braess*, *Tragedy of the Commons*, *Centipede* |
| `AXIOMATIC_DECISION_VIOLATION` | Empirical or normative preferences systematically violate an expected-utility axiom (Independence, Sure-Thing, or finite expectation). | *Allais*, *Ellsberg*, *St. Petersburg*, *Newcomb* |
| `METAPHYSICAL_OR_CONCEPTUAL_TENSION` | Jointly plausible philosophical principles (mereological continuity, tolerance, externalism, supertask completability) conflict without a uniquely agreed formalization. | *Ship of Theseus*, *Sorites*, *Thomson's Lamp*, *Swampman*, *Carroll's Tortoise* |
| `EMPIRICAL_HORIZON_TENSION` | Uniform theoretical model prediction diverges from physical or cosmological observation, refuting an auxiliary physical assumption. | *Olbers' Paradox*, *Fermi Paradox*, *EPR* |
