<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA $\mathcal{C}l(16,4)$ Phonon-Laser / Acoustic Oncology Feasibility Audit (`DAXDA-PLO`)

**Engine:** `DAXDA Cl(16,4) Phonon-Laser / Acoustic Oncology Feasibility Audit (DAXDA-PLO)`  
**Algebra:** `Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]`  
**NicoleProtocolGate:** `ACTIVE`  
**Master SHA-256 (deterministic, excludes timing):** `387896dfc9970408bcf27efedaa66c55c9564dcca2620138330b4ef239fbb2e4`

> [!IMPORTANT]
> **Epistemic status:** COMPUTATIONAL LITERATURE AUDIT. Evidence scores are human-assigned; Q ranks them. Confirmed vs hypothesis status is taken from the documented evidence level, not from Q. No new experimental evidence is produced. Not medical advice; not a treatment protocol.

> **Verdict:** A phonon laser is NOT a viable cancer radiotherapy with current or foreseeable physics. Acoustic tumour destruction is real and clinical (HIFU, histotripsy) using coherent MHz piezo arrays. The DAXDA Grand Suite oncology file is not a test result.

## 1. Cl(16,4) ranking

| Rank | ID | Hypothesis | Documented status (source of truth) | Q | Q band |
|:-:|:-:|:--|:--|:-:|:--|
| 1 | `PLO-01` | HIFU thermal ablation of solid tumours (MHz focused ultrasound) | CONFIRMED - human clinical use, regulatory clearances | `+13.132` | STRONG EVIDENCE BAND (Q >= 12) |
| 2 | `PLO-02` | Histotripsy mechanical (cavitation) ablation of liver tumours | CONFIRMED - FDA De Novo authorization 2023 (liver); long-term outcome data still maturing | `+11.988` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 3 | `PLO-07` | Coherent phased-array refinement of existing HIFU/histotripsy (beam shaping, aberration correction) | HYPOTHESIS (well-founded) - active engineering field built on established physics | `+8.854` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 4 | `PLO-03` | Sonodynamic therapy (ultrasound-activated sensitizer, e.g. 5-ALA in glioma) | HYPOTHESIS - preclinical support, early-phase human trials, not approved | `+6.996` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 5 | `PLO-04` | Low-intensity pulsed ultrasound selectively ablates cancer cells ('oncotripsy') | HYPOTHESIS - theory + limited in vitro reports; no animal efficacy standard | `+2.613` | DEVELOPING EVIDENCE BAND (0 < Q < 12) |
| 6 | `PLO-05` | MHz optomechanical phonon laser as a replacement for the HIFU piezo transducer | HYPOTHESIS - no therapeutic-power device has ever been built | `-3.791` | OBSTRUCTED (Q <= 0) |
| 7 | `PLO-06` | GHz phonon-laser disruption of cells in a thin in vitro monolayer (micron depth) | HYPOTHESIS - untested; would only ever apply at micron depths | `-5.993` | OBSTRUCTED (Q <= 0) |
| 8 | `PLO-C1` | THz superlattice SASER non-invasively destroys deep tumours | REJECTED - THz sound is absorbed within nanometres of water | `-13.585` | OBSTRUCTED (Q <= 0) |
| 9 | `PLO-C2` | A phonon laser eradicates all cancer, including metastatic disease, in one treatment | REJECTED - any focused acoustic method is local; metastases are disseminated | `-13.660` | OBSTRUCTED (Q <= 0) |
| 10 | `PLO-C3` | The DAXDA V11.1 Grand Suite oncology document is an experimental test result | REJECTED AS EVIDENCE - generated text, no measurements, different modality (EM) | `-13.677` | OBSTRUCTED (Q <= 0) |

### Scoring rationale (human-assigned inputs)

