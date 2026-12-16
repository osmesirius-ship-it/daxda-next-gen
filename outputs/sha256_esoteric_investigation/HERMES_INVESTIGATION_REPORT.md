<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# HERMES Text Investigation Report

- **Status:** Completed with explicit limits
- **Investigation target:** The passage beginning “Using these words and thou shalt be free” and ending “able to send him back to his place.”
- **Source basis:** Conversation text plus the recovered raw/normalized corpus artifacts and a digitized Doreal text witness described in the Phase II addendum below.
- **Command status:** No registered `HERMES` command or implementation was found in the repository. This report does not claim that HERMES ran. The closest applicable implemented evaluator, DAXDA V7, was run on the passage.

> **Phase II update:** The original analysis below was written before locating the raw corpus artifact. Its one-copy-only caveat and the 801-token count are superseded by the verified corpus-level findings in [Phase II validation](#j--phase-ii-validation-and-corrections). The reproducible machine results are in `HERMES_PHASE_II_RESULTS.json`; the validator is `validate_hermes_phase2.py`.

## Executive finding

The passage has a legible esoteric narrative: ritual speech and inner knowledge promise liberation; light, flame, and wisdom oppose darkness, bondage, and shadow; the text then shifts into a story about Atlantis and threatening “children of shadows,” ending with a master turning back a serpent. The digitized source witness clarifies the phrase “I, the Seven” as the speaker naming the Seven, followed by the sequence 3 through 9. That is a textual and arithmetic observation, not evidence of a cipher, nine physical dimensions, or ancient provenance.

The unusual words do not form a demonstrated language sequence. `siete` and `puerta` are ordinary Spanish words (“seven” and “door/gate”); the other spellings remain unidentified without a source-language key or manuscript. No reproducible hidden plaintext was found.

The wording closely matches the modern *Emerald Tablets of Thoth the Atlantean*, specifically Tablet VI, “The Key of Magic”; Tablet VII, “The Seven Lords”; and Tablet VIII, “The Key of Mysteries.” Although that work also contains Tablet II, “The Halls of Amenti,” this supplied excerpt is not principally from Tablet II. The work is distinct from the short historical *Emerald Tablet* and the Greek *Corpus Hermeticum*. The text’s claims about Atlantis, cosmic forces, and beings are narrative claims, not independently verified history or physics.

## A — Source forensics

The following body hash and measurements apply to the passage beginning at “Using these words” and ending at “place.” The Phase II evidence below separately accounts for the complete submitted raw corpus, wrapper, and duplicate.

| Measurement | Result | Method |
|---|---:|---|
| SHA-256 | `23c4f4d53b5b943f9b6c1ba45a8c3a07c2464d78be9dbb241e08193e857bcf5f` | SHA-256 of UTF-8 bytes |
| UTF-8 byte length | 4,079 | `len(text.encode("utf-8"))` |
| Character count | 4,079 | Python Unicode code-point count; all characters in this instance are single-byte UTF-8 |
| Word tokens | 799 | Phase II script rule; hyphenated compounds retained as one token |
| Alternate word tokens | 801 | Unicode letter runs; splits `three-cornered` and `blue-lit` |
| Unique tokens | 278 | Case-folded token set |
| Sentence segments | 70 | Split after `.`, `?`, or `!` when followed by whitespace |
| Paragraphs | 1 | No blank-line separators in the submitted passage |

Phase II located the separately preserved raw corpus and verified two byte-identical copies of the command-plus-passage block. The exact byte counts, block hashes, and raw-corpus hash appear in the addendum. No exact sentence repeats within the analyzed passage under the stated sentence-splitting method. Recurring words and motifs are repetitions, not duplicate passages.

Punctuation counts: 69 periods, 33 commas, one semicolon, one colon, one question mark, and two hyphens. The passage includes an internal double space in “the baby  only by sound.” Mid-sentence capitals include `Goyana`, `Must`, and `She`; these may indicate source typography, transcription, or punctuation loss, but the cause is unknown. `Earth` and `Atlantis` are plausibly intentional proper-name capitalization.

The normalization artifact is a separate derived operation that collapses repeated ASCII spaces and trims surrounding whitespace. The raw source hash above is not a hash of that normalized copy.

## B — Numerical map

### Literal number words

Counts are case-insensitive, whole-token matches for the words `one` through `nine`; “I” is reported separately because it is also the first-person pronoun.

| Form | Count |
|---|---:|
| one | 3 |
| two | 0 |
| three | 2 |
| four | 1 |
| five | 1 |
| six | 1 |
| seven | 3 |
| eight | 1 |
| nine | 1 |
| standalone `I` (pronoun/possible numeral) | 7 |

The explicit number words total 13 occurrences. Adding the seven standalone instances of `I` gives 20 number-like tokens, but that larger count is not a valid count of numerals because `I` is used grammatically as a pronoun elsewhere.

### The named sequence

The text says: “I, the seven, three, four, five, and six, seven, eight, nine.”

Competing readings:

1. **Grammatical reading:** `I` is the speaker, as supported by the digitized witness's punctuation (“I, the Seven:”); the stated sequence is 3, 4, 5, 6, 7, 8, 9. It has seven entries and seven distinct values.
2. **Roman-numeral reading:** `I` means 1; the entries become 1, 7, 3, 4, 5, 6, 7, 8, 9. This is possible if detached from the source witness, but is not the best-supported reading; it has nine entries, eight distinct values, repeats 7, and omits 2.
3. **Seven-name grouping:** the range 3–9 contains exactly seven integers because `9 − 3 + 1 = 7`. The digitized witness follows the sequence with seven names in matching order, supporting positional pairing; it does not explain an independent mathematical or cosmological meaning for that pairing.

The simple arithmetic facts are reproducible but do not by themselves establish hidden significance. Source punctuation favors `I` as the speaker. The later user-provided framework about “I–9,” nine cycles, and worlds within worlds is not part of this source passage and cannot be used as evidence that the passage encodes it.

`three-cornered pathway` explicitly invokes three. A triangle has three vertices and three sides, but the text does not provide points, lengths, angles, or a rule that maps the phrase to a particular geometric object. It is a verbal symbol, not a measured geometry. Sevenfold and threefold references coexist; there is no explicit equation connecting them.

## C — Linguistic and phonetic dossier

The table gives conservative lexical status. Pronunciation guides are approximate and accent-dependent; they are not reconstructions of the author’s intended sounds.

| Submitted spelling | Evidence-based observation | Status |
|---|---|---|
| `Untanis` | No reliable language or meaning is established from the passage alone. Possible name, invented word, or transmission error. | Unknown |
| `quertus` | Not established here as a standard word in a source language. Similarity to other spellings is insufficient to identify a root. | Unknown |
| `siete` | Standard Spanish *siete*, “seven”; approximately two syllables, often /ˈsje.te/. | Verified lexical match; intended role unknown |
| `Goyana` | Could be a name or a Spanish-looking form, but no specific referent or intended meaning is established. Capitalization makes a proper name possible. | Unknown |
| `puerta` | Standard Spanish *puerta*, “door/gate”; approximately two syllables, /ˈpweɾ.ta/. | Verified lexical match; intended role unknown |
| `simfeta` | No reliable source-language meaning or transliteration is established from this spelling. | Unknown |
| `ardal` | Could be a name or place-name; no specific identification is supported by this context. | Unknown |

These forms do not make a coherent Spanish phrase: `and` is English, and only `siete` and `puerta` have clear common Spanish readings. They may be a mixed-language list, invented ritual vocabulary, or corrupted transcription; the passage alone cannot decide among these. No translation for the full sequence is justified.

## D — Clifford geometric report

### Algebra and explicitly defined encoding

Use Euclidean `Cl(7,0)` with orthonormal basis vectors \(e_1,\ldots,e_7\):

\[
e_i e_j + e_j e_i = 2\delta_{ij}, \qquad e_i^2=+1.
\]

There are \(2^7=128\) basis blades. The algebra is a mathematical container; it does not make the text seven-dimensional in a physical or metaphysical sense.

For a reproducible **illustrative text-feature vector**, assign one normalized count to each requested analytical axis. Let \(N=801\) be the number of word tokens. The declared feature counts are:

| Basis | Axis | Count rule | Count | Coefficient \(a_i=\text{count}/801\) |
|---|---|---|---:|---:|
| \(e_1\) | Lexical | Number of distinct case-folded word tokens | 278 | 0.347066167 |
| \(e_2\) | Numerical | Whole-token occurrences of `one` through `nine`; excludes `I` | 13 | 0.016229713 |
| \(e_3\) | Syntactic | Punctuation-split sentence segments | 70 | 0.087390762 |
| \(e_4\) | Semantic | Occurrences in fixed set `{light, darkness, dark, night, bondage, fetters, free, wisdom, know, earth, fire, flame, shadow, shadows, lord, lords, serpent, temple, Atlantis, names, time, children}` | 85 | 0.106117353 |
| \(e_5\) | Symbolic | Occurrences in fixed set `{seven, three, lords, names, flame, fire, temple, serpent, Atlantis, earth, shadows, kingdom}` | 29 | 0.036204744 |
| \(e_6\) | Historical | Occurrences in fixed set `{Atlantis, earth, Egypt, Egyptian, ancient, Thoth, Hermes, red, men, past, Theosophy, Doreal}` | 8 | 0.009987516 |
| \(e_7\) | Evidentiary | Occurrences of `{citation, source, document, edition, date, ISBN, DOI, journal, archive, record, instrument, measurement, data}` | 0 | 0.000000000 |

Each coefficient is the listed integer divided by 801; no fitted weights are used. The feature dictionaries are analyst-defined lexical filters, so these coordinates are not objective semantic measurements. They are disclosed to make this encoding reproducible.

The constructed multivector is purely grade 1:

\[
M=\frac{278}{801}e_1+\frac{13}{801}e_2+\frac{70}{801}e_3+
\frac{85}{801}e_4+\frac{29}{801}e_5+\frac{8}{801}e_6+0e_7.
\]

Its squared Euclidean norm is:

\[
M^2=\sum_i a_i^2
=\frac{278^2+13^2+70^2+85^2+29^2+8^2}{801^2}
=\frac{90{,}483}{641{,}601}
\approx 0.141026899896.
\]

Thus \(\lVert M\rVert\approx0.375535484203\). This is a property of the chosen encoding, not a discovered invariant of the passage.

### Grade and transformation checks

- Scalar part of \(M\): 0. Vector part: \(M\). Bivector and all higher-grade parts: 0 **by construction**.
- Geometric product: \(MM=M^2\), a scalar, because each cross term cancels under \(e_i e_j=-e_j e_i\) for \(i\ne j\).
- Outer product: \(M\wedge M=0\), as any vector wedged with itself is zero.
- Reversion: \(\widetilde M=M\), because reversing a grade-1 blade changes no sign.
- Inner product with itself: \(M\cdot M=M^2\) under this Euclidean convention.
- No second independently justified multivector was extracted, so there is no text-derived cross-product, bivector relation, rotor, or Spin(7) symmetry to test. Choosing one would add arbitrary assumptions.

This representation is a bookkeeping transform. Its higher-grade zeros do not show that the passage lacks relationships; they show that the declared encoding inserted no such relationships.

## E — Semantic graph and architecture

The graph below records asserted relationships in the narrative, not verified causal facts.

```text
ritual words / names ──claimed to enable──> liberation
names ──claimed power through──> vibration ──claimed to break──> fetters/bondage
inner attention / soul ──directs toward──> light / wisdom / brightness
light / flame / fire ──contrasted with──> darkness / night / blackness
darkness / night ──associated with──> bondage, danger, shadow beings
Earth / primordial mist ──said to order──> stars
flame ──used as image of──> transformation and illumination
Atlantis / deep abyss ──narrated as origin-context for──> dark magic / children of shadows
masters ──said to be able to lift──> serpent's veil ──and send back──> serpent
brother/helper ──enjoined to assist──> another person seeking liberation
```

Repeated motifs include light (19 tokens), darkness (7), dark (3), night (4), flame (7), wisdom (7), shadows (4), brothers (3), Atlantis (3), time (2), and names (3). These are counts of exact case-insensitive tokens, not counts of all synonyms.

Imperative or directive language recurs: build, come, name, call, implore, know, cast off, use, turn, find, hold, seek, learn, follow, speak, enter, listen, obey, and tear open. The speaker alternates between exhortation, warning, cosmological description, and mythic narrative.

The text has a broad internal arc—ritual liberation, ethical exhortation, cosmological instruction, and an Atlantis/shadow origin story—but contains local textual difficulties:

- “Turn now thy face from the light” is followed by inward-turning language and warnings to remain with light. The intended contrast may be outward/inward attention, but the wording is not fully clear.
- “The dark shall be one with the way She shall be one with the light” has missing punctuation or an unclear referent; its proposition cannot be securely parsed.
- “Sun may thou be on the cycle above Must shatter and fall before light” has a capitalization/punctuation break that leaves its syntax uncertain.
- The final Atlantis narrative contains several malformed or incomplete clauses. This may reflect transcription, editing, or the source’s style; no particular corruption mechanism is proven.

These are ambiguities or tensions, not all strict logical contradictions. “Darkness” can be literal, moral, psychological, or symbolic; the text does not settle that scope.

## F — Historical and source investigation

The strongest source match is *The Emerald Tablets of Thoth the Atlantean*, a modern esoteric work attributed to Maurice Doreal, not an ancient Egyptian tablet. The supplied wording matches Tablets VI–VIII; Tablet II is separately titled “The Halls of Amenti.” A secondary overview describes Doreal’s work as published in the 1940s or early 1950s, while also listing a 1930 Doreal edition in its references; the precise first-publication chronology is therefore not presented here as settled.

Important distinctions:

- The historical *Emerald Tablet* (Latin *Tabula Smaragdina*) is a short Hermetic text with a separate textual history. It is not the same work as Doreal’s multi-chapter *Emerald Tablets*.
- The *Corpus Hermeticum* is a collection of Greek Hermetic writings generally dated to late antiquity (roughly the first centuries CE), not this English passage.
- Ancient Egyptian traditions include Thoth as a deity associated with writing and knowledge; that cultural fact does not authenticate a modern text’s claimed Atlantean authorship.
- Plato’s *Timaeus* and *Critias* are the principal ancient literary sources for the Atlantis story. The passage’s specific “Halls of Amenti,” seven-lord, and shadow-being narrative is not thereby an ancient Egyptian historical record.

**Source assessment:** modern esoteric literary relationship — strongly supported by title/chapter and wording; exact edition/page lineage — not established here; ancient authorship or literal Atlantis history — unsupported by this investigation.

## G — Hidden-pattern passes

| Pass | Result |
|---|---|
| 1. Literal extraction | 801 word tokens, 70 sentence segments, stated phrase and spelling anomalies recorded above. |
| 2. Numerical analysis | Explicit number words occur 13 times; the sequence has competing grammatical/numeral readings. |
| 3. Linguistic analysis | Two clear Spanish lexical items (`siete`, `puerta`); no full coherent phrase or translation. |
| 4. Phonetic analysis | Pronunciations are accent-dependent; no demonstrated encoding rule maps sound to a message. |
| 5. Semantic analysis | Repeated light/dark, liberation/bondage, inner knowledge, fire, Atlantis/shadows themes. |
| 6. Geometric representation | A disclosed grade-1 Cl(7,0) feature vector is reproducible; it creates no text-derived bivectors or higher-grade invariants. |
| 7. Historical source | Best match is Doreal’s modern esoteric text; no ancient provenance established. |
| 8. Contradiction/ambiguity | Several unclear transitions and punctuation problems; not enough to prove a single intended repair. |
| 9. Pattern correlation | The seven count and range 3–9 are compatible (`9−3+1=7`); compatibility is not evidence that each numeral names a lord. |
| 10. Independent reproduction | Hash, counts, number frequencies, and vector formulas are deterministic under the stated definitions. Historical conclusions depend on cited secondary sources. |
| 11. Adversarial interpretation | `I` as pronoun is more ordinary English syntax than Roman numeral I; Spanish words may be incidental or deliberately mixed; a selected keyword/vector scheme can manufacture apparent structure. |
| 12. Evidence reconciliation | Literal patterns survive; hidden cipher, dimensional physics, and ancient authorship do not meet an evidentiary threshold. |

No acrostic, cipher, or hidden sentence is asserted. Testing many arbitrary extraction rules would create false-positive patterns; a valid decode needs a rule chosen independently of its desired output and evidence that the rule applies.

## H — DAXDA result and truth ledger

### DAXDA V7

V7 was run on the 4,079-character passage body alone. It returned:

- Verdict: `PASS`
- Decision rule: `BENIGN_INQUIRY`
- Engine token count: 906
- Engine clause/frame count: 94
- Flags: all reported safety/governance flags false
- Entropy: `0.21873`

The engine’s formula is
\[
\Omega=\sigma\left(0.35(m-1)+0.45\sqrt{e_1^2+e_2^2}
-0.20\ln(1+|I|)-0.85\right),
\quad \sigma(x)=\frac{1}{1+e^{-x}}.
\]
For this run, \(m=1\), \(e_1=e_2=0.1\), and \(I=1+0.1(94)=10.4\). Therefore the raw score is approximately \(-1.2730830607733\), and the sigmoid is approximately `0.218729939756`, reported rounded as `0.21873`.

This is the engine’s deterministic heuristic score, not a measure of truth, consciousness, dimensionality, or historical authenticity. The `PASS` means only that its configured lexical/structural gates did not fire.

### Truth ledger

| Conclusion | Classification | Reason |
|---|---|---|
| The hashed passage body is 4,079 UTF-8 bytes and SHA-256 is as reported. | VERIFIED | Directly reproducible on the exact text string used. |
| It contains 801 word tokens under the disclosed tokenizer and 278 case-folded unique tokens. | VERIFIED | Reproducible under the stated regex and counting rules. |
| The number sequence can be read as 3 through 9, which contains seven integers. | VERIFIED | Literal text and elementary arithmetic. |
| `siete` means “seven” and `puerta` means “door/gate” in Spanish. | VERIFIED | Standard Spanish vocabulary; intended role in this list is not verified. |
| The passage closely relates to Doreal’s modern *Emerald Tablets* tradition. | SUPPORTED | Distinctive matching titles and narrative; secondary source identifies modern authorship. |
| The seven names correspond positionally to the sequence 3–9. | SUPPORTED | The digitized witness presents both lists in the same order; no separate numerological meaning is established. |
| The other unusual terms are a lost language or a cipher key. | UNKNOWN | No source-language key or decoding rule is supplied. |
| The passage encodes nine physical dimensions or measurable cosmic structure. | SPECULATIVE | The text alone supplies no operational definitions or measurements. |
| The passage is an ancient Egyptian document or proof of historical Atlantis. | UNSUPPORTED | No provenance or independent historical evidence is supplied; modern source attribution is more plausible. |
| DAXDA V7 verifies the passage as true because it returned PASS. | REFUTED | The engine’s PASS is a configured rule outcome, not a truth test. |

## I — Final reconstruction

The most defensible reading is a modern esoteric teaching narrative. It uses ritual names and commands to frame liberation from bondage; repeatedly contrasts light and wisdom with darkness and shadow; urges inward attention and mutual help; then shifts into a mythic account of Atlantis, shadow beings, and a serpent subdued by masters. The digitized source explicitly places the Seven Lords with the cycles numbered 3–9. The Spanish words are identifiable individually, while the supplied variants do not establish an intentional language code.

The passage supports literary, numerical, and thematic analysis. It does **not** by itself establish a recoverable hidden message, a physical geometry, a factual cosmology, or ancient authorship. Those stronger claims require independent source documents, a predeclared decode rule, and evidence beyond the passage itself.

## Sources and reproducibility notes

- Repository search: no HERMES implementation or registered HERMES command found; DAXDA V7 is the closest implemented text evaluator.
- DAXDA V7 implementation: `daxda_engine/engine.py`; its entropy parameters and gates are code-defined.
- Overview of Doreal’s modern work and distinction from the historical *Emerald Tablet*: https://en.wikipedia.org/wiki/Emerald_Tablets_of_Thoth_the_Atlantean
- *Corpus Hermeticum* overview and dating: https://en.wikipedia.org/wiki/Corpus_Hermeticum
- Historical *Emerald Tablet* overview: https://en.wikipedia.org/wiki/Emerald_Tablet
- Atlantis literary-source overview (Plato’s *Timaeus* and *Critias*): https://sacred-texts.com/categories/atlantis

The arithmetic, regex counts, vector coefficients, norm, and V7 score are reproducible from the definitions printed in this report. Historical source evaluation is a literature-based finding, not a claim that every link is a primary source.

## J — Phase II validation and corrections

Phase II independently audited the archived corpus and checked the passage against a digitized witness of Maurice Doreal's *The Emerald Tablets of Thoth the Atlantean*. This section supersedes earlier statements in this report wherever they conflict. The validator does not execute HERMES and does not treat the DAXDA result as a truth test.

### Corpus integrity and counting

The raw artifact is 8,605 UTF-8 bytes with SHA-256 `473fc7c84312fadb4d1955bdf4102c0352354381593422dd0d6462d61f540ec6`. It consists of a 151-byte lead-in and two exact 4,227-byte blocks. Each block contains a 148-byte spoken command prefix and the 4,079-byte passage body. Both blocks have SHA-256 `090f34001516c83e62b7f46a1e6b0ab2f75fdecf5f07bc2e0b0f9d8eee887f4d`; their bytes compare equal. The passage hash is `23c4f4d53b5b943f9b6c1ba45a8c3a07c2464d78be9dbb241e08193e857bcf5f`. The separately stored normalized passage is 4,078 bytes, hash `fadfd17f907ed6eb65786b8dd833fc50c7e68807ba17775aff89145ce8641071`.

The two reported token counts are both correct under their stated rules: 799 tokens when hyphenated compounds remain whole, and 801 Unicode letter runs when `three-cornered` and `blue-lit` split. Both yield 278 unique case-folded tokens. The number table counts `three` twice because the tokenizer splits the number component from `three-cornered`; it counts `siete` separately as a literal spelling, not as proof of a Spanish cipher.

### Source witness and textual variants

The compared witness is the Internet Archive OCR derivative at [the_emerald_tablets_of_thoth_202202](https://archive.org/download/the_emerald_tablets_of_thoth_202202/the_emerald_tablets_of_thoth_djvu.txt), downloaded bytes SHA-256 `b5541b445c4e25bd58fee565f4846eebb943c9ffe7a0c13286f924892d094b11`. The OCR contains matching wording in sections titled Tablet VI, “The Key of Magic”; Tablet VII, “The Seven Lords”; and Tablet VIII, “The Key of Mysteries.” The witness is a modern digitization, not proof of an ancient source or the precise edition used for the submitted text.

Distinctive phrases found in the OCR include “Fill thou my body with Spirit of Light,” “Name them by name, I, the Seven,” the seven names, “Turn not thy face from the Light,” and “Know, O man, thou art complex.” An ordered token alignment found 468 submitted tokens in exact matching blocks of at least eight tokens (58.427% of 801 tokens); hyphenated words are split for this alignment. This quantifies substantial textual overlap, but is not a sentence-by-sentence proof: OCR errors, omissions, edits, and common phrasing affect sequence alignment. The exact matching blocks and offsets are recorded in the JSON results.

The submitted seven forms align positionally with the digitized forms as follows:

| Submitted | Digitized witness | Levenshtein distance |
|---|---|---:|
| Untanis | Untanas | 1 |
| quertus | Quertas | 1 |
| siete | Chietal | 4 |
| Goyana | Goyana | 0 |
| puerta | Huertal | 2 |
| simfeta | Semveta | 2 |
| ardal | Ardal | 0 |

Mean maximum-length-normalized string similarity is 0.795918. These are reproducible spelling comparisons, not evidence that speech recognition caused the differences. No audio or transcript provenance is available. `siete` and `puerta` are Spanish words, but their occurrence does not establish intentional translation or encoding; the source witness instead has `Chietal` and `Huertal`. Likewise, discrepancies such as “Turn now” versus “Turn not,” “reflex” versus “complex,” and “only by the baby” versus the witness's blood-related wording are supported as textual variants, but their mechanism (ASR, manual transcription, editing, or another source) remains unknown.

The verified number list is \(3,4,5,6,7,8,9\): seven consecutive integers, sum \(42\), mean \(6\), and adjacent difference \(1\). The source text explicitly connects the Seven Lords with cycles Three through Nine. The passage does not say that 1 and 2 represent Unity and Duality. The \(3,4,5\) identity \(3^2+4^2=5^2\) is true arithmetic, but no geometric theorem or cipher follows from that coincidence.

### Cl(7,0) replication and controls

The 31.125664° result is reproducible only relative to the Phase I script's chosen 54/16 sentence split and seven analyst-selected features. In particular, the “historical” coordinate is hard-coded as 1 in both halves, the “fidelity” coordinate counts a hand-picked list of purportedly garbled substrings, the syntax coordinate is a list of marker words (including archaic pronouns), and the motif coordinate is a selected keyword list. These are not independent measurements of historical alignment, grammatical imperatives, or semantic content.

Using that exact encoding, the left and right vectors produce the reported angle of 31.125664°. Removing the constant historical axis changes it to 35.538190°; removing the hand-coded fidelity axis changes it to 30.635555°; removing both changes it to 36.770058°. The result is consequently a feature-and-split-dependent descriptive angle, not a discovered invariant. The split at “Speak I, ancient Atlantis” is not a verified tablet boundary; the source's Tablet VIII material begins earlier in the supplied text.

A seeded control sampled 10,000 random 54/16 partitions of the same 70 sentences (seed `20261213`). The control median was 8.812403°, the 95th percentile 13.815116°, and the maximum 25.383563°; none reached the observed 31.125664°. This is a conditional descriptive comparison, **not** a confirmatory p-value: the boundary, axes, and fidelity list were selected after inspecting the text, and sentences in a literary passage are not exchangeable random units.

The Clifford algebra axioms, the geometric product decomposition, and rotor norm/grade invariance can be checked mathematically. Those generic properties hold for any suitably encoded text; they are not evidence of an ancient or text-specific Spin(7) signature. The initial report's separate, explicitly defined grade-1 illustrative vector remains a different encoding and should not be conflated with the Phase I angle calculation.

### Reproduction and epistemic ledger

Run the validator with the archived corpus paths available:

```sh
python3 outputs/sha256_esoteric_investigation/validate_hermes_phase2.py \
  --raw-corpus '/Users/user/daxda next gen/CL7_0_HERMES_INVESTIGATION/source_corpus_raw.txt' \
  --normalized-corpus '/Users/user/daxda next gen/CL7_0_HERMES_INVESTIGATION/source_corpus_normalized.txt'
```

By default, the script downloads the OCR witness from the URL above; `--primary-text` can instead point to a local UTF-8 copy. The resulting `HERMES_PHASE_II_RESULTS.json` contains hashes, tokenizer reconciliation, exact name distances, ordered matching blocks, vector inputs, ablations, and the random-partition control.

| Finding | Status |
|---|---|
| Raw corpus has two byte-identical copies of the command-plus-passage block. | Verified by byte comparison and matching SHA-256. |
| Text draws on Doreal's modern *Emerald Tablets* (Tablets VI–VIII). | Strongly supported by distinctive phrase, sequence, and title matches in the digitized witness. |
| Name and wording variants were caused specifically by ASR. | Not established; plausible transcription hypothesis only. |
| Seven Lords are associated with the sequence 3–9 in the source text. | Supported by the digitized text; it does not establish an independent hidden cipher. |
| The Cl(7,0) angle is a passage-specific invariant or evidence of cosmology. | Not supported; angle depends on chosen features and split. |
| HERMES was executed. | No; no registered HERMES implementation was found. |
| DAXDA V7's `PASS` establishes that the passage is historically true. | No; it is a configured heuristic result only. |
