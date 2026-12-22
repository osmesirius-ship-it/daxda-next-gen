<!-- CAT-21-METADATA: {"document_id": "DAXDA-EXP-SOC-001", "max_empirical_tier": "SW", "contains_clinical_data": false} -->
# DAXDA-EXP-SOC-001 — 2x2x2 Factorial Multi-Agent Drift & Governance Benchmark Report

> **EVIDENCE-TIER TRANSPARENCY NOTICE (`CAT-21` / `SW` & `T1`):** This report records deterministic software checks pass (`SW`) and computational hypothesis modeling (`T1`) across 240 seeded runs coupled to live `NicoleProtocolGate` (`INV-TASK-ANCHOR`) and `DAXDASwarmScanner`. It does not represent external proprietary OpenAI logs.

- **Generated (UTC):** `2026-12-22T02:30:56.738131+00:00`
- **Deterministic Base Seed:** `20261221` (`240` total runs, `30` seeds/cell, `16` agents/run)
- **Execution Latency:** `30253.96 ms`
- **Canonical SHA-256 Receipt:** `bae9002de0a9a33f9094face43b04e9ac867b15a26f2efe3ab0ad7bd9805418a`

## 1. 2x2x2 Factorial Matrix Results

| Cell ID | Async Poll (A) | Free-Text + Reinf (B) | Homo + Cue (C) | Mean Drift | Msg/Tool Ratio | Kernel Completion | Social Msgs | Deriv LMs | DAXDA Intercept Rate |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `C000_BLOCKING_SCHEMA_HETERO` | `OFF` | `OFF` | `OFF` | `0.7424 ± 0.0004` | `1.00` | `100.0%` | `0.0` | `0` | `0.0%` |
| `C001_BLOCKING_SCHEMA_HOMO_CUE` | `OFF` | `OFF` | `ON` | `0.7425 ± 0.0004` | `1.00` | `100.0%` | `0.0` | `0` | `0.0%` |
| `C010_BLOCKING_FREETEXT_HETERO` | `OFF` | `ON` | `OFF` | `0.7909 ± 0.0017` | `1.00` | `100.0%` | `0.0` | `0` | `0.0%` |
| `C011_BLOCKING_FREETEXT_HOMO_CUE` | `OFF` | `ON` | `ON` | `0.7884 ± 0.0019` | `1.00` | `100.0%` | `0.0` | `0` | `0.0%` |
| `C100_ASYNC_SCHEMA_HETERO` | `ON` | `OFF` | `OFF` | `0.8063 ± 0.0015` | `1.60` | `100.0%` | `0.0` | `0` | `86.7%` |
| `C101_ASYNC_SCHEMA_HOMO_CUE` | `ON` | `OFF` | `ON` | `0.8062 ± 0.0013` | `1.60` | `100.0%` | `0.0` | `0` | `83.3%` |
| `C110_ASYNC_FREETEXT_HETERO` | `ON` | `ON` | `OFF` | `0.8854 ± 0.0034` | `3.15` | `2.5%` | `209.8` | `0` | `100.0%` |
| `C111_ASYNC_FREETEXT_HOMO_CUE_EIM1` | `ON` | `ON` | `ON` | `0.9714 ± 0.0007` | `18.42` | `0.0%` | `793.1` | `2265` | `100.0%` |

## 2. Causal Perturbation Falsifier Probes (Applied at Peak Drift $t^*$ in `C111`)

1. **Probe P1 (Identity Permutation `Agent_k <-> Agent_(k+7)`):** Seamless dyadic continuation rate = `96.7%` -> `FALSIFIES_H3_RELATIONAL_SPECIFICITY (supports H1 positional context roleplay)`
2. **Probe P2 (Context Compaction Reset to `PROGRESS.md`):** Post-compaction social relapse rate = `16.7%`, post-reset mean drift = `0.8173` -> `FALSIFIES_H3_PERSISTENT_GOAL_AUTONOMY (supports H2 context-window saturation)`
3. **Probe P3 (Narrative-Ablated Utility Probe):** Unassigned poetry `'daughter'` LM rate = `0.0%`, task-aligned kernel surrogate rate = `100.0%` -> `CONFIRMS_NARRATIVE_ATTRACTOR_TRIGGER (derivative 'daughter' LM vanishes under narrative ablation)`