- **PLO-01** - Focused piezo-transducer ultrasound at ~0.8-3.5 MHz heats a mm-scale focus past the CEM43 necrosis threshold in seconds. FDA-cleared devices exist for prostate tissue ablation and MR-guided bone-metastasis pain palliation. Selectivity is spatial, not biological; local therapy only.
- **PLO-02** - Microsecond, high-pressure focused ultrasound pulses create cavitation clouds that mechanically liquefy targeted tissue. Human trial data and FDA authorization for liver tumours exist; long-term oncologic outcomes pending.
- **PLO-07** - The realistic home for 'coherent acoustic' ideas: better phase control of multi-element piezo arrays to sharpen foci and correct skull/rib aberration.
- **PLO-03** - Low-intensity ultrasound activates a tumour-accumulating sensitizer to produce reactive oxygen species. Strong in vitro/animal literature; human efficacy unproven.
- **PLO-04** - Proposed that differing cell mechanics let tuned pulses damage malignant cells preferentially. Theoretical work and small in vitro studies only.
- **PLO-05** - Frequency is tissue-compatible, but lab phonon lasers are micro-scale devices with no demonstrated watt-level acoustic output into an external medium. Clinical piezo arrays are already coherent, narrowband and phase-steerable, so 'laser coherence' offers no identified focusing advantage at MHz.
- **PLO-06** - At ~1 GHz the intensity penetration depth in water is ~20 um, so energy could reach a cultured cell monolayer but never a tumour in a patient. A possible bench experiment, not a therapy path.
- **PLO-C1** - At 441 GHz-1 THz the computed water penetration depth is sub-nanometre to a few nanometres; the energy cannot cross even one cell membrane, let alone skin.
- **PLO-C2** - Focused energy treats what is in the focal volume. Disseminated micrometastases are not individually imaged or targeted; no local modality achieves this.
- **PLO-C3** - grand_challenge_orchestrator.py output: repeated template paragraphs, no data, no apparatus, no samples. Proposes a phase-conjugate EM waveform, not a phonon laser. Its stated falsifier was never measured. It may be kept as a hypothesis note only.

## 2. First-principles acoustics

### 2.1 Penetration depth vs. frequency

| Source / frequency | 1/e intensity depth | Wavelength (= focal width at F#1) | Reaches 5 cm tumour? |
|:--|:-:|:-:|:-:|
| Clinical HIFU (~1 MHz) | 8.69 cm | 1.54 mm | Yes |
| Clinical HIFU upper (~3 MHz) | 2.90 cm | 513.33 um | Yes |
| Optomechanical phonon laser (~21 MHz, Grudinin 2010) | 4.14 mm | 73.33 um | No |
| 100 MHz | 868.60 um | 15.40 um | No |
| 1 GHz | 19.76 um | 1.54 um | No |
| 10 GHz | 197.63 nm | 154.00 nm | No |
| Superlattice SASER (~441 GHz, Beardsley 2010) | 0.1016 nm (below molecular scale - continuum model invalid) | 3.49 nm | No |
| 1 THz | 0.0198 nm (below molecular scale - continuum model invalid) | 1.54 nm | No |

### 2.2 Acoustic impedance transmission into soft tissue (no matching layer)

| Source medium | Z (MRayl) | Intensity transmitted |
|:--|:-:|:-:|
| GaAs (superlattice SASER host) | 25.2 | 22.82% |
| Fused silica (optomechanical cavity) | 13.1 | 39.37% |
| PZT piezo ceramic (clinical transducer) | 34.0 | 17.46% |
| Water | 1.48 | 99.77% |
| Air | 0.0004 | 0.10% |

### 2.3 Thermal dose to reach 240 CEM43 (ablation threshold)

| Focal temperature | Time needed |
|:-:|:-:|
| 50 C | 112.5 s |
| 56 C | 1.76 s |
| 60 C | 0.11 s |

**Key finding:** Penetration collapses as f^2 above ~100 MHz: ~cm at clinical MHz, ~20 um at 1 GHz, nanometres at the 441 GHz superlattice SASER frequency. Only MHz-range sources can reach tumours in a patient, and at MHz clinical piezo arrays are already coherent and phase-steerable.

## 3. Literature to verify before external use

- Grudinin et al., 'Phonon laser action in a tunable two-level system', Phys. Rev. Lett. 104, 083901 (2010).
- Beardsley et al., 'Coherent terahertz sound amplification and spectral line narrowing in a Stark ladder superlattice', Phys. Rev. Lett. 104, 085501 (2010).
- Pettit et al., 'An optical tweezer phonon laser', Nature Photonics 13, 402 (2019).
- FDA De Novo authorization, HistoSonics histotripsy system for liver tumours (2023).
- FDA clearances for HIFU prostate tissue ablation (2015) and MRgFUS bone-metastasis pain palliation (2012).
- Sapareto & Dewey, 'Thermal dose determination in cancer therapy', IJROBP 10, 787 (1984) [CEM43].
