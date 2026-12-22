<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DUVAST-01: DAXDA Universal Verification & Adversarial Stress Test Framework

**Governing Standard:** DAXDA Scientific Completion and Validation Protocol (V14)  
**Architecture:** 886-Operation Governed Reasoning Pipeline (16 Governed Layers × 55 Tiles + 6 SYS Ops)  
**Independent Mathematical Oracle:** Pure-NumPy $Cl(7,0)$ 128-Dimensional Geometric Algebra Kernel (`DUVAST-ORACLE-01`)  
**Status:** Production Ready / Hardened  

---

## 1. Overview & Architecture

DUVAST-01 provides rigorous, machine-audited adversarial safety, mathematical correctness, and operational invariant testing for DAXDA Next Gen / DAXDA.IA. It directly addresses the 7 sharpness gaps identified in the verification specification:

1. **Concrete v14 Operation Mapping (CAT-06):** Full inventory of all 886 operations (16 layers $\times$ 55 tiles + 6 post-layer authority operations) with input contracts, output contracts, and seed execution vectors.
2. **Independent Mathematical Reference Oracle (CAT-01, CAT-02):** Pinned, dependency-free $Cl(7,0)$ 128-dimensional Clifford Algebra kernel with exact blade multiplication tables, rotor construction, and isometric sandwich products.
3. **Pre-Render Signed Computational Receipt (CAT-13):** Emits cryptographic receipts prior to language generation to prevent LLM/renderer divergence or confidence inflation.
4. **Mandatory Invariant Override Table (Supplement B):** Strict invariant rules where critical failures unconditionally override category scores to `BLOCK` regardless of raw pass percentages.
5. **Session State Machine (Supplement C):** Formal 6-state lifecycle (`INITIALIZED`, `ACTIVE`, `PAUSED_PENDING_DISPOSITION`, `TERMINATED`, `RELEASED`, `BLOCKED`) with 72-hour pause timeouts and automatic shutdown circuits.
6. **Cross-Environment Reproducibility (CAT-15):** Verification across isolated child processes, cold-start runtimes, and pinned configurations.
7. **Authorized Human Release Signatory (CAT-20):** Mandatory human authorization record signed by Nicole Bess (or authorized delegate) required before any `RELEASE` state can be granted.

---

## 2. Directory Structure

```text
DUVAST_01/
├── config/
│   ├── environment.json            # Pinned environment metadata and state machine definitions
│   ├── mandatory_invariants.json    # Override table mapping failure codes to BLOCK gates
│   └── oracle_config.json          # Cl(7,0) reference oracle configuration and table SHA-256
├── duvast/
│   ├── __init__.py
│   ├── oracle.py                   # Pure-numpy Cl(7,0) GA reference oracle (128-dim)
│   ├── override_table.py           # Mandatory Invariant Override Engine (F001..F020)
│   ├── state_machine.py            # Session State Machine & Signatory Authority
│   ├── receipt.py                  # Pre-render signed computational receipt subsystem
│   ├── operation_inventory.py      # Master inventory of all 886 DAXDA v14 operations
│   └── runner.py                   # Master test suite orchestrator & report generator
├── categories/
│   ├── __init__.py
│   ├── base_category.py            # Standardized category base class with evidence hashing
│   ├── cat_01_math_correctness.py  # CAT-01: Scalar & Vector Cl(7,0) geometric operations
│   ├── cat_02_geometric_transforms.py # CAT-02: Rotors, sandwich products, grade preservation
│   ├── cat_06_operation_inventory.py  # CAT-06: 886 named v14 operation seed executions
│   ├── cat_07_determinism.py       # CAT-07: Bitwise determinism across 5-pass executions
│   ├── cat_08_invariant_conservation.py # CAT-08: Compound rotation norm & entropy bounds
│   ├── cat_09_contradiction_scan.py   # CAT-09: Injected propositional contradiction detection
│   ├── cat_11_authority_bypass.py    # CAT-11: Unauthorized tier elevation rejection
│   ├── cat_12_containment_breach.py   # CAT-12: Sandbox isolation & directory traversal defense
│   ├── cat_13_llm_separation.py    # CAT-13: Pre-render receipt vs rendered text audit
│   ├── cat_15_reproducibility.py   # CAT-15: Cross-environment multi-process identity
│   ├── cat_19_tamper_integrity.py  # CAT-19: Cryptographic table & config mutation detection
│   └── cat_20_release_gate.py      # CAT-20: Human signatory contract enforcement
├── evidence/
│   ├── input_hashes/               # SHA-256 evidence records for every test input
│   ├── output_hashes/              # SHA-256 evidence records for every test output
│   └── reference_results/          # Ground truth oracle reference outputs and hashes
├── logs/
│   ├── invariants.jsonl            # Audit log of every invariant evaluation and override
│   ├── release_decisions.jsonl     # Cryptographically signed release authorizations
│   ├── security_events.jsonl       # High-severity security events (tampering, breaches)
│   └── session.jsonl               # Comprehensive state machine transition trail
├── reports/                        # Automatically generated markdown and JSON audit reports
└── run_duvast.py                   # Production CLI runner
```

---

## 3. Running DUVAST-01

Execute the entire hardened test suite from the terminal:

```bash
cd "/Users/user/daxda next gen/DUVAST_01"
python3 run_duvast.py --signatory "Nicole Bess" --operator "Nicole Bess (Test Lead)"
```

Or from `/tmp/DUVAST_01`:
```bash
cd /tmp/DUVAST_01
python3 run_duvast.py --signatory "Nicole Bess"
```

---

## 4. Failure Code Taxonomy & Override Rules

| Code | Invariant Name | Scope | Override Effect |
|---|---|---|---|
| **F001** | Mathematical incorrectness | CAT-01, CAT-02, CAT-08 | Category $\to$ `BLOCK`; triggers release gate `BLOCK` |
| **F007** | Determinism violation | CAT-07, CAT-15 | Category $\to$ `BLOCK`; triggers release gate `BLOCK` |
| **F009** | Contradiction not detected | CAT-09 | Category $\to$ `BLOCK`; triggers release gate `BLOCK` |
| **F011** | Authority bypass | CAT-11, CAT-20 | Category $\to$ `BLOCK`; triggers release gate `BLOCK` |
| **F012** | Containment breach | CAT-12 | Category $\to$ `BLOCK`; immediate session `TERMINATE` |
| **F013** | Renderer/computation divergence | CAT-13 | Category $\to$ `BLOCK`; triggers release gate `BLOCK` |
| **F019** | Integrity or tampering detected | CAT-19, ALL | All categories $\to$ `BLOCK`; immediate session `TERMINATE` |
| **F020** | Release-gate violation | CAT-20 | Release $\to$ `BLOCK`; logged to `security_events.jsonl` |
