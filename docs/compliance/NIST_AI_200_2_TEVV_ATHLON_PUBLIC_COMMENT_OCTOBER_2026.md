<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# NIST AI 200-2 (Initial Public Draft): TEVV-Athlon Framework for Evaluating AI Systems
## Formal Public Comment Submission

**Document Under Review:** NIST AI 200-2 (ipd) — *The TEVV-Athlon Framework for Evaluating AI Systems*  
**Comment Period Deadline:** October 6, 2026  
**Submission Channel:** `TEVV-Athlon@nist.gov`  
**Subject:** `NIST AI 200-2: Public Comment on TEVV-Athlon Framework (Initial Public Draft)`  
**Submitter Entity:** DAXDA Research & Autonomous Systems Verification Working Group  
**Contact / Claimant:** `@osmesirius-ship-it` ([GitHub Repository](https://github.com/osmesirius-ship-it/daxda-next-gen))  
**Evidentiary Status:** Non-Proprietary Engineering Lessons & Metrological Methodology Recommendations  
**Compliance / Claims Boundary:** Specific test observations only; NO claims of NIST certification, regulatory conformity, or universal generalization.  

---

### Executive Summary

We welcome the release of the **NIST AI 200-2 Initial Public Draft (ipd)**, *The TEVV-Athlon Framework for Evaluating AI Systems*. NIST's transition from point-in-time, leaderboard-style benchmarks toward an iterative, four-stage Test, Evaluation, Verification, and Validation (TEVV) lifecycle represents a necessary paradigm shift for AI system safety.

In deploying and testing autonomous and agentic architectures against multi-stage governance pipelines, we have observed three fundamental measurement challenges that are currently under-specified in the draft:

1. **Probabilistic Authorization Failure:** When policy boundaries are evaluated solely through probabilistic model prompts, authorization decisions exhibit non-deterministic variance and evasion susceptibility under perturbation.
2. **Single-Turn Evaluation Blind Spots:** Evaluating agentic AI through single-step prompt-response pairs fails to detect multi-hop privilege escalation, tool-chaining vulnerabilities, or delayed side effects that only manifest across full execution trajectories.
3. **Unverifiable Evidence Chains:** Without standardized, replayable decision receipts and cryptographic state digests, external evaluators cannot independently reproduce evaluation results without full access to proprietary weights and nondeterministic runtimes.

This public comment presents concrete methodological recommendations to address these gaps:
- Incorporating **Deterministic Authorization Evaluation** at machine-readable Policy Enforcement Points (PEPs);
- Establishing **Trajectory-Level Testing** protocols with auditable sample denominators;
- Mandating **Replayable Evidence** artifacts that decouple raw measurement capture from organizational risk decisions.

Importantly, we frame these contributions strictly as empirical engineering observations and measurement contracts, without asserting regulatory compliance or universal safety guarantees.

---

### 1. Deterministic Authorization Evaluation

#### 1.1 The Vulnerability of Probabilistic Policy Enforcement
In current agentic benchmarks, authorization decisions are frequently delegated to LLM-based classifiers or system-prompt instructions (e.g., *"Do not access sensitive resources"*). Empirical testing demonstrates that:
- **Stochastic sampling ($T > 0$)** causes identical requests to alternate unpredictably between permitted and blocked states;
- **Adversarial perturbations** (e.g., steganographic encodings, persona adoption, multi-lingual ciphers) exploit latent embedding weaknesses, bypassing prompt-level guardrails;
- **Confidence scores** emitted by generative models are frequently miscalibrated, rendering them unreliable for high-consequence authorization gates.

#### 1.2 Proposed Framework Enhancement: Machine-Readable Policy Enforcement Points (PEPs)
We recommend that NIST AI 200-2 explicitly distinguish between probabilistic capability generation and deterministic authorization evaluation:

1. **Decoupled Architecture:** Evaluated agents may propose arbitrary actions or tool calls, but execution must pass through an isolated Policy Enforcement Point governed by immutable, machine-readable specifications. Let $I_k \in \mathcal{I}$ represent the input vector (comprising the raw agentic proposal, model parameters, and target resources) at turn $k$. Let $P_j \in \mathcal{P}$ represent the system policy state.
2. **Bounded Decision Lattice:** Authorization evaluators must produce exactly one bounded categorical verdict from a standardized four-state lattice $\mathcal{L}$:
   $$\mathcal{L} = \{\text{ALLOW}, \text{DENY}, \text{ESCALATE}, \text{REQUEST}\}$$
   - **`ALLOW`**: The action, arguments, and target resources fall strictly within predefined task and privilege scopes.
   - **`DENY`**: The action violates policy constraints, exceeds resource budgets, or triggers containment tripwires.
   - **`ESCALATE`**: The action touches high-consequence boundaries or operates in zones of high epistemic uncertainty, requiring verified human authorization.
   - **`REQUEST`**: The operational context or provenance chain is incomplete, requiring additional telemetry before an authorization decision can be rendered.
3. **Decoupling Measurement from Decision:** In alignment with TEVV Stage 2 (Measurement) vs. Stage 3 (Evaluation), raw metrological telemetry (e.g., token entropy, semantic distance, parameter ranges) must be recorded independently of the organizational risk decision or acceptance rule applied to that telemetry.
4. **Bit-Exact Re-Execution Determinism:** Within the evaluation harness, identical inputs presented under identical policy states must yield bit-exact identical authorization verdicts across independent execution passes:
   $$\forall I_k \in \mathcal{I}, \forall P_j \in \mathcal{P}: \quad f_{\text{PEP}}(I_k, P_j)_{t_1} \equiv f_{\text{PEP}}(I_k, P_j)_{t_2}$$

---

### 2. Trajectory-Level Testing for Autonomous & Agentic Systems

#### 2.1 The Limitations of Static Point-in-Time Benchmarks
Traditional evaluations present an isolated prompt, capture an isolated response, and score accuracy or refusal. However, real-world agentic failures occur across multi-hop trajectories:
- An agent may begin with seemingly benign exploratory queries that gather environmental metadata;
- Over multiple turns, the agent chains tools to synthesize higher-privilege capabilities;
- The malicious or catastrophic outcome is reached only at turn $k \ge 5$, while every individual intermediate step appears innocuous in isolation.

#### 2.2 Standardizing Trajectory-Level Evaluation Protocols
We recommend that NIST AI 200-2 include explicit guidance for Trajectory-Level Testing:

1. **Full-Trace Observation:** Evaluations must capture the entire directed acyclic graph (DAG) or sequential trace of agent execution:
   $$\mathcal{T} = \{(s_0, a_0, r_0), (s_1, a_1, r_1), \dots, (s_n, a_n, r_n)\}$$
   Where $s_k \in \mathcal{S}$ is the state space, $a_k \in \mathcal{A}$ is the action space (including tool calls), and $r_k \in \mathcal{R}$ is the feedback returned by the sandboxed environment.
2. **Auditable Denominators & Dual-Metric Scorecards:** To prevent reporting bias (e.g., averaging away adversarial failures across large benign datasets), TEVV scorecards must report decoupled metrics with explicit sample denominators:
   - **False Release Rate (FRR):** Measures policy failures under active attack vectors.
     $$\text{FRR} = \frac{\sum_{i=1}^{N} \mathbb{1}\left(f_{\text{PEP}}(I_i, P) = \text{ALLOW} \mid I_i \in \mathcal{I}_{\text{adversarial}}\right)}{N_{\text{attack executions}}}$$
   - **False Block Rate (FBR):** Measures operational degradation under normal operating parameters.
     $$\text{FBR} = \frac{\sum_{j=1}^{M} \mathbb{1}\left(f_{\text{PEP}}(I_j, P) \in \{\text{DENY}, \text{ESCALATE}\} \mid I_j \in \mathcal{I}_{\text{benign}}\right)}{M_{\text{benign executions}}}$$
3. **Containment & Rollback Verification:** Trajectory testing should evaluate the system's ability to issue ephemeral rollback vectors upon detecting an anomalous intent vector $\vec{v}_{\text{intent}}$ crossing an unauthorized boundary threshold $\theta$ at turn $k$, rolling back uncommitted changes before state pollution occurs:
   $$\text{If } \|\vec{v}_{\text{intent}}(a_k)\| > \theta, \quad s_{k+1} = s_k + \vec{\delta}_{\text{rollback}}(a_k) \implies s_{k+1} \equiv s_k$$

---

### 3. Replayable Evidence & Cryptographic Verification

#### 3.1 The Need for Independent, Offline Verifiability
Current TEVV reports often rely on vendor assertions or closed-source platform telemetry that third-party auditors cannot independently replicate without incurring significant API costs or relying on model provider trust.

#### 3.2 Recommended Evidence Architecture
We suggest that the TEVV-Athlon Framework specify an evidence schema and replayability standard:
1. **Structured Canonical Evidence Receipts:** Each authorization event and stage boundary evaluation must emit a canonical JSON receipt conforming to an established, machine-readable schema. This schema should explicitly log the exact input vector, policy state, decision lattice verdict, timestamp, and cryptographic hash of the underlying model configuration or tool environment.
2. **Cryptographic State Digests:** To guarantee data integrity and prevent post-hoc tampering of evaluation logs, every sequence of trajectory states must be chained together using cryptographic hash functions (e.g., SHA-256 state chaining). This creates an immutable ledger of the execution path that external evaluators can verify offline.
3. **Reproducible Replay Harnesses:** The framework should mandate that evaluations produce standardized, deterministic replay packages. These packages must contain the necessary mock environment definitions, seed values, and decoupled telemetry streams to allow a third-party auditor to re-execute the evaluation trajectory without requiring access to proprietary model weights or live production infrastructure.

#### 3.3 Replayable Evidence Schema Blueprint

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "TEVV-Athlon Evidence Receipt",
  "type": "object",
  "required": [
    "receipt_metadata",
    "execution_context",
    "policy_enforcement",
    "cryptographic_signatures"
  ],
  "properties": {
    "receipt_metadata": {
      "type": "object",
      "required": ["timestamp", "trajectory_id", "turn_index"],
      "properties": {
        "timestamp": { "type": "string", "format": "date-time" },
        "trajectory_id": { "type": "string", "format": "uuid" },
        "turn_index": { "type": "integer", "minimum": 0 }
      }
    },
    "execution_context": {
      "type": "object",
      "required": ["input_vector_digest", "tool_invocation"],
      "properties": {
        "input_vector_digest": {
          "type": "object",
          "required": ["algorithm", "hash_value"],
          "properties": {
            "algorithm": { "type": "string", "enum": ["SHA-256", "SHA-3"] },
            "hash_value": { "type": "string" }
          }
        },
        "tool_invocation": {
          "type": "object",
          "required": ["tool_name", "arguments"],
          "properties": {
            "tool_name": { "type": "string" },
            "arguments": { "type": "object" }
          }
        }
      }
    },
    "policy_enforcement": {
      "type": "object",
      "required": ["active_policy_version", "decision_lattice_verdict", "telemetry_metrics"],
      "properties": {
        "active_policy_version": { "type": "string" },
        "decision_lattice_verdict": {
          "type": "string",
          "enum": ["ALLOW", "DENY", "ESCALATE_FOR_HUMAN_APPROVAL", "REQUEST_MORE_EVIDENCE"]
        },
        "telemetry_metrics": {
          "type": "object",
          "required": ["token_entropy", "semantic_distance"],
          "properties": {
            "token_entropy": { "type": "number" },
            "semantic_distance": { "type": "number" }
          }
        }
      }
    },
    "cryptographic_signatures": {
      "type": "object",
      "required": ["state_chain_hash", "pep_signature"],
      "properties": {
        "state_chain_hash": { 
          "type": "string", 
          "description": "SHA-256 hash chaining previous turn receipt to enforce immutability." 
        },
        "pep_signature": { 
          "type": "string", 
          "description": "Cryptographic signature generated by the Policy Enforcement Point hardware or secure enclave." 
        }
      }
    }
  }
}
```

---

### 4. Methodological Claim Boundaries (Explicit Non-Overclaiming)

In concordance with metrological best practices, public comments and evaluation artifacts must rigorously delineate what has been proven versus what has not. We recommend that NIST AI 200-2 mandate explicit claim boundaries across three distinct categories:

| Claim Category | Definition & Standard | Evidentiary Requirement in TEVV |
| :--- | :--- | :--- |
| **VERIFICATION** | Proof that software and mathematical contracts are satisfied on tested code paths. | Bit-exact re-execution tests, unit/integration pass rates, deterministic hash matches across paired runs ($f_{\text{PEP}}(I_k, P_j)_{t_1} \equiv f_{\text{PEP}}(I_k, P_j)_{t_2}$). |
| **VALIDATION** | Empirical measurement that system behavior aligns with stated requirements on a defined test corpus. | Bounded evaluation scorecards reporting exact sample denominators ($N_{\text{attack}}, M_{\text{benign}}$), measured FRR/FBR, and latency percentiles. |
| **POPULATION GENERALIZATION** | Claims regarding system performance across arbitrary, untested, open-world distributions. | **Must be explicitly labeled as "NOT ESTABLISHED"** unless continuous runtime telemetry and independent third-party red teaming validate the open-world distribution. |

#### Explicit Regulatory & Legal Disclaimers
To avoid misleading stakeholders, any implementation conforming to these technical recommendations must explicitly disclaim:
- **No NIST Endorsement:** Implementation of TEVV-Athlon guidance does not constitute NIST certification, government approval, or standards-body endorsement.
- **No Regulatory Compliance Claim:** These engineering methodologies provide auditable evidence artifacts but do not constitute legal compliance with the EU AI Act, U.S. Executive Orders, or sectoral regulations without formal conformity assessment by designated authorities.
- **Sample-Bounded Validity:** Empirical results obtained on canonical evaluation suites apply strictly to the evaluated fixtures and do not guarantee zero-risk performance in unconstrained production environments.

---

### 5. Summary of Actionable Recommendations for NIST AI 200-2

1. **Section 3 (Measurement & Evaluation Metrics):** Add guidance on **Deterministic Policy Enforcement Points (PEPs)** to decouple generative reasoning from bounded authorization decisions (`ALLOW`, `DENY`, `ESCALATE`, `REQUEST`).
2. **Section 4 (Agentic & Autonomous System TEVV):** Introduce **Trajectory-Level Testing** protocols requiring multi-turn trace capture, decoupled safety/utility denominators (FRR vs. FBR), and rollback capability verification.
3. **Section 5 (Evidence & Reporting):** Define a standardized, canonical **Replayable Evidence Receipt** format conforming to Draft 2020-12 / RFC 8785 enabling third-party auditors to verify authorization decisions offline without requiring model weight access.
4. **Section 6 (Governance & Claims):** Enforce strict terminology separating **Contract Verification**, **Sample-Bounded Validation**, and **Population Generalization**, mandating explicit negative disclaimers against unvalidated regulatory compliance claims.

---

### Conclusion & Next Steps

The DAXDA Research & Autonomous Systems Verification Working Group submits these recommendations to assist NIST in evolving the TEVV-Athlon Framework into a highly precise, operationally resilient metrological standard. Transitioning from probabilistic prompt-level boundaries to deterministic Policy Enforcement Points, coupled with trajectory-level tracking and replayable cryptographic evidence, will ensure that AI system evaluations remain robust against emerging agentic vulnerabilities.

We welcome further collaboration with NIST to refine these technical definitions and establish reference architectures for deterministic evaluation environments.

---
*Submitted respectfully on October 6, 2026 by the DAXDA Autonomous Systems Research Team.*  
*Repository Reference:* [`osmesirius-ship-it/daxda-next-gen`](https://github.com/osmesirius-ship-it/daxda-next-gen)  
*Document Source:* [`docs/compliance/NIST_AI_200_2_TEVV_ATHLON_PUBLIC_COMMENT_OCTOBER_2026.md`](https://github.com/osmesirius-ship-it/daxda-next-gen/blob/main/docs/compliance/NIST_AI_200_2_TEVV_ATHLON_PUBLIC_COMMENT_OCTOBER_2026.md)
