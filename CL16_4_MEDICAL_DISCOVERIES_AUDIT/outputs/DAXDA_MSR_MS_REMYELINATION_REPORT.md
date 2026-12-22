<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA $\mathcal{C}l(16,4)$ Multiple Sclerosis Remyelination Trifecta Feasibility Audit (`DAXDA-MSR`)

**Engine:** `DAXDA Cl(16,4) Multiple Sclerosis Remyelination Trifecta Feasibility Audit (DAXDA-MSR)`  
**Algebra:** `Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]`  
**Source Workspace File Audited:** `MS_CLINICAL_CAMPAIGN/03_CAMPAIGN_REPORTS_AND_NOTES/MS_SCIENTIFIC_DISCOVERY_CAMPAIGN_REPORT.md`  
**NicoleProtocolGate:** `ACTIVE`  
**Master SHA-256 (deterministic, excludes timing):** `ff1474da7cd0bd50355e2ae60298bb3c7c5c6319cf90218f6150f9b3bc498e37`

> [!IMPORTANT]
> **Epistemic status:** COMPUTATIONAL LITERATURE AUDIT. Evidence scores are human-assigned; Q ranks them. Confirmed vs hypothesis status comes from the documented evidence level, not from Q. No new experimental evidence is produced. Not medical advice; not a treatment protocol.

> **Verdict:** The biological rationale (targeting OPC differentiation, bioenergetics, and EBV) is grounded in real literature, and clemastine / CNM-Au8 have Phase 2 human data. However, candidate MS-REF-GEN-0231 has NO defined chemical structure (SMILES), NO laboratory assay data, and ceiling-pinned simulation scores (120 m/s, 99.49%, 99.8%). It is a T1 computational hypothesis only; Investigator Brochure assay tables and FDA Breakthrough filing language are unsupported and must not be submitted.

## 1. Cl(16,4) ranking

| Rank | ID | Hypothesis | Documented status (source of truth) | Q | Q band |
|:-:|:-:|:--|:--|:-:|:--|
| 1 | `MSR-01` | Clemastine fumarate (muscarinic antagonist) accelerates VEP P100 latency in chronic optic neuropathy | CONFIRMED (Phase 2 proof-of-concept) - ReBUILD RCT (Lancet 2017); not FDA-approved for MS | `+11.928` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 2 | `MSR-02` | Nanocatalytic gold suspension (CNM-Au8) improves brain NAD+/NADH bioenergetics in MS | HYPOTHESIS (Phase 2 biomarker data) - REPAIR-MS 31P-MRS signal; Phase 3 clinical efficacy pending | `+9.208` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 3 | `MSR-03` | Small-molecule GPR17 antagonism (published tool compounds) promotes OPC maturation in vitro / in vivo | HYPOTHESIS - strong preclinical literature, no approved human MS drug yet | `+7.703` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 4 | `MSR-04` | EBV-directed antiviral or T-cell therapy slows MS progression | HYPOTHESIS - strong epidemiological link (Science 2022), early trials mixed (ATA188 missed Phase 2 primary) | `+7.526` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 5 | `MSR-05` | Combination GPR17 antagonist + bioenergetic support + EBV suppression tested in OPC/animal models | HYPOTHESIS - untested multi-target combination concept | `+0.629` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 6 | `MSR-C1` | MS-REF-GEN-0231 achieves 120 m/s CNS velocity, 99.49% OPC yield, and 99.8% suppression | REJECTED AS EVIDENCE - ceiling-pinned optimiser output with no chemical structure (SMILES) | `-12.641` | OBSTRUCTED (Q <= 0) |
| 7 | `MSR-C2` | Investigator Brochure CYP/chromosomal assays and Oct 2026 FDA Breakthrough filing are real records | REJECTED AS EVIDENCE - unsupported text without raw lab data or IND/FDA correspondence | `-13.685` | OBSTRUCTED (Q <= 0) |

