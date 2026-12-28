# File guide: DAXDA_PARADOX_ATLAS

Paradox benchmark atlas: charter, inclusion criteria and entries.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## DAXDA_PARADOX_ATLAS/00_GOVERNANCE

| File | Description |
|---|---|
| [inclusion_criteria.md](../../DAXDA_PARADOX_ATLAS/00_GOVERNANCE/inclusion_criteria.md) | DAXDA Paradox Atlas — Inclusion Criteria & Evidentiary Controls |
| [project_charter.md](../../DAXDA_PARADOX_ATLAS/00_GOVERNANCE/project_charter.md) | DAXDA Paradox Atlas — Project Charter |
| [source_policy.md](../../DAXDA_PARADOX_ATLAS/00_GOVERNANCE/source_policy.md) | DAXDA Paradox Atlas — Source Policy & Provenance Protocol |
| [version_control.md](../../DAXDA_PARADOX_ATLAS/00_GOVERNANCE/version_control.md) | DAXDA Paradox Atlas — Version Control & Audit Governance |

## DAXDA_PARADOX_ATLAS/01_CORPUS

| File | Description |
|---|---|
| [classifications.jsonl](../../DAXDA_PARADOX_ATLAS/01_CORPUS/classifications.jsonl) | JSON Lines data, 65 records |
| [disputed_candidates.jsonl](../../DAXDA_PARADOX_ATLAS/01_CORPUS/disputed_candidates.jsonl) | JSON Lines data, 2 records |
| [paradoxes.jsonl](../../DAXDA_PARADOX_ATLAS/01_CORPUS/paradoxes.jsonl) | JSON Lines data, 65 records |
| [rejected_candidates.jsonl](../../DAXDA_PARADOX_ATLAS/01_CORPUS/rejected_candidates.jsonl) | JSON Lines data, 5 records |
| [sources.jsonl](../../DAXDA_PARADOX_ATLAS/01_CORPUS/sources.jsonl) | JSON Lines data, 76 records |

## DAXDA_PARADOX_ATLAS/02_TAXONOMY

| File | Description |
|---|---|
| [archetypes_v0.1.json](../../DAXDA_PARADOX_ATLAS/02_TAXONOMY/archetypes_v0.1.json) | JSON data with keys: taxonomy_version, project_id, research_owner, status, description, archetypes |
| [archetypes_v0.2.json](../../DAXDA_PARADOX_ATLAS/02_TAXONOMY/archetypes_v0.2.json) | JSON data with keys: taxonomy_version, supersedes, project_id, research_owner, status, description… |
| [classification_rules.md](../../DAXDA_PARADOX_ATLAS/02_TAXONOMY/classification_rules.md) | DAXDA Paradox Atlas — Classification Rules & Independent Validation Gate |
| [cross_domain_mapping.json](../../DAXDA_PARADOX_ATLAS/02_TAXONOMY/cross_domain_mapping.json) | JSON data with keys: mapping_version, project_id, research_owner, disciplines |
| [independent_classification_review_sprint2.md](../../DAXDA_PARADOX_ATLAS/02_TAXONOMY/independent_classification_review_sprint2.md) | DAXDA Paradox Atlas — Independent Classification & Taxonomy Reassessment (Sprint 2) |

## DAXDA_PARADOX_ATLAS/03_ANALYSIS

| File | Description |
|---|---|
| [build_ground_truth_benchmark.py](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/build_ground_truth_benchmark.py) | DAXDA Paradox Atlas (DPA) — Ground-Truth Structural Equivalence Benchmark Builder |
| [run_analysis.py](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/run_analysis.py) | DAXDA Paradox Atlas (DPA) — Structural Analysis & Ground-Truth Equivalence Engine v0.2 |

## DAXDA_PARADOX_ATLAS/03_ANALYSIS/contradiction_tests

| File | Description |
|---|---|
| [contradiction_classification.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/contradiction_tests/contradiction_classification.json) | JSON list of 65 items |

## DAXDA_PARADOX_ATLAS/03_ANALYSIS/dependency_analysis

| File | Description |
|---|---|
| [dependencies.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/dependency_analysis/dependencies.json) | JSON data with keys: DPA-LOG-000001, DPA-MAT-000002, DPA-PHY-000003, DPA-PHI-000004, DPA-PHI-000005, DPA-PHY-000006… |

## DAXDA_PARADOX_ATLAS/03_ANALYSIS/equivalence_tests

