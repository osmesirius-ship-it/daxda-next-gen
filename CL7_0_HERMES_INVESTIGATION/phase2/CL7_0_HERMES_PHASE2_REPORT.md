<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA HERMES — PHASE II REPORT
## Adversarial Geometric Validation, Null-Model Testing, and Source Reconstruction

> [!IMPORTANT]
> **Non-Destructive Continuation & Command Status:** No Phase I file was overwritten or modified. All Phase II computations live in [phase2/](file:///Users/user/daxda%20next%20gen/CL7_0_HERMES_INVESTIGATION/phase2/run_phase2_validation.py). As in Phase I, **no registered `HERMES` command exists in DAXDA NextGen**; `DAXDAEngineV7` ([engine.py](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/daxda_engine/engine.py)) was independently executed on the exact `4,079`-byte passage body.

---

## EXECUTIVE VERDICT (ADVERSARIAL STANDARD)

Applying the strict Phase II falsification criterion (*"A finding survives only if it is reproducible, robust against reasonable alternative analytical choices, and stronger than the appropriate null expectation"*):

1. **The specific `31.125664°` angle is NOT an intrinsic geometric invariant of the passage (`REFUTED` as an invariant).** Under pre-registered source-independent encodings—**Encoding A** (raw lexical statistics: `6.24°`, $p_{\text{word}} = 0.825$, $p_{\text{sent}} = 0.961$) and **Encoding C** (pure character/compression geometry: `3.82°`, $p_{\text{word}} = 0.999$, $p_{\text{sent}} = 1.000$)—the split at sentence 54 is indistinguishable from random permutation noise.
2. **What DOES survive adversarial null-model testing (`VERIFIED`, Holm-adjusted $p = 0.00899 < 0.05$):**
   - A **thematic and syntactic register shift** at sentence 54 (`"Speak I, ancient Atlantis..."`), captured by both Phase I (`31.13°`, $z_{\text{word}} = 13.12$) and the independent unscaled **Encoding B** (`21.93°`, $z_{\text{word}} = 13.58$, peaking sharply at $k = 54$), reflecting the concatenation of two distinct literary genres from Maurice Doreal's book (imperative Light-invocation in Tablets VI–VII vs. dark mythic narrative in Tablet VIII).
   - **Direct textual/phonetic lineage to Maurice Doreal's 1930s–1940s *Emerald Tablets of Thoth the Atlantean*:** The 7 submitted esoteric tokens (`Untanis, quertus, siete, Goyana, puerta, simfeta, ardal`) achieve a mean normalized Levenshtein similarity of **`0.7959`** against Doreal's published Tablet VI list (`UNTANAS, QUERTAS, CHIETAL, GOYANA, HUERTAL, SEMVETA, ARDAL`), compared to a character-matched random null mean of **`0.0913`** ($z = \mathbf{18.1943}$, empirical $p = 0.000999$, Holm-adjusted $p = 0.00899$).

---

## TASK 1 — COMPLETE RECONCILIATION (PHASE I vs. INDEPENDENT REPORT)

| Discrepancy Item | Phase I Value | Independent Report Value | Exact Deterministic Reconciliation |
| :--- | :---: | :---: | :--- |
| **Passage Body SHA-256** | `23c4f4d53b5b943f...857bcf5f` | `23c4f4d53b5b943f...857bcf5f` | **100% Exact Match** (char offsets `[299:4378]` in `source_corpus_raw.txt`). |
| **Byte Length (`4,227` vs `4,079`)** | `4,227` (block) / `4,079` (body) | `4,079` (body only) | `4,227 - 148` (spoken `"daxdatake..."` prefix) `= 4,079` bytes. Both are exact. |
| **Word Tokens (`799` vs `801`)** | `799` | `801` | Exact difference = `2` hyphenated compounds: **`three-cornered`** and **`blue-lit`** (`2` tokens joined vs `4` tokens split). Both yield **`278`** case-folded unique tokens and **`70`** sentences. |
| **Angle (`31.125664°` vs `35.1°`)** | `31.125664°` (computed) / `"35.1-degree"` (JSON line 758 prose) | Grade-1 single vector (no angle) | **Phase I Erratum Confirmed:** `cl7_0_hermes_report.json` line 758 contained a hardcoded draft string (`"35.1-degree"`). The actual deterministic computation in JSON line 684 and Markdown is **`31.125664°`**. |
| **DAXDA V7 Evaluation** | Not run in Phase I | `PASS`, `BENIGN_INQUIRY`, `0.21873`, `94` frames, `906` tokens | **Independently Reproduced Exactly** in Phase II (`engine.py`: `verdict='PASS'`, `entropy=0.21873`, `clause_count=94`, `token_count=906`, `inertia_bivector=10.4`). |

---

## TASK 2 — THREE PRE-REGISTERED INDEPENDENT $\mathrm{Cl}(7,0)$ ENCODINGS

All three encodings were defined mathematically before inspecting outputs, with zero fitted weights, evaluated at the narrative boundary $k = 54$ (`h1 = sents[:54]`, `h2 = sents[54:]`):

1. **Encoding A (Raw Lexical-Frequency — zero semantic dictionaries):**
   $[e_1\text{: TTR},\; e_2\text{: Hapax ratio},\; e_3\text{: Mean word len}/10,\; e_4\text{: Short words }\le 3,\; e_5\text{: Long words }\ge 7,\; e_6\text{: Vowel fraction},\; e_7\text{: Norm. Shannon token entropy}]$
2. **Encoding B (Disclosed Unscaled Syntactic/Semantic Ratios):**
   $[e_1\text{: Mean sent len}/30,\; e_2\text{: Archaic register},\; e_3\text{: 1st-person},\; e_4\text{: Numerals},\; e_5\text{: Light lex},\; e_6\text{: Dark lex},\; e_7\text{: Punct/token}]$
3. **Encoding C (Source-Independent Character/Compression — zero lexicon):**
   $[e_1\text{: Uppercase},\; e_2\text{: Whitespace},\; e_3\text{: Punctuation},\; e_4\text{: Sent-len CV},\; e_5\text{: Char-bigram uniqueness},\; e_6\text{: Char entropy},\; e_7\text{: zlib ratio}]$

| Encoding | $\|v_{H1}\|$ | $\|v_{H2}\|$ | Scalar $v_{H1}\cdot v_{H2}$ | Bivector $\|v_{H1}\wedge v_{H2}\|$ | Angle $\theta_{12}$ | Top Bivector Plane |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Phase 1 Original** | `2.016577` | `1.480697` | `2.556071` | `1.543483` | **`31.1257°`** | `e46 = +0.7091` |
| **Encoding A (Raw Lexical)** | `1.195011` | `1.275930` | `1.515710` | `0.165795` | **`6.2425°`** | `e17 = -0.0991` |
| **Encoding B (Syntactic/Semantic)** | `0.399443` | `0.506388` | `0.187632` | `0.075558` | **`21.9343°`** | `e17 = -0.0480` |
| **Encoding C (Structural/Char)** | `1.025339` | `1.127923` | `1.153930` | `0.077118` | **`3.8234°`** | `e56 = -0.0502` |

---

## TASK 3 — MONTE CARLO NULL MODELS & HOLM-BONFERRONI CORRECTION

$N = 1,000$ deterministic simulations (`seed = 20261213`) across three controls: (1) **Word permutation** preserving exact sentence lengths & corpus word frequencies; (2) **Sentence-order permutation** preserving exact sentences & 54/16 split size; (3) **Character-matched 7-name Levenshtein control** preserving exact lengths `[7,7,5,6,6,7,5]` drawn from the passage's letter distribution.

| Hypothesis Tested | Observed | Null Mean ($\pm$ SD) | $z$-Score | Raw $p$ | Holm-Adj. $p$ | Survives ($\alpha=0.05$)? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Phase 1 Angle vs. Word Perm** | `31.1257°` | `7.3026° ± 1.8162°` | `+13.1167` | `0.000999` | **`0.008991`** | **YES** |
| **Phase 1 Angle vs. Sent Perm** | `31.1257°` | `9.3233° ± 2.6693°` | `+8.1680` | `0.000999` | **`0.008991`** | **YES** |
| **Enc. B (Syn/Sem) vs. Word Perm** | `21.9343°` | `9.4405° ± 0.9197°` | `+13.5844` | `0.000999` | **`0.008991`** | **YES** |
| **Enc. B (Syn/Sem) vs. Sent Perm** | `21.9343°` | `8.7074° ± 3.3883°` | `+3.9037` | `0.000999` | **`0.008991`** | **YES** |
| **7-Name Levenshtein to Doreal** | `0.7959` | `0.0913 ± 0.0387` | **`+18.1943`** | `0.000999` | **`0.008991`** | **YES** |
| **Enc. A (Raw Lexical) vs. Word Perm** | `6.2425°` | `7.9312° ± 1.7553°` | `-0.9620` | `0.825175` | `1.000000` | **NO (REJECTED)** |
| **Enc. A (Raw Lexical) vs. Sent Perm** | `6.2425°` | `10.3388° ± 2.4658°` | `-1.6612` | `0.961039` | `1.000000` | **NO (REJECTED)** |
| **Enc. C (Char/Struct) vs. Word Perm** | `3.8234°` | `5.1559° ± 0.4611°` | `-2.8896` | `0.999001` | `1.000000` | **NO (REJECTED)** |
| **Enc. C (Char/Struct) vs. Sent Perm** | `3.8234°` | `9.3182° ± 2.4922°` | `-2.2048` | `1.000000` | `1.000000` | **NO (REJECTED)** |

**Plain-Language Interpretation:** When you strip away thematic/syntactic features (Encodings A and C), the two halves have *smaller* angles than random shuffles ($z < 0$). That proves the passage is **not** hiding a universal geometric or statistical cipher—rather, its genuine, statistically real structure is a **literary genre/register transition** (Light-imperative $\rightarrow$ Shadow-narrative) at sentence 54!

---

## TASK 4 — CLIFFORD ROBUSTNESS (BOUNDARIES, NORMALIZATION & TOKENIZATION)

- **Sliding Boundary Scan ($k \in \{10, 15, \dots, 60\}$):**
  - `Phase1_Original` peaks at **$k = 60$** (`34.55°`), with `31.13°` at $k = 54$ (showing `31.13°` is boundary-dependent).
  - `Encoding_B_SyntacticSemantic` peaks sharply at **exact $k = 54$** (`21.93°`, dropping to `18.13°` at $k = 60$), independently pinpointing `"Speak I, ancient Atlantis..."` as the true narrative seam.
  - `Encoding_A` (`11.10°`) and `Encoding_C` (`15.79°`) both peak at the noisy small-sample edge $k = 10$.
- **Raw vs. Normalized Stability:** `0.0°` difference for Phase 1, Encoding A, and Encoding B; `0.0189°` for Encoding C (reflecting the single collapsed double space).
- **799 vs. 801 Tokenizer Stability:** Max angle shift across Encodings A–C is `0.1919°` (`Enc A`), `0.0212°` (`Enc B`), `0.0120°` (`Enc C`).
- **$\mathrm{Spin}(7)$ Rotor Check on Encoding A:** `|norm(gpA) - norm(R gpA R~)| = 4.44e-16` (exact algebraic identity, not a text-specific secret).

---

## TASKS 5 & 6 — PROVENANCE, EDITION LINEAGE & TEXTUAL COMPARISON

- **Documented Publication Lineage:** Written by **Maurice Doreal** (pseudonym of Claude D. Dodgin, ~1898–1963), founder of the **Brotherhood of the White Temple** (founded ~1930, Denver, CO). Earliest mimeographed/booklet printings of *The Emerald Tablets of Thoth the Atlantean* date to **circa 1939**, with expanded/reprinted editions through **1948 and the 1950s**. Distinct from the historical *Tabula Smaragdina* (Arabic 8th–9th c. CE) and the Greek *Corpus Hermeticum* (1st–3rd c. CE).
- **Direct Sentence-by-Sentence Provenance Matches (Submitted ASR Transcript vs. Published Doreal Text):**
  - *Tablet VI ("The Key of Magic")*: `"Fill thou my body, O SPIRIT OF LIFE..."` $\rightarrow$ submitted `"Build thou my body, O spirit of life..."`
  - *Tablet VI/VII*: `"Name them by name, I, the Seven: THREE, FOUR, FIVE, and SIX, SEVEN, EIGHT, NINE."` $\rightarrow$ submitted `"Name them by name: I, the seven, three, four, five, and six, seven, eight, nine."`
  - *Tablet VI*: `"UNTANAS, QUERTAS, CHIETAL, and GOYANA, HUERTAL, SEMVETA–ARDAL."` $\rightarrow$ submitted `"Untanis quertus siete and Goyana, puerta, simfeta, ardal."` ($z = 18.19, p = 0.000999$)
  - *Tablet V/VI*: `"Seek ye the flame of the EARTH'S LIFE... Enter the blue-litten temple..."` $\rightarrow$ submitted `"Seek ye the flame of the Earth's light... Enter the blue-lit temple..."`
  - *Tablet VIII ("The Key of Mystery")*: `"Only by magic could they be discovered. Only by sound could their faces be seen. Sought they from the Kingdom of shadows to destroy man and rule in his place."` $\rightarrow$ submitted `"only by the baby  only by sound to their faces be seen. Some they from the kingdom of shadows destroyed man and pulled his soul."`
- **Numerical Hypothesis Test (Section 3):** The range `3–9` contains 7 integers ($9-3+1=7$) and is partitioned `3 + "and" + 4`, matching the `3 + "and" + 4` partition of the 7 names in Tablet VI. What *would* establish a deeper mathematical cipher is an independently specified decode rule that recovers non-trivial structured information above null expectation; **no such rule exists**, and the simpler ordinary explanation (Doreal's deliberate 7-lord cosmology assigning numbers `3–9` and 7 invented mantric names) fully accounts for the text.

---

## TASK 7 — UPDATED EVIDENCE LEDGER & VERIFICATION RECEIPTS

| Conclusion | Phase II Classification | Basis |
| :--- | :---: | :--- |
| `HERMES` is not registered in DAXDA NextGen; `DAXDAEngineV7` returns `PASS` (`0.21873`, `94` frames, `906` tokens). | **VERIFIED** | Direct repository scan & exact execution of `daxda_engine/engine.py`. |
| All Phase I vs. Independent Report discrepancies (`4,227` vs `4,079` bytes; `799` vs `801` tokens; `31.1257°` vs `35.1°` draft typo) are fully reconciled. | **VERIFIED** | Exact arithmetic, regex diff (`three-cornered`, `blue-lit`), and JSON audit. |
| The submitted passage is an ASR-corrupted derivative of Maurice Doreal's *Emerald Tablets* (Tablets V–VIII, ~1939/1940s), including `CHIETAL→siete` and `HUERTAL→puerta`. | **VERIFIED** | Verbatim textual parallels + 7-name Levenshtein null test ($z = 18.19, p = 0.000999$). |
| A real thematic/syntactic register shift occurs at sentence 54 (`k=54`), surviving Holm-Bonferroni correction. | **VERIFIED** | Encoding B peaks at $k=54$ (`21.93°`, $z_{\text{word}}=13.58$, Holm $p=0.00899$). |
| `31.125664°` is an intrinsic, encoding-independent geometric invariant of the text. | **REFUTED** | Fails Encoding A (`6.24°`, $p=0.825$), Encoding C (`3.82°`, $p=0.999$), and boundary scan (Phase 1 peaks at $k=60$). |
| The passage encodes a hidden cipher, 9 physical dimensions, or ancient Egyptian/Atlantean authorship. | **REFUTED / UNSUPPORTED** | Zero evidence above null expectation; modern 1930s–1940s literary provenance established. |
| Private unpublished etymology/construction rule behind Doreal's 7 coined names. | **UNKNOWN** | No surviving archival drafting notes from Dodgin available. |

### Reproducible Execution & SHA-256 Receipts
- **Reproduce Phase II:** `python3 "/Users/user/daxda next gen/CL7_0_HERMES_INVESTIGATION/phase2/run_phase2_validation.py"`
- **Full JSON Output:** [phase2_validation_report.json](file:///Users/user/daxda%20next%20gen/CL7_0_HERMES_INVESTIGATION/phase2/phase2_validation_report.json)
- **SHA-256 Receipts File:** [sha256_receipts.txt](file:///Users/user/daxda%20next%20gen/CL7_0_HERMES_INVESTIGATION/phase2/sha256_receipts.txt)