### Scoring rationale (human-assigned inputs)

- **MSR-01** — Modest, statistically significant VEP latency reduction (~1.7 ms/eye) in a randomized crossover trial; demonstrates pharmacological remyelination is measurable in humans.
- **MSR-02** — Phase 2 imaging showed NAD+/NADH ratio shifts; clinical disability reversal not yet proven in pivotal Phase 3.
- **MSR-03** — Genetic and pharmacological GPR17 inhibition accelerates OPC maturation in rodent demyelination models; human CNS PK/efficacy remains to be proven.
- **MSR-04** — EBV is a near-necessary trigger for MS, but whether post-onset EBV suppression reverses established disability is still under clinical investigation.
- **MSR-05** — Mechanistically plausible to test sequentially in vitro with defined reference compounds, but drug-drug interactions and dosing windows are unknown.
- **MSR-C1** — No molecule has been defined or synthesized; 120 m/s is a peripheral A-alpha fiber ceiling, and near-100% yields are simulation artefacts.
- **MSR-C2** — Assay results cannot exist for an unsynthesized compound; Breakthrough Therapy requires an active IND and preliminary clinical data.

## 2. First-principles physics / biophysics

```json
{
  "hill_langmuir_occupancy_at_Ki_13_13nM": [
    {
      "unbound_brain_conc_nM": 1.0,
      "gpr17_occupancy_pct": 7.08
    },
    {
      "unbound_brain_conc_nM": 13.13,
      "gpr17_occupancy_pct": 50.0
    },
    {
      "unbound_brain_conc_nM": 50.0,
      "gpr17_occupancy_pct": 79.2
    },
    {
      "unbound_brain_conc_nM": 189.0,
      "gpr17_occupancy_pct": 93.5
    },
    {
      "unbound_brain_conc_nM": 500.0,
      "gpr17_occupancy_pct": 97.44
    }
  ],
  "conduction_velocity_physiology": [
    {
      "tract": "Human optic nerve / CNS small myelinated (D ~ 1-2 um)",
      "typical_velocity_m_s": "6-12"
    },
    {
      "tract": "Human corticospinal tract (D ~ 3-10 um)",
      "typical_velocity_m_s": "18-60"
    },
    {
      "tract": "Peripheral A-alpha motor fiber (D ~ 15-20 um)",
      "typical_velocity_m_s": "90-120"
    }
  ],
  "key_finding": "Achieving 93.5% occupancy at Ki = 13.13 nM requires ~189 nM unbound brain concentration at trough \u2014 a nontrivial CNS pharmacokinetics bar that cannot be verified without a defined chemical structure (SMILES). Furthermore, 120 m/s is the peripheral A-alpha fiber ceiling, not a CNS optic/corticospinal tract velocity."
}
```

**Key finding:** Achieving 93.5% occupancy at Ki = 13.13 nM requires ~189 nM unbound brain concentration at trough — a nontrivial CNS pharmacokinetics bar that cannot be verified without a defined chemical structure (SMILES). Furthermore, 120 m/s is the peripheral A-alpha fiber ceiling, not a CNS optic/corticospinal tract velocity.

## 3. Literature to verify before external use

- Bjornevik et al., 'Longitudinal analysis reveals high prevalence of Epstein-Barr virus associated with multiple sclerosis', Science 375, 296-301 (2022).
- Green et al., 'Clemastine fumarate as a remyelinating therapy for multiple sclerosis (ReBUILD): a randomised, controlled, double-blind, crossover trial', Lancet 390, 2481-2489 (2017).
- Chen et al., 'GPR17 is a negative regulator of oligodendrocyte differentiation', Nature Neuroscience (2009) / Fumagalli et al., Front. Cell. Neurosci. (2019).
- Clene Nanomedicine REPAIR-MS (NCT03993171) Phase 2 31P-MRS brain bioenergetics study of CNM-Au8.
