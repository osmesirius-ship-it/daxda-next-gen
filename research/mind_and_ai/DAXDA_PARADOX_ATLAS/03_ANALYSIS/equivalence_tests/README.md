<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas — Structural Equivalence Validation & Ground-Truth Audit (Sprint 2)

**Author:** Nicole Bess  
**Active Verified Corpus:** 65 Records ($\binom{65}{2} = 2080$ Pairwise Comparisons)  
**Independently Labeled Ground-Truth Benchmark:** 100 Pairs (18 Positive Isomorphisms, 82 Intra-Domain / Theorem-vs-Antinomy Hard Negatives)  

---

## 1. Audit of the Prior 595-Pair `0.0000%` Collision Claim

Scrutiny of the Phase 1.1 pairwise comparison engine confirmed a critical methodological flaw in `v0.1`:
- **Why `v0.1` reported `0.0000%` collisions:** `v0.1` tested exact equality of `fingerprint_hash`, which hashed surface `assumption_count` and `rule_count` alongside structural flags. It classified **0 out of 595 pairs** as equivalent.
- **Missing Recall:** Within those initial 595 pairs, **5 literature-established positive equivalences** were already present (*Liar $\leftrightarrow$ Grelling–Nelson*, *Russell $\leftrightarrow$ Grelling–Nelson*, *Russell $\leftrightarrow$ Cantor*, *Cantor $\leftrightarrow$ Burali-Forti*, *Prisoner's Dilemma $\leftrightarrow$ Tragedy of the Commons*). `v0.1` missed all 5 (`TP = 0, FN = 5, Recall = 0.00%`).
- **Resolution in `v0.2`:** `fingerprint.py` now decouples record-level `fingerprint_hash` (reproducibility) from `mechanism_hash` (`primary_archetype` + `consistency_regime` + `topology_mode`), enabling genuine cross-record structural equivalence detection while rejecting false equivalences.

---

## 2. Precision, Recall & F1 Evaluation on the 100-Pair Ground-Truth Benchmark

| Equivalence Model | Predicted Equiv (of 2,080) | TP | FP | TN | FN | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Model 1: `v0.1` Exact Fingerprint Hash** | 0 | 0 | 0 | 82 | 18 | 0.00% (0 predicted positives) | 0.00% | **0.0000** |
| **Model 2: Coarse Archetype-Only Baseline** | 100 | 17 | 43 | 39 | 1 | 28.33% | 94.44% | **0.4359** |
| **Model 3: `v0.2` Structural Mechanism Classifier** | **17** | **16** | **1** | **81** | **2** | **94.12%** | **88.89%** | **0.9143** |

---

## 3. Error Analysis of `v0.2` Structural Mechanism Classifier

### 3.1 Independently Confirmed True Positives (`TP`)
- **`DPA-LOG-000001 <-> DPA-LOG-000018`** (The Liar Paradox <-> Quine's Paradox) — Topology: `MONADIC_TRUTH_SATISFACTION_DIAGONAL` *(Ref: Quine (1962); Tarski (1935))*
- **`DPA-LOG-000001 <-> DPA-LOG-000014`** (The Liar Paradox <-> Grelling–Nelson Paradox) — Topology: `MONADIC_TRUTH_SATISFACTION_DIAGONAL` *(Ref: Ramsey (1926); Priest (1994))*
- **`DPA-LOG-000014 <-> DPA-LOG-000018`** (Grelling–Nelson Paradox <-> Quine's Paradox) — Topology: `MONADIC_TRUTH_SATISFACTION_DIAGONAL` *(Ref: Quine (1962); Tarski (1935))*
- **`DPA-LOG-000013 <-> DPA-LOG-000015`** (Berry's Paradox <-> Richard's Paradox) — Topology: `FINITE_DEFINABILITY_DIAGONALIZATION` *(Ref: Poincaré (1906); Ramsey (1926))*
- **`DPA-LOG-000013 <-> DPA-MAT-000102`** (Berry's Paradox <-> König's Paradox) — Topology: `FINITE_DEFINABILITY_DIAGONALIZATION` *(Ref: Russell (1906); van Heijenoort (1967))*
- **`DPA-LOG-000015 <-> DPA-MAT-000102`** (Richard's Paradox <-> König's Paradox) — Topology: `FINITE_DEFINABILITY_DIAGONALIZATION` *(Ref: Poincaré (1906); König (1905))*
- **`DPA-MAT-000002 <-> DPA-MAT-000028`** (Russell's Paradox <-> Cantor's Paradox) — Topology: `UNRESTRICTED_MEMBERSHIP_COMPREHENSION` *(Ref: Russell (1903); Lawvere (1969))*
- **`DPA-MAT-000029 <-> DPA-MAT-000101`** (Burali-Forti Paradox <-> Mirimanoff's Paradox) — Topology: `WELL_FOUNDED_ORDINAL_RANK_TOTALITY` *(Ref: Mirimanoff (1917))*
- **`DPA-CMP-000103 <-> DPA-CMP-000104`** (Turing's Halting Problem <-> Gödel's First Incompleteness Theorem) — Topology: `DIAGONAL_UNDECIDABILITY_REDUCTIO` *(Ref: Turing (1936); Kleene (1952); Yanofsky (2003))*
- **`DPA-PHY-000003 <-> DPA-MAT-000043`** (Zeno's Paradox of Achilles and the Tortoise <-> Zeno's Dichotomy Paradox) — Topology: `CONVERGENT_GEOMETRIC_SUPERTASK` *(Ref: Aristotle, Physics VI.9 (239b18))*
- **`DPA-MAT-000010 <-> DPA-MAT-000031`** (The Banach–Tarski Paradox <-> Hausdorff Paradox) — Topology: `NON_AMENABLE_FREE_GROUP_ISOMETRY` *(Ref: Banach & Tarski (1924); Wagon (1985))*
- **`DPA-PRB-000008 <-> DPA-PRB-000079`** (The Monty Hall Problem <-> The Three Prisoners Problem) — Topology: `DISCRETE_PROTOCOL_POSTERIOR_ASYMMETRY` *(Ref: Gardner (1959); Selvin (1975); Mosteller (1965))*
- **`DPA-PRB-000008 <-> DPA-PRB-000077`** (The Monty Hall Problem <-> Bertrand's Box Paradox) — Topology: `DISCRETE_PROTOCOL_POSTERIOR_ASYMMETRY` *(Ref: Falk (1992); Nickerson (2004))*
- **`DPA-PRB-000077 <-> DPA-PRB-000079`** (Bertrand's Box Paradox <-> The Three Prisoners Problem) — Topology: `DISCRETE_PROTOCOL_POSTERIOR_ASYMMETRY` *(Ref: Gardner (1959); Falk (1992))*
- **`DPA-DEC-000009 <-> DPA-DEC-000096`** (The Prisoner's Dilemma <-> The Tragedy of the Commons) — Topology: `SYMMETRIC_DOMINANT_DEFECTION_GAME` *(Ref: Dawes (1973); Hardin (1968); Ostrom (1990))*
- **`DPA-PHI-000072 <-> DPA-PHI-000073`** (The Lottery Paradox <-> The Preface Paradox) — Topology: `LOCKEAN_CONJUNCTIVE_CLOSURE_FAILURE` *(Ref: Makinson (1965); Foley (1992))*

### 3.2 False Positives (`FP` — Over-Merged Boundary Cases)
- **`DPA-PHI-000005 <-> DPA-PHI-000067`** (The Ship of Theseus <-> Teletransportation Paradox) — Both share `DIACHRONIC_CONTINUITY_FISSION`; however, literature separates material substrate replacement/reassembly from substrate-destroying informational replication *(Ref: Wiggins (2001); Parfit (1984))*.

### 3.3 False Negatives (`FN` — Known Equivalences Missed by `v0.2`)
- **`DPA-MAT-000002 <-> DPA-LOG-000014`** (Russell's Paradox <-> Grelling–Nelson Paradox) — Missed because `ARCH-02 vs ARCH-01` / `UNRESTRICTED_MEMBERSHIP_COMPREHENSION vs MONADIC_TRUTH_SATISFACTION_DIAGONAL` split across Ramsey's semantic-vs-set boundary or cardinal-vs-ordinal rank formulation *(Ref: Grelling & Nelson (1908); Lawvere (1969))*.
- **`DPA-MAT-000028 <-> DPA-MAT-000029`** (Cantor's Paradox <-> Burali-Forti Paradox) — Missed because `ARCH-02 vs ARCH-02` / `UNRESTRICTED_MEMBERSHIP_COMPREHENSION vs WELL_FOUNDED_ORDINAL_RANK_TOTALITY` split across Ramsey's semantic-vs-set boundary or cardinal-vs-ordinal rank formulation *(Ref: von Neumann (1925) Limitation of Size)*.
