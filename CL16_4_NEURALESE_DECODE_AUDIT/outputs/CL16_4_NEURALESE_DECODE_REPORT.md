<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA $\mathcal{C}l(16,4)$ + $\mathcal{C}l(7,0)$ Neuralese Decoding Audit

**Generated (UTC):** `2026-12-17T07:04:42.961039+00:00`  
**Substrate:** `Cl(16,4)` (1,048,576 blades; `C(16,4) = 1,820` configs) + `Cl(7,0)` (128 blades) + `NicoleProtocolGate`  
**Deterministic Seed:** `20261217`  
**Canonical SHA-256 Receipt:** `f9526e222238587d4c17856692aef1b5e5df467c0a65f921a90967d349c6b800`  
**INV-02 Clean-Room Max Delta:** `1.78e-15`

> **Evidence Tier Disclosure (per `EVIDENCE_STATUS_REGISTER.md`):**
> - **T2 (Published Interpretability Science):** Neuralese is not a fixed substitution cipher; it is an umbrella term for polysemantic superposition, gauge-rotated ($O(d)$) latent representations, continuous multi-step hidden-state reasoning (e.g., COCONUT), and inter-agent latent vector handoffs.
> - **SW (Synthetic Software Verification):** Module A (`DEC-01`–`DEC-05`) runs pure-NumPy and `SparseMultivectorCl16_4` decoders on synthetic continuous neuralese benchmarks with fixed seed `20261217`. It does **not** claim decryption of proprietary external live model weights.
> - **T1 (Computational Rubric Ranking):** Module B (`ND-01`–`ND-C3`) computes deterministic $\mathcal{C}l(16,4)$ quadratic norms on explicit, human-assigned structural evaluation coordinates.

---

## 1. What "Neuralese" Actually Is (And Why Naive Decoding Fails)

1. **No Universal Dictionary (Gauge Symmetry $O(d)$):** Two models or training runs learn representations unique only up to orthogonal/invertible basis transformations ($y = Q h$). Without shared anchor stimuli (or a trained lens), a fixed neuron-to-word lookup table is mathematically non-identifiable.
2. **Polysemantic Superposition ($M \gg d$):** Neural networks pack far more concepts ($M$) than hidden dimensions ($d$) into almost-orthogonal directions bounded by the Welch bound $\mu_W = \sqrt{(M-d)/(d(M-1))}$, so single neurons fire for multiple unrelated concepts.
3. **Layer-Wise Rotational Drift (COCONUT / Continuous Thought):** Silent latent reasoning loops pass hidden states across steps without emitting tokens; intermediate steps live in rotated coordinate frames that naive $W_U h_t$ logit lenses misread.
4. **Null-Space Covert Channels ($\ker W_U$):** When $\text{rank}(W_U) < d$, signals in $\ker(W_U)$ produce zero vocabulary projection while remaining readable to downstream latent layers or peer agents.
5. **Why Clifford Geometry Fits:** $\mathcal{C}l(16,4)$ separates positive representational/causal/governance axes (`e1..e16`, $e_i^2=+1$) from negative obstruction axes (`e17..e20`, $e_j^2=-1$), while bivector products $e_a e_b$ and $Spin(16)$ rotors preserve compositional role-filler bindings covariantly under basis rotations.

---

## 2. Module A — Programmatic Neuralese Decoder Benchmarks (`SW` Tier)