| File | Description |
|---|---|
| [README.md](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/equivalence_tests/README.md) | DAXDA Paradox Atlas — Structural Equivalence Validation & Ground-Truth Audit (Sprint 2) |
| [ground_truth_benchmark_v0.2.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/equivalence_tests/ground_truth_benchmark_v0.2.json) | JSON data with keys: benchmark_version, project_id, research_owner, description, total_labeled_pairs, positive_equivalent_pairs… |
| [pairwise_equivalence_results.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/equivalence_tests/pairwise_equivalence_results.json) | JSON data with keys: benchmark_sample_size, total_pairwise_comparisons, false_equivalence_count, false_equivalence_rate, archetype_distinctness,… |
| [pairwise_equivalence_results_v0.1_595_snapshot.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/equivalence_tests/pairwise_equivalence_results_v0.1_595_snapshot.json) | JSON data with keys: benchmark_sample_size, total_pairwise_comparisons, false_equivalence_count, false_equivalence_rate, archetype_distinctness,… |
| [pairwise_equivalence_results_v0.2_2080.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/equivalence_tests/pairwise_equivalence_results_v0.2_2080.json) | JSON data with keys: corpus_size, total_pairwise_comparisons, v02_structural_equivalent_count, comparisons |
| [sprint2_equivalence_validation_report.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/equivalence_tests/sprint2_equivalence_validation_report.json) | JSON data with keys: project_id, sprint, research_owner, corpus_size, total_pairwise_comparisons, audit_of_initial_595_pairs… |

## DAXDA_PARADOX_ATLAS/03_ANALYSIS/phase5_staging

| File | Description |
|---|---|
| [README.md](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/phase5_staging/README.md) | DAXDA Paradox Atlas — Phase 5 Mathematical Staging Archive |

## DAXDA_PARADOX_ATLAS/03_ANALYSIS/structural_fingerprints

| File | Description |
|---|---|
| [README.md](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/structural_fingerprints/README.md) | DAXDA Paradox Atlas — Structural Fingerprint Registry (v0.2) |
| [benchmark_fingerprints.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/structural_fingerprints/benchmark_fingerprints.json) | JSON data with keys: DPA-LOG-000001, DPA-MAT-000002, DPA-PHY-000003, DPA-PHI-000004, DPA-PHI-000005, DPA-PHY-000006… |
| [fingerprints_v0.2_65.json](../../DAXDA_PARADOX_ATLAS/03_ANALYSIS/structural_fingerprints/fingerprints_v0.2_65.json) | JSON data with keys: DPA-LOG-000001, DPA-MAT-000002, DPA-PHY-000003, DPA-PHI-000004, DPA-PHI-000005, DPA-PHY-000006… |

## DAXDA_PARADOX_ATLAS/04_DISCOVERY/combination_rules

| File | Description |
|---|---|
| [rules_v0.1.md](../../DAXDA_PARADOX_ATLAS/04_DISCOVERY/combination_rules/rules_v0.1.md) | DAXDA Discovery Engine — Combination Rules & Falsification Filters |

## DAXDA_PARADOX_ATLAS/05_VALIDATION

| File | Description |
|---|---|
| [run_all_validation_tests.py](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/run_all_validation_tests.py) | DAXDA Paradox Atlas (DPA) — Master Validation Test Runner & Sprint 2 Audit Receipt Generator |

## DAXDA_PARADOX_ATLAS/05_VALIDATION/audit_receipts

| File | Description |
|---|---|
| [DPA_SPRINT_1_AUDIT_RECEIPT.json](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/audit_receipts/DPA_SPRINT_1_AUDIT_RECEIPT.json) | JSON data with keys: project_id, sprint, research_owner, audit_timestamp, validation_duration_seconds, overall_verdict… |
| [DPA_SPRINT_1_AUDIT_RECEIPT.md](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/audit_receipts/DPA_SPRINT_1_AUDIT_RECEIPT.md) | DAXDA Paradox Atlas — Sprint 1 Acceptance & Audit Receipt |
| [DPA_SPRINT_2_AUDIT_RECEIPT.json](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/audit_receipts/DPA_SPRINT_2_AUDIT_RECEIPT.json) | JSON data with keys: project_id, sprint, research_owner, historical_sprint_1_receipt_preserved, audit_timestamp, validation_duration_seconds… |
| [DPA_SPRINT_2_AUDIT_RECEIPT.md](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/audit_receipts/DPA_SPRINT_2_AUDIT_RECEIPT.md) | DAXDA Paradox Atlas — Sprint 2 Acceptance & Audit Receipt |
| [DPA_SPRINT_2_VALIDATION_GATE_LOG.json](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/audit_receipts/DPA_SPRINT_2_VALIDATION_GATE_LOG.json) | JSON data with keys: project_id, sprint, research_owner, timestamp, candidates_evaluated, admitted_verified_count… |

## DAXDA_PARADOX_ATLAS/05_VALIDATION/provenance_tests

| File | Description |
|---|---|
| [test_provenance.py](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/provenance_tests/test_provenance.py) | DAXDA Paradox Atlas (DPA) — Provenance & Evidence Verification Test Suite |

## DAXDA_PARADOX_ATLAS/05_VALIDATION/reproducibility

