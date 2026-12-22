<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas — Inclusion Criteria & Evidentiary Controls

**Project ID:** DPA-001  
**Author:** Nicole Bess  
**Status:** Canonical Standard v0.1  

---

## 1. Dual-Axis Classification System

Every candidate record entering the DAXDA Paradox Atlas receives two orthogonal classifications:
1. **Research Object Type (Ontological Category)**: What kind of conceptual structure is this?
2. **Evidentiary Status (Epistemic Confidence)**: How thoroughly has the historical and formal record been verified?

```
                        RESEARCH OBJECT TYPE (Axis A)
                                     │
      ┌──────────────────────────────┼──────────────────────────────┐
      │                              │                              │
Mathematical Paradox         Empirical Anomaly              Logical Paradox
Thought Experiment           Probability Puzzle            Philosophical Paradox
                                     │
                                     ▼
                      EVIDENTIARY STATUS (Axis B)
           [Verified] ──> [Partially Verified] ──> [Disputed]
                                     │
                           [Candidate / Rejected]
```

---

## 2. Axis A: Research Object Types

| Object Type | Formal Definition | Inclusion Criterion | Representative Example |
|---|---|---|---|
| **Established Paradox** | An apparently sound argument from accepted premises leading to an unavoidable contradiction or unacceptable conclusion. | Survives rigorous deduction within its own axiomatic or natural language frame. | *Liar Paradox*, *Russell's Paradox* |
| **Mathematical Paradox / Counterintuitive Theorem** | A formally rigorous theorem whose consequence violates geometric or probabilistic intuition, but contains zero internal logical inconsistency. | Proven sound under ZFC, classical analysis, or standard topology. | *Banach–Tarski Theorem*, *Smale's Sphere Eversion* |
| **Logical Paradox** | A formal derivation yielding $P \land \neg P$ exclusively due to syntax, self-reference, impredicative definition, or rules of inference. | Expressible in propositional, first-order, or modal logic. | *Curry's Paradox*, *Yablo's Paradox* |
| **Philosophical Paradox** | A conceptual knot involving persistence, vagueness, semantics, or consciousness where everyday categories generate insoluble tension. | Rooted in philosophical dialectic; cannot be resolved merely by arithmetic correction. | *Ship of Theseus*, *Sorites Paradox* |
| **Thought Experiment** | A stylized, physically or conceptually counterfactual scenario designed to expose contradictions in a physical or metaphysical theory. | Clarifies boundary conditions of physical laws or epistemic models. | *Maxwell's Demon*, *Schrödinger's Cat* |
| **Probability Puzzle** | A problem in stochastic reasoning where the mathematically exact Bayesian distribution defies cognitive heuristic intuitions. | Exact analytic calculation resolves the apparent contradiction. | *Monty Hall Problem*, *Bertrand's Box Paradox* |
| **Empirical Anomaly** | A physical observation or astronomical measurement in direct tension with prevailing theoretical frameworks. | Empirical observation reproducible across independent instruments. | *Olbers' Paradox*, *Mpenta Effect* |
| **Disputed / Misattributed Paradox** | A formulation whose historical author, original context, or authenticity is contested in scholarly literature. | Requires explicit provenance historiography. | *Protagoras vs. Euathlus (The Court)* |
| **Historical / Unresolved Problem** | A classic open problem often formulated paradoxically whose status remains contested across active disciplines. | No consensus consensus resolution exists in current peer-reviewed literature. | *Fermi Paradox*, *Newcomb's Paradox* |

---

## 3. Axis B: Evidentiary Status Scale

| Status | Mandatory Condition | Workflow Gate |
|---|---|---|
| **`Verified`** | Primary historical source inspected (original edition, manuscript, or definitive journal article); formulation transcribed verbatim or faithfully translated; mathematical formalization verified. | Cleared for Volume Publication & Formal Engine. |
| **`Partially Verified`** | Primary source identified via secondary academic citations, but physical manuscript/first edition inspection remains pending; core logic verified. | Cleared for Database; flagged with review ticket. |
| **`Disputed`** | Conflicting historical attestations exist regarding attribution, original wording, or mathematical validity. | Requires parallel competing source entries. |
| **`Candidate`** | Newly ingested record undergoing initial vetting; incomplete provenance or formal schema. | Quarantined from main publication index. |
| **`Rejected`** | Evaluated and determined to violate inclusion criteria (arithmetic trick, pseudoproblem, ungrounded riddle). | Retained in `rejected_candidates.jsonl` with explicit falsification receipt. |

---

## 4. Disqualification Criteria (What is NOT a Paradox)

A candidate must be **Rejected** if it satisfies any of the following failure modes:
1. **Arithmetic / Accounting Misdirection:** Errors caused by illegitimate order of operations or double-counting (e.g., *The Missing Dollar Riddle*).
2. **Syntactic Ambiguity / Homophonic Pun:** Linguistic tricks exploiting polysemy without underlying conceptual contradiction (e.g., *No cat has two tails; one cat has one more tail than no cat; therefore one cat has three tails*).
3. **Category Error:** Incoherent questions violating semantic domain constraints (e.g., *Can God create a stone so heavy he cannot lift it?* when framed as physical weight rather than omnipotence scope).
4. **Pure Empirical Noise:** Measurement variance that does not contest an axiomatic or theoretical foundation.

---

## 5. Negative Controls Benchmark

To ensure the DAXDA Paradox Atlas discovery engine avoids false-positive paradox classification, the validation suite incorporates standard **Negative Controls**:
- **NC-001 (The Missing Dollar Riddle):** Rejected as `Arithmetic Misdirection`.
- **NC-002 (Cold Coffee in an Ambient Room):** Rejected as `Trivial Empirical Equilibrium`.
- **NC-003 (Barber Who Does Not Shave Himself in a Non-Existent Village):** Rejected if framed without set-theoretic completeness.