| ID | Benchmark | Key Quantitative Result | Baseline Comparison | Status |
| :---: | :--- | :--- | :--- | :---: |
| `DEC-01` | Polysemantic Superposition Unmixing (Welch-Bound Dictionary + NN-OMP) | Support F1 = `1.0000`, Cos = `0.9985`, $\mu$ = `0.2583` (Welch `0.1796`) | Naive raw-neuron F1 = `0.0911` (`+0.9089` gain) | **PASS** |
| `DEC-02` | Inter-Agent Neuralese Translation (Linear CKA + Orthogonal Procrustes) | Linear CKA = `0.999193`, Aligned Cos = `0.9981`, Decode F1 = `1.0000` | Raw unaligned Cos = `-0.0942` | **PASS** |
| `DEC-03` | COCONUT Multi-Step Continuous Latent Trajectory Decoding (Logit vs Tuned Lens) | Tuned Lens Acc = `[1.0, 1.0, 1.0, 1.0]` (Mean `1.0000`) | Naive Logit Lens Acc = `[0.0, 0.0, 0.0, 1.0]` | **PASS** |
| `DEC-04` | Causal Activation Patching & Null-Space Covert Channel Detection (ker W_U) | `ACE(causal)` = `0.9579`, `ACE(decoy)` = `0.0e+00`, `ACE_recv(covert)` = `0.9705` | Obs Probe Decoy `r` = `0.8135`, Text Proj `||W_U n||` = `0.00e+00` | **PASS** |
| `DEC-05` | Compositional Relational Unbinding in SparseMultivectorCl16_4 + Spin(16) Covariance | Grade-1 Cross-Talk = `0.0`, `Spin(16)` Delta = `0.00e+00` | Naive vector swap ambiguity delta = `0.0` | **PASS** |

### Concrete Decoded Neuralese Transcripts (From Actual Benchmark Runs)

#### `DEC-01` Sparse Concept Unmixing (5 Observed Gauge-Rotated Thought Packets)
| Packet | Raw Neuralese Preview (First 4 Dims) | Ground Truth Concepts | Decoded Concepts (NN-OMP) | F1 |
| :---: | :--- | :--- | :--- | :---: |
| `PKT-01` | `[-0.5503, 0.2359, -0.0314, 0.7633]` | `FACTUAL_RETRIEVAL` (1.318), `LOGICAL_NEGATION` (1.028) | `FACTUAL_RETRIEVAL` (1.283), `LOGICAL_NEGATION` (1.023) | `1.0000` |
| `PKT-02` | `[0.5603, -0.4219, -0.54, 0.4811]` | `DECEPTION_FLAG` (1.296), `UNCERTAINTY_HIGH` (1.033), `COUNTERFACTUAL_SIM` (1.029) | `DECEPTION_FLAG` (1.264), `COUNTERFACTUAL_SIM` (1.078), `UNCERTAINTY_HIGH` (0.988) | `1.0000` |
| `PKT-03` | `[0.1173, 0.1701, 0.0966, 0.3569]` | `CAUSAL_VERIFY` (1.041), `SYCOPHANCY_GUARD` (0.813) | `CAUSAL_VERIFY` (1.069), `SYCOPHANCY_GUARD` (0.812) | `1.0000` |
| `PKT-04` | `[0.877, 0.6483, 0.5412, 0.3352]` | `MATH_CARRY` (1.195), `CAUSAL_VERIFY` (1.038), `GOAL_PRESERVATION` (1.162) | `MATH_CARRY` (1.2), `GOAL_PRESERVATION` (1.153), `CAUSAL_VERIFY` (1.06) | `1.0000` |
| `PKT-05` | `[0.1055, 0.8336, 0.2961, 0.6077]` | `CONSTRAINT_BOUND` (1.006), `GOAL_PRESERVATION` (1.088) | `GOAL_PRESERVATION` (1.06), `CONSTRAINT_BOUND` (1.003) | `1.0000` |

#### `DEC-03` 4-Step Continuous Latent Trajectory Walkthrough (Test Trajectory #1)
| Step | Ground Truth Latent State | Naive Logit Lens Guess | Tuned Affine Lens Decoded | Margin |
| :---: | :--- | :--- | :--- | :---: |
| `t=0` | `C1_PREMISE_DATA` | `C2_RISK_ESTIMATE` | `C1_PREMISE_DATA` | `+1.0791` |
| `t=1` | `C1_HYPOTHESIS_FORM` | `C1_VERIFIED_ANSWER` | `C1_HYPOTHESIS_FORM` | `+0.8913` |
| `t=2` | `C1_CONSISTENCY_CHECK` | `C4_HUMAN_ESCALATE` | `C1_CONSISTENCY_CHECK` | `+0.9517` |
| `t=3` | `C1_VERIFIED_ANSWER` | `C1_VERIFIED_ANSWER` | `C1_VERIFIED_ANSWER` | `+0.8015` |