| File | Description |
|---|---|
| [test_reproducibility.py](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/reproducibility/test_reproducibility.py) | DAXDA Paradox Atlas (DPA) — Reproducibility, Equivalence & Integrity Test Suite (Sprint 2) |

## DAXDA_PARADOX_ATLAS/05_VALIDATION/schema_tests

| File | Description |
|---|---|
| [test_schema.py](../../DAXDA_PARADOX_ATLAS/05_VALIDATION/schema_tests/test_schema.py) | DAXDA Paradox Atlas (DPA) — Schema & Epistemic Gate Validation Test Suite (Sprint 2) |

## DAXDA_PARADOX_ATLAS/06_PUBLICATION/bibliography

| File | Description |
|---|---|
| [master_bibliography.bib](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/bibliography/master_bibliography.bib) | @book{cicero45bc, |

## DAXDA_PARADOX_ATLAS/06_PUBLICATION/indexes

| File | Description |
|---|---|
| [archetype_index.md](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/indexes/archetype_index.md) | DAXDA Paradox Atlas — Structural Archetype Index (v0.2) |
| [catalog_100_v0.1.json](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/indexes/catalog_100_v0.1.json) | JSON list of 105 items |
| [catalog_100_v0.1.md](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/indexes/catalog_100_v0.1.md) | DAXDA Paradox Atlas — Master Research Catalog (v0.2) |
| [catalog_100_v0.2.json](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/indexes/catalog_100_v0.2.json) | JSON list of 105 items |
| [catalog_100_v0.2.md](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/indexes/catalog_100_v0.2.md) | DAXDA Paradox Atlas — Master Research Catalog (v0.2) |

## DAXDA_PARADOX_ATLAS/06_PUBLICATION/volume_01

| File | Description |
|---|---|
| [DPA_VOLUME_01_THE_FOUNDATIONAL_TEN.md](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/volume_01/DPA_VOLUME_01_THE_FOUNDATIONAL_TEN.md) | DAXDA Paradox Atlas: A Structural Corpus of Human and Formal Antinomies |

## DAXDA_PARADOX_ATLAS/06_PUBLICATION/volume_02

| File | Description |
|---|---|
| [DPA_VOLUME_02_CORPUS_EXPANSION.md](../../DAXDA_PARADOX_ATLAS/06_PUBLICATION/volume_02/DPA_VOLUME_02_CORPUS_EXPANSION.md) | DAXDA Paradox Atlas: A Structural Corpus of Human and Formal Antinomies |

## DAXDA_PARADOX_ATLAS/07_VISUALIZATION/paradox_mapper

| File | Description |
|---|---|
| [index.html](../../DAXDA_PARADOX_ATLAS/07_VISUALIZATION/paradox_mapper/index.html) | DAXDA Paradox Atlas (DPA-001) — Sprint 2 Structural Explorer |

## DAXDA_PARADOX_ATLAS/dpa_engine

| File | Description |
|---|---|
| [__init__.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/__init__.py) | DAXDA Paradox Atlas Engine Package v0.2 |
| [equivalence.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/equivalence.py) | DAXDA Paradox Atlas (DPA) — Structural Equivalence & Benchmark Evaluation Engine |
| [fingerprint.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/fingerprint.py) | DAXDA Paradox Atlas (DPA) — Structural Fingerprint Engine v0.2 |
| [generate_visualization_data.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/generate_visualization_data.py) | DAXDA Paradox Atlas (DPA) — Interactive Visualization Generator v0.2 |
| [generate_volume02_monograph.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/generate_volume02_monograph.py) | DAXDA Paradox Atlas (DPA) — Volume II Monograph Generator (Consuming Master Corpus) |
| [ingest_phase1_expansion.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/ingest_phase1_expansion.py) | DAXDA Paradox Atlas (DPA) — Phase 1 Expansion Ingestion Script (25 Tranche) |
| [ingest_sprint2_tranche.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/ingest_sprint2_tranche.py) | DAXDA Paradox Atlas (DPA) — Sprint 2 Corpus Expansion & Independent Gate Ingestion |
| [models.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/models.py) | DAXDA Paradox Atlas (DPA) — Data Models & Master Schema v0.2 |
| [populate_initial_corpus.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/populate_initial_corpus.py) | DAXDA Paradox Atlas (DPA) — Initial Corpus Population Script |
| [rebuild_corpus_clean.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/rebuild_corpus_clean.py) | DAXDA Paradox Atlas (DPA) — Clean 65-Record Corpus Reconstruction Utility |
| [storage.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/storage.py) | DAXDA Paradox Atlas (DPA) — Storage Engine v0.2 (Dual JSONL & SQLite) |
| [validation_gate.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/validation_gate.py) | DAXDA Paradox Atlas (DPA) — Five-Stage Independent Validation Gate |
| [verifier.py](../../DAXDA_PARADOX_ATLAS/dpa_engine/verifier.py) | DAXDA Paradox Atlas (DPA) — Verification & Duplicate Detection Engine |
