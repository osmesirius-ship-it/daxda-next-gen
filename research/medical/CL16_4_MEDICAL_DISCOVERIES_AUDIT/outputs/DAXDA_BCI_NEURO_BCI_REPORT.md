<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA $\mathcal{C}l(16,4)$ Cognitive Neuroscience, Neuro-fMRI Decoding & Clinical Support Audit (`DAXDA-BCI`)

**Engine:** `DAXDA Cl(16,4) Cognitive Neuroscience, Neuro-fMRI Decoding & Clinical Support Audit (DAXDA-BCI)`  
**Algebra:** `Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]`  
**Source Workspace File Audited:** `outputs/daxda_mental_health_diagnostic_support_report.json`  
**NicoleProtocolGate:** `ACTIVE`  
**Master SHA-256 (deterministic, excludes timing):** `101da5c8faa31d3e46b04f1c22d78cab4ab60970f3e08114ff27623b68b36577`

> [!IMPORTANT]
> **Epistemic status:** COMPUTATIONAL LITERATURE AUDIT. Evidence scores are human-assigned; Q ranks them. Confirmed vs hypothesis status comes from the documented evidence level, not from Q. No new experimental evidence is produced. Not medical advice; not a treatment protocol.

> **Verdict:** Clinician-in-the-loop psychometric screening (PHQ-9, GAD-7, PCL-5) and surgical motor/speech BCIs (Utah array, ECoG) are well-grounded. DAXDA's mental-health decision-support prototype rightly enforces clinician-in-the-loop governance, and the neuro_fmri_benchmark measures software throughput (134 ms), not clinical accuracy. Non-invasive single-neuron read/write through the skull and autonomous AI psychiatric diagnosis are rejected.

## 1. Cl(16,4) ranking

| Rank | ID | Hypothesis | Documented status (source of truth) | Q | Q band |
|:-:|:-:|:--|:--|:-:|:--|
| 1 | `BCI-01` | Clinician-assisted validated screening (PHQ-9 / GAD-7 / PCL-5 + validity gates) | CONFIRMED - validated clinical screening instruments (clinician-in-the-loop required) | `+13.936` | STRONG EVIDENCE BAND (Q >= 12) |
| 2 | `BCI-02` | Invasive speech / motor BCI (intracortical arrays & ECoG) for severe paralysis | CONFIRMED (human IDE clinical trials) - >60 WPM speech decoding demonstrated | `+12.648` | STRONG EVIDENCE BAND (Q >= 12) |
| 3 | `BCI-04` | Closed-loop adaptive DBS / non-invasive TMS guided by real-time EEG biomarkers | HYPOTHESIS (active clinical trials; open-loop DBS/TMS FDA-cleared) | `+10.445` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 4 | `BCI-03` | Non-invasive fMRI semantic decoding via latent-space alignment (CKA / Procrustes) | HYPOTHESIS (research-stage) - subject-specific, requires cooperative participant in MRI | `+8.011` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 5 | `BCI-C2` | Autonomous AI psychiatric diagnosis without licensed clinician review | REJECTED - safety, regulatory, and governance violation | `-12.292` | OBSTRUCTED (Q <= 0) |
| 6 | `BCI-C1` | Non-invasive single-neuron read/write through intact human skull via scalp sensors | REJECTED - skull conductivity/volume conduction smears scalp EEG to ~2-4 cm | `-13.329` | OBSTRUCTED (Q <= 0) |

### Scoring rationale (human-assigned inputs)

- **BCI-01** — Extensively validated psychometric instruments; DAXDA's prototype aligns with governance when strictly limited to clinician decision support.
- **BCI-02** — Peer-reviewed human trial demonstrations (Nature 2023); requires neurosurgery and long-term biocompatibility management.
- **BCI-04** — Closed-loop sensing improves battery life and side-effect profiles in Parkinson's trials; psychiatric closed-loop indications remain investigational.
- **BCI-03** — Demonstrated in lab settings (Nature Neurosci. 2023) with hours of per-subject training; ~4-6 s BOLD lag precludes real-time motor control.
- **BCI-C2** — Violates FDA CDS criteria and DAXDA's own mental-health governance disclaimer ('clinician_in_the_loop_required: true').
- **BCI-C1** — Maxwell's equations and skull resistivity prevent resolving individual cortical neurons non-invasively from the scalp.

## 2. First-principles physics / biophysics

```json
{
  "modality_bounds": [
    {
      "modality": "Intracortical microelectrode (Utah array)",
      "spatial_res_mm": 0.1,
      "temporal_res_ms": 1.0,
      "invasiveness": "High (craniotomy)",
      "human_status": "Clinical trials"
    },
    {
      "modality": "ECoG (subdural/epidural grid)",
      "spatial_res_mm": 2.0,
      "temporal_res_ms": 5.0,
      "invasiveness": "Moderate (surgical)",
      "human_status": "Clinical / trials"
    },
    {
      "modality": "Scalp EEG",
      "spatial_res_mm": 30.0,
      "temporal_res_ms": 5.0,
      "invasiveness": "Non-invasive",
      "human_status": "Clinical standard (diagnostics)"
    },
    {
      "modality": "Task/semantic fMRI (BOLD)",
      "spatial_res_mm": 2.0,
      "temporal_res_ms": 4000.0,
      "invasiveness": "Non-invasive (scanner)",
      "human_status": "Research / clinical mapping"
    }
  ],
  "key_finding": "fMRI BOLD latency (~4-6 s) is ~4,000x slower than neural spikes (~1 ms), and skull attenuation smears scalp EEG to ~2-4 cm. Software benchmarks (e.g. neuro_fmri_benchmark running CKA/Procrustes in 134 ms on 500 synthetic stimuli) measure compute speed, not clinical decoding accuracy. Mental health screening tools must remain clinician-in-the-loop."
}
```

**Key finding:** fMRI BOLD latency (~4-6 s) is ~4,000x slower than neural spikes (~1 ms), and skull attenuation smears scalp EEG to ~2-4 cm. Software benchmarks (e.g. neuro_fmri_benchmark running CKA/Procrustes in 134 ms on 500 synthetic stimuli) measure compute speed, not clinical decoding accuracy. Mental health screening tools must remain clinician-in-the-loop.

## 3. Literature to verify before external use

- Willett et al., 'A high-performance speech neuroprosthesis', Nature 620, 1031-1036 (2023).
- Tang et al., 'Semantic reconstruction of continuous language from non-invasive brain recordings', Nature Neuroscience 26, 858-866 (2023).
- Kroenke, Spitzer & Williams, 'The PHQ-9: validity of a brief depression severity measure', J. Gen. Intern. Med. 16(9), 606-613 (2001).
- FDA guidance on Clinical Decision Support (CDS) Software (2022).