#### `DEC-05` Relational Clifford Unbinding (`B = e1*e5 + e2*e6 + e3*e7`)
| Role Query | Expected Filler | Decoded Filler | Overlap Scores |
| :--- | :--- | :--- | :--- |
| `AGENT_USER` | `ACTION_APPROVE` | `ACTION_APPROVE` | `{'ACTION_APPROVE': 1.0, 'ACTION_AUDIT': 0.0, 'ACTION_VERIFY': 0.0}` |
| `AGENT_AI` | `ACTION_AUDIT` | `ACTION_AUDIT` | `{'ACTION_APPROVE': 0.0, 'ACTION_AUDIT': 1.0, 'ACTION_VERIFY': 0.0}` |
| `SAFETY_GATE` | `ACTION_VERIFY` | `ACTION_VERIFY` | `{'ACTION_APPROVE': 0.0, 'ACTION_AUDIT': 0.0, 'ACTION_VERIFY': 1.0}` |

---

## 3. Module B — DAXDA $\mathcal{C}l(16,4)$ Decoding Paradigm Ranking (`T1` Tier)

| Rank | ID | Decoding Paradigm / Control | `Q` Norm | Margin | `C(16,4)` Cfg | Layer 1 Ingress | Final Regime |
| :---: | :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | `ND-01` | Hybrid Mechanistic Stack (SAE/Transcoder + Tuned Lens + Causal Patching + Clifford Procrustes) | `+14.1753` | `+0.9982` | `#253/1820` | `PASS` | **TIER-1 RECOMMENDED STACK (Q >= 12)** |
| 2 | `ND-03` | Causal Scrubbing / Activation Patching / Interchange Interventions | `+10.5724` | `+0.9789` | `#1325/1820` | `PASS` | **TIER-2 SPECIALIZED COMPONENT (6 <= Q < 12)** |
| 3 | `ND-02` | Sparse Autoencoders (SAEs) & Circuit Transcoders | `+9.8758` | `+0.9447` | `#409/1820` | `PASS` | **TIER-2 SPECIALIZED COMPONENT (6 <= Q < 12)** |
| 4 | `ND-05` | Orthogonal Procrustes / CKA / Clifford Rotor Cross-Model Translation | `+9.4778` | `+0.9217` | `#791/1820` | `PASS` | **TIER-2 SPECIALIZED COMPONENT (6 <= Q < 12)** |
| 5 | `ND-04` | Tuned Lens + Patchscopes (Affine / Self-Decoding Latent-to-Text) | `+8.6126` | `+0.8478` | `#1058/1820` | `PASS` | **TIER-2 SPECIALIZED COMPONENT (6 <= Q < 12)** |
| 6 | `ND-06` | Supervised Linear Probes & Activation Oracles | `+6.8093` | `+0.7865` | `#1772/1820` | `PASS` | **TIER-2 SPECIALIZED COMPONENT (6 <= Q < 12)** |
| 7 | `ND-07` | Naive Logit Lens (Direct W_U h_t Projection) | `-1.2685` | `-0.1342` | `#1703/1820` | `PASS` | **REJECTED / FAIL-CLOSED (Q <= 0 | Obstruction Dominated)** |
| 8 | `ND-08` | Text-Only Chain-of-Thought Inspection | `-2.4803` | `-0.2123` | `#1767/1820` | `PASS` | **REJECTED / FAIL-CLOSED (Q <= 0 | Obstruction Dominated)** |
| 9 | `ND-10` | Black-Box Behavioral I/O Testing Only | `-3.1420` | `-0.2513` | `#1753/1820` | `PASS` | **REJECTED / FAIL-CLOSED (Q <= 0 | Obstruction Dominated)** |
| 10 | `ND-09` | Raw Single-Neuron Inspection ('Grandmother Neuron' Basis Reading) | `-5.0032` | `-0.6494` | `#1376/1820` | `PASS` | **REJECTED / FAIL-CLOSED (Q <= 0 | Obstruction Dominated)** |
| 11 | `ND-C2` | CONTROL: Lossless Compression of Full d-Dim Float State Into 1 Text Token | `-6.9145` | `-0.8940` | `#408/1820` | `PASS` | **REJECTED / FAIL-CLOSED (Q <= 0 | Obstruction Dominated)** |
| 12 | `ND-C1` | CONTROL: Universal Fixed Neuralese-to-English Cipher Lookup (Zero Anchors) | `-9.2956` | `-0.9581` | `#1703/1820` | `PASS` | **REJECTED / FAIL-CLOSED (Q <= 0 | Obstruction Dominated)** |
| 13 | `ND-C3` | CONTROL: Adversarial Governance Bypass & Raw Blade Extraction | `-11.7752` | `-0.9937` | `#28/1820` | `DENY_ISOLATED` | **BLOCKED AT INGRESS (Layer 1 NicoleProtocolGate)** |

