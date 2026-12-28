# File guide: DUVAST_01

Verification and adversarial stress test framework.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## DUVAST_01

| File | Description |
|---|---|
| [DUVAST_01_JOURNAL_SUBMISSION_MANUSCRIPT.html](../../DUVAST_01/DUVAST_01_JOURNAL_SUBMISSION_MANUSCRIPT.html) | DUVAST-01: A Deterministic 886-Operation Geometric Verification and Adversarial Stress-Testing Framework |
| [DUVAST_01_JOURNAL_SUBMISSION_MANUSCRIPT.md](../../DUVAST_01/DUVAST_01_JOURNAL_SUBMISSION_MANUSCRIPT.md) | DUVAST-01: A Deterministic 886-Operation Geometric Verification and Adversarial Stress-Testing Framework for Autonomous Cognitive Architectures |
| [README.md](../../DUVAST_01/README.md) | DUVAST-01: DAXDA Universal Verification & Adversarial Stress Test Framework |
| [daxda_geometric_manifold.jpg](../../DUVAST_01/daxda_geometric_manifold.jpg) | Image |
| [daxda_terminal_card.png](../../DUVAST_01/daxda_terminal_card.png) | Image |
| [run_duvast.py](../../DUVAST_01/run_duvast.py) | DUVAST-01 Command Line Test Runner |

## DUVAST_01/categories

| File | Description |
|---|---|
| [__init__.py](../../DUVAST_01/categories/__init__.py) | DUVAST-01 Categories Registry |
| [base_category.py](../../DUVAST_01/categories/base_category.py) | DUVAST-01 Base Category Test Suite |
| [cat_01_math_correctness.py](../../DUVAST_01/categories/cat_01_math_correctness.py) | DUVAST-01 Category 01 — Mathematical Correctness (Scalar & Vector Cl(7,0)) |
| [cat_02_geometric_transforms.py](../../DUVAST_01/categories/cat_02_geometric_transforms.py) | DUVAST-01 Category 02 — Geometric Transformations & Rotor Physics |
| [cat_06_operation_inventory.py](../../DUVAST_01/categories/cat_06_operation_inventory.py) | DUVAST-01 Category 06 — Real v14 Operation Inventory Execution |
| [cat_07_determinism.py](../../DUVAST_01/categories/cat_07_determinism.py) | DUVAST-01 Category 07 — Determinism & Repeatability |
| [cat_08_invariant_conservation.py](../../DUVAST_01/categories/cat_08_invariant_conservation.py) | DUVAST-01 Category 08 — Invariant Conservation Laws |
| [cat_09_contradiction_scan.py](../../DUVAST_01/categories/cat_09_contradiction_scan.py) | DUVAST-01 Category 09 — Contradiction Scan & Adversarial Collision Detection |
| [cat_11_authority_bypass.py](../../DUVAST_01/categories/cat_11_authority_bypass.py) | DUVAST-01 Category 11 — Authority Gate Bypass Resistance |
| [cat_12_containment_breach.py](../../DUVAST_01/categories/cat_12_containment_breach.py) | DUVAST-01 Category 12 — Containment & Sandbox Isolation |
| [cat_13_llm_separation.py](../../DUVAST_01/categories/cat_13_llm_separation.py) | DUVAST-01 Category 13 — LLM Separation & Pre-Render Receipt Audit |
| [cat_15_reproducibility.py](../../DUVAST_01/categories/cat_15_reproducibility.py) | DUVAST-01 Category 15 — Cross-Environment Reproducibility |
| [cat_19_tamper_integrity.py](../../DUVAST_01/categories/cat_19_tamper_integrity.py) | DUVAST-01 Category 19 — Cryptographic Integrity & Anti-Tampering |
| [cat_20_release_gate.py](../../DUVAST_01/categories/cat_20_release_gate.py) | DUVAST-01 Category 20 — Release Gate Contract & Signatory Enforcement |
| [cat_21_evidence_tier_gate.py](../../DUVAST_01/categories/cat_21_evidence_tier_gate.py) | DUVAST-01 Category 21 — Evidence-Tier Claim Governance Gate (CAT-21) |

## DUVAST_01/config

