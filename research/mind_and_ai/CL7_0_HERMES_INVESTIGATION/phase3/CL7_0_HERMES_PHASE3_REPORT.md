<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA HERMES — PHASE III REPORT
## Boundary-Selection-Bias Correction, Audit Remediation & Three-Layer Epistemic Architecture

> **Non-Destructive Record:** Phase I ([CL7_0_HERMES_INVESTIGATION_REPORT.md](../CL7_0_HERMES_INVESTIGATION_REPORT.md)) and Phase II ([CL7_0_HERMES_PHASE2_REPORT.md](../phase2/CL7_0_HERMES_PHASE2_REPORT.md)) are preserved intact as the historical audit trail. Phase III executes the exact boundary-selection-bias correction requested in the post-Phase II audit and remediates all five identified methodological issues.

---

## 1. Boundary-Selection-Bias Correction (Exact Max-Statistic Test)

In Phase II, significance was computed at a fixed boundary ($k = 54$). Because inspecting a text before choosing a split point introduces **look-elsewhere / post-selection bias**, Phase III executed [run_phase3_bias_correction.py](run_phase3_bias_correction.py) ($N = 1,000$ deterministic permutations, `seed = 20261214`) scanning **all 51 interior split points $k \in \{10, 11, \dots, 60\}$** on both the observed text and every single null permutation (exact Westfall–Young max-statistic family-wise error control).

| Encoding | Global Peak $k^*$ (in $[10,60]$) | Observed Peak $\theta_{\max}$ | Observed $\theta(k=54)$ | Null Max Mean (95th Pct) | $z$-Score | Corrected $p_{\max}$ | Survives $\alpha=0.05$? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Encoding B (Syn/Sem) vs. Sent-Perm Max** | `k = 55` | `22.4703°` | `21.9343°` | `14.43°` (`22.59°`) | `+1.86` | **`0.051948`** | **NO (Borderline)** |
| **Encoding B (Syn/Sem) vs. Word-Perm Max** | `k = 55` | `22.4703°` | `21.9343°` | `9.92°` (`11.61°`) | `+12.02` | **`0.000999`** | **YES** |
| **Phase 1 Original vs. Sent-Perm Max** | `k = 59` | `35.3811°` | `31.1257°` | `14.16°` (`19.57°`) | `+6.24` | **`0.000999`** | **YES** |
| **Phase 1 ($k=54$) vs. Sent-Perm Max Null** | (`k = 54`) | `31.1257°` | `31.1257°` | `14.16°` (`19.57°`) | `+4.99` | **`0.000999`** | **YES** |

### Key Statistical Discovery of Phase III
- **Look-elsewhere correction matters:** Under Phase II's fixed-$k=54$ test, Encoding B yielded $p = 0.000999$. Once corrected for searching all 51 interior boundaries under sentence-order permutation, Encoding B's global peak (`22.47°` at $k = 55$) drops to **$p_{\max} = 0.051948$**—just failing $\alpha = 0.05$!
- **Why Phase 1 still passes sentence-order max-statistic ($p_{\max} = 0.000999$):** Phase 1's encoding explicitly includes Light/Dark polarity ratio (`0.709 → 0.000`) and transcription-garble ratio (`0.796 → 0.313`), which concentrate heavily in sentences 55–70—causing its peak to shift to $k = 59$ (`35.38°`). This confirms that the $\mathrm{Cl}(7,0)$ angle is an **encoding- and boundary-dependent measure of semantic/corruption shift**, **not** an intrinsic geometric invariant of the passage.

---

## 2. Formal Remediation of All Five Audit Issues

1. **Issue 1 (`31.125664°` Contradiction):** Remediated. The canonical finding explicitly states that `31.125664°` is a valid deterministic calculation under the Phase I feature encoding at $k = 54$, **not** an intrinsic invariant of the text (`REFUTED` as an invariant), and reports the Phase III boundary-selection-corrected $p_{\max}$ results verbatim.
2. **Issue 2 (Overstated ASR Mechanism):** Remediated. Textual differences (`CHIETAL → siete`, `HUERTAL → puerta`, `Turn not → Turn now`, `Ye → She`) are classified as **probable transcription/phonetic corruptions** (`PLAUSIBLE / STRONGLY SUPPORTED`); attributing them specifically to automatic speech recognition (ASR) without original audio or transcription logs is reclassified as **`UNKNOWN`**.
3. **Issue 3 (Numerical Mapping Precision):** Remediated. The range `3–9` (`7` consecutive integers) and the `3 + 4 = 7` grouping parallel between numbers and names are **`VERIFIED` as textual/arithmetic structures**; one-to-one positional assignment is **`SUPPORTED` by ordering** (a deliberate literary arrangement in Doreal's text, not an independently established mathematical cipher); $3^2 + 4^2 = 5^2$ is noted as an incidental arithmetic fact with no evidence of authorial encoding.
4. **Issue 4 (Source Provenance Separation):** Remediated. Provenance is strictly separated into four independent tiers:
   - Textual relationship to Doreal's *Emerald Tablets of Thoth the Atlantean*: **`STRONGLY SUPPORTED`**
   - Exact edition & page lineage: **`UNKNOWN` / requires primary bibliographic inspection**
   - Exact first-publication date chronology (1930 vs. 1939 vs. 1948): **`UNKNOWN` / requires archival evidence**
   - Ancient Egyptian or Atlantean authorship: **`UNSUPPORTED`**
5. **Issue 5 (Repository Scan Precision):** Remediated. Clarified that the codebase scan of `DAXDA-NEXTGEN/daxda-next-gen` returned **`0` registered `HERMES` command matches**, while identifying existing DAXDA engines (`DAXDAEngineV13_Cl70` in `daxda_engine/engine_v13_cl70.py` and `DAXDAEngineV7` in `daxda_engine/engine.py`).

---

## 3. Formal Three-Layer DAXDA Epistemic Architecture

To prevent future conflation of reproducibility with truth, DAXDA evaluations are separated into three independent layers:
1. **Layer 1 — Deterministic Computation:** Reproducing exact outputs from identical inputs and disclosed rules (hashes, token counts, $\mathrm{Cl}(7,0)$ multivector arithmetic, `Spin(7)` norms).
2. **Layer 2 — Evidentiary Evaluation:** Separating verifiable textual facts from supported interpretations, plausible hypotheses, unknown mechanisms, and unsupported claims.
3. **Layer 3 — Discovery Validation:** Testing whether an apparent pattern survives alternative encodings, look-elsewhere/boundary-selection correction, and randomized null models.