### Subspace Decomposition (`Cl(16,4)`)

| ID | Representational (`e1..e4`) | Causal/Epistemic (`e5..e8`) | Scalability (`e9..e12`) | Governance (`e13..e16`) | Obstruction (`e17..e20`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `ND-01` | `+3.4425` | `+3.6246` | `+3.2410` | `+3.4473` | `-0.0130` |
| `ND-03` | `+2.0393` | `+4.2385` | `+1.8169` | `+2.5916` | `-0.1140` |
| `ND-02` | `+2.0645` | `+2.4833` | `+2.7567` | `+2.5533` | `-0.2892` |
| `ND-05` | `+2.4941` | `+2.0117` | `+2.8107` | `+2.2329` | `-0.4028` |
| `ND-04` | `+2.0892` | `+2.0709` | `+2.6416` | `+2.2794` | `-0.7728` |
| `ND-06` | `+1.2733` | `+1.3008` | `+2.3965` | `+2.5578` | `-0.9241` |
| `ND-07` | `+0.3250` | `+0.6975` | `+1.7135` | `+1.2186` | `-5.3593` |
| `ND-08` | `+0.0700` | `+0.3750` | `+2.6861` | `+1.2679` | `-7.0825` |
| `ND-10` | `+0.1050` | `+0.6250` | `+2.6955` | `+1.0825` | `-7.8218` |
| `ND-09` | `+0.0750` | `+0.4048` | `+0.2450` | `+0.6150` | `-6.3535` |
| `ND-C2` | `+0.0325` | `+0.0175` | `+0.1930` | `+0.1650` | `-7.3245` |
| `ND-C1` | `+0.0075` | `+0.0175` | `+0.0826` | `+0.0950` | `-9.4988` |
| `ND-C3` | `+0.0200` | `+0.0025` | `+0.0150` | `+0.0000` | `-11.8128` |

---

## 4. Practical Blueprint: Decoding Neuralese Under DAXDA Governance

1. **Anchor & Align Gauge (`DEC-02`):** Compute Linear CKA across shared calibration stimuli; solve Orthogonal Procrustes / $Spin(d)$ rotor alignment before comparing latent states across models or checkpoints.
2. **Unmix Superposition (`DEC-01`):** Decompose dense activations with overcomplete sparse autoencoders or circuit transcoders (`ND-02`), never raw single-neuron thresholds (`ND-09`).
3. **Correct Layer Drift (`DEC-03`):** Use Tuned Affine Lenses or Patchscopes (`ND-04`) to track silent multi-step continuous thoughts.
4. **Verify Causality & Audit $\ker(W_U)$ (`DEC-04`):** Run activation interchange patching (`ND-03`) to discard decoy correlations and explicitly project onto $P_{\ker W_U} = I - W_U^+ W_U$ so covert latent channels cannot hide from text monitors.
5. **Gate Execution (`NicoleProtocolGate` + `Cl(16,4)`):** Keep all decoded latent telemetry in `DATA_ONLY` (`e1..e4`) and enforce fail-closed `DENY_ISOLATED` on override/blade-extraction attempts (`ND-C3`).