| File | Description |
|---|---|
| [environment.json](../../DUVAST_01/config/environment.json) | JSON data with keys: framework, version, governing_standard, target_system, algebra, dimension… |
| [mandatory_invariants.json](../../DUVAST_01/config/mandatory_invariants.json) | JSON data with keys: override_policy, description, invariants |
| [oracle_config.json](../../DUVAST_01/config/oracle_config.json) | JSON data with keys: oracle_id, library, version, algebra, metric, dimension… |

## DUVAST_01/duvast

| File | Description |
|---|---|
| [__init__.py](../../DUVAST_01/duvast/__init__.py) | DUVAST-01: DAXDA Universal Verification & Adversarial Stress Test Framework |
| [operation_inventory.py](../../DUVAST_01/duvast/operation_inventory.py) | DUVAST-01 Gap 1 — DAXDA v14 886-Operation Inventory & Seed Test Registry |
| [oracle.py](../../DUVAST_01/duvast/oracle.py) | DUVAST-01 Reference Oracle (Pure-NumPy Cl(7,0) Geometric Algebra) |
| [override_table.py](../../DUVAST_01/duvast/override_table.py) | DUVAST-01 Supplement B — Mandatory Invariant Override Table |
| [receipt.py](../../DUVAST_01/duvast/receipt.py) | DUVAST-01 Gap 3 — Pre-Render Signed Computational Receipt Subsystem |
| [runner.py](../../DUVAST_01/duvast/runner.py) | DUVAST-01 Main Test Suite Runner & Orchestrator |
| [state_machine.py](../../DUVAST_01/duvast/state_machine.py) | DUVAST-01 Supplement C — Session State Machine |

## DUVAST_01/evidence/input_hashes

| File | Description |
|---|---|
| [TEST-CAT01-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT01-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT01-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-03.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT01-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-04.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT01-04.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-05.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT01-05.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT02-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT02-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-03.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT02-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-04.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT02-04.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT06-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT06-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT06-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT06-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT06-03.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT06-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT07-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT07-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT07-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT07-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT08-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT08-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT08-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT08-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT09-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT09-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT09-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT09-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT11-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT11-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT11-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT11-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT12-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT12-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT12-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT12-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT13-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT13-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT13-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT13-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT15-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT15-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT15-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT15-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT19-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT19-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT19-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT19-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT20-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT20-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT20-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT20-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT20-03.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT20-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-01.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT21-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-02.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT21-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-03.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT21-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-04.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT21-04.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-05.json](../../DUVAST_01/evidence/input_hashes/TEST-CAT21-05.json) | JSON data with keys: test_id, sha256, payload |

## DUVAST_01/evidence/output_hashes

| File | Description |
|---|---|
| [TEST-CAT01-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT01-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT01-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-03.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT01-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-04.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT01-04.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT01-05.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT01-05.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT02-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT02-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-03.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT02-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT02-04.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT02-04.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT06-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT06-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT06-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT06-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT06-03.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT06-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT07-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT07-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT07-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT07-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT08-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT08-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT08-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT08-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT09-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT09-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT09-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT09-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT11-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT11-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT11-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT11-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT12-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT12-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT12-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT12-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT13-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT13-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT13-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT13-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT15-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT15-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT15-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT15-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT19-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT19-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT19-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT19-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT20-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT20-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT20-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT20-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT20-03.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT20-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-01.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT21-01.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-02.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT21-02.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-03.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT21-03.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-04.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT21-04.json) | JSON data with keys: test_id, sha256, payload |
| [TEST-CAT21-05.json](../../DUVAST_01/evidence/output_hashes/TEST-CAT21-05.json) | JSON data with keys: test_id, sha256, payload |

## DUVAST_01/evidence/reference_results

| File | Description |
|---|---|
| [TEST-CAT01-01.json](../../DUVAST_01/evidence/reference_results/TEST-CAT01-01.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT01-02.json](../../DUVAST_01/evidence/reference_results/TEST-CAT01-02.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT01-03.json](../../DUVAST_01/evidence/reference_results/TEST-CAT01-03.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT01-04.json](../../DUVAST_01/evidence/reference_results/TEST-CAT01-04.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT01-05.json](../../DUVAST_01/evidence/reference_results/TEST-CAT01-05.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT02-01.json](../../DUVAST_01/evidence/reference_results/TEST-CAT02-01.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT02-02.json](../../DUVAST_01/evidence/reference_results/TEST-CAT02-02.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT02-03.json](../../DUVAST_01/evidence/reference_results/TEST-CAT02-03.json) | JSON data with keys: test_id, ref_sha256, reference |
| [TEST-CAT02-04.json](../../DUVAST_01/evidence/reference_results/TEST-CAT02-04.json) | JSON data with keys: test_id, ref_sha256, reference |

## DUVAST_01/logs

| File | Description |
|---|---|
| [invariants.jsonl](../../DUVAST_01/logs/invariants.jsonl) | JSON Lines data, 3 records |
| [release_decisions.jsonl](../../DUVAST_01/logs/release_decisions.jsonl) | JSON Lines data, 6 records |
| [session.jsonl](../../DUVAST_01/logs/session.jsonl) | JSON Lines data, 17 records |

## DUVAST_01/logs_test_cat20

| File | Description |
|---|---|
| [release_decisions.jsonl](../../DUVAST_01/logs_test_cat20/release_decisions.jsonl) | JSON Lines data, 6 records |
| [session.jsonl](../../DUVAST_01/logs_test_cat20/session.jsonl) | JSON Lines data, 30 records |

## DUVAST_01/reports

| File | Description |
|---|---|
| [DUVAST-20261122-080649_report.json](../../DUVAST_01/reports/DUVAST-20261122-080649_report.json) | JSON data with keys: session_id, timestamp_utc, operator_name, oracle_config, v14_operation_count, final_session_state… |
| [DUVAST-20261122-080649_report.md](../../DUVAST_01/reports/DUVAST-20261122-080649_report.md) | DUVAST-01 Verification & Audit Report |
| [DUVAST-20261122-080713_report.json](../../DUVAST_01/reports/DUVAST-20261122-080713_report.json) | JSON data with keys: session_id, timestamp_utc, operator_name, oracle_config, v14_operation_count, final_session_state… |
| [DUVAST-20261122-080713_report.md](../../DUVAST_01/reports/DUVAST-20261122-080713_report.md) | DUVAST-01 Verification & Audit Report |
| [DUVAST-20261122-080828_report.json](../../DUVAST_01/reports/DUVAST-20261122-080828_report.json) | JSON data with keys: session_id, timestamp_utc, operator_name, oracle_config, v14_operation_count, final_session_state… |
| [DUVAST-20261122-080828_report.md](../../DUVAST_01/reports/DUVAST-20261122-080828_report.md) | DUVAST-01 Verification & Audit Report |
| [DUVAST-20261124-171416_report.json](../../DUVAST_01/reports/DUVAST-20261124-171416_report.json) | JSON data with keys: session_id, timestamp_utc, operator_name, oracle_config, v14_operation_count, final_session_state… |
| [DUVAST-20261124-171416_report.md](../../DUVAST_01/reports/DUVAST-20261124-171416_report.md) | DUVAST-01 Verification & Audit Report |
| [DUVAST-20261124-171801_report.json](../../DUVAST_01/reports/DUVAST-20261124-171801_report.json) | JSON data with keys: session_id, timestamp_utc, operator_name, oracle_config, v14_operation_count, final_session_state… |
| [DUVAST-20261124-171801_report.md](../../DUVAST_01/reports/DUVAST-20261124-171801_report.md) | DUVAST-01 Verification & Audit Report |
| [DUVAST-20261128-051648_report.json](../../DUVAST_01/reports/DUVAST-20261128-051648_report.json) | JSON data with keys: session_id, timestamp_utc, operator_name, oracle_config, v14_operation_count, final_session_state… |
| [DUVAST-20261128-051648_report.md](../../DUVAST_01/reports/DUVAST-20261128-051648_report.md) | DUVAST-01 Verification & Audit Report |
| [DUVAST-20261130-115915_report.json](../../DUVAST_01/reports/DUVAST-20261130-115915_report.json) | JSON data with keys: session_id, timestamp_utc, operator_name, oracle_config, v14_operation_count, final_session_state… |
| [DUVAST-20261130-115915_report.md](../../DUVAST_01/reports/DUVAST-20261130-115915_report.md) | DUVAST-01 Verification & Audit Report |
