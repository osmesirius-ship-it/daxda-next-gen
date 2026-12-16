#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Reproduce the Phase II source, provenance, number, and geometry checks.

The corpus is supplied as a local input. The comparison text defaults to the
Internet Archive OCR derivative of Doreal's work; it can also be supplied as a
local UTF-8 text file. This is an analysis script, not a HERMES implementation.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import math
import random
import re
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple


PRIMARY_OCR_URL = (
    "https://archive.org/download/the_emerald_tablets_of_thoth_202202/"
    "the_emerald_tablets_of_thoth_djvu.txt"
)
MARKER = "daxdatake this in to account"
PASSAGE_START = "Using these words and thou shalt be free."
TRANSITION = "Speak I, ancient Atlantis"

NUMBER_WORDS = {
    "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "siete",
}
LIGHT_TERMS = {
    "light", "brightness", "sun", "flame", "fire", "shines", "brightly",
    "glare", "lit",
}
DARK_TERMS = {
    "darkness", "dark", "night", "black", "shadows", "abyss", "serpent",
    "bondage", "fetters",
}
IMPERATIVE_MARKERS = {
    "build", "fill", "come", "name", "know", "cast", "use", "let", "take",
    "divide", "turn", "find", "roll", "hold", "listen", "follow", "search",
    "learn", "seek", "speak", "enter", "be", "list", "tear", "ye", "thou",
    "thee", "thy", "o",
}
THEMATIC_TERMS = {
    "free", "fetters", "bind", "bondage", "liberation", "chain", "key",
    "save", "light", "darkness", "night", "brightness", "dark", "black",
    "sun", "glare", "shines", "inward", "outward", "within", "thought",
    "thoughts", "soul", "brain", "wisdom", "master", "seven", "lords",
    "untanis", "quertus", "siete", "goyana", "puerta", "simfeta", "ardal",
    "vibration", "earth", "earth's", "stars", "balance", "primordial",
    "mist", "law", "cosmos", "blue-lit", "temple", "three-cornered",
    "pathway", "below", "voice", "flame", "fire", "bathe", "reflex",
    "brightly", "shatter", "atlantis", "kingdom", "shadows", "abyss", "deep",
    "past", "children", "beings", "blood", "float", "baby", "sound", "faces",
    "form", "pulled", "serpent", "veil", "veils", "masters", "magic", "lift",
    "place",
}
GARBLED_SUBSTRINGS = (
    "Build thou my body",
    "Untanis quertus siete",
    "Sun may thou be on the cycle above Must",
    "Now divide this wisdom",
    "Turn now thy face from the light",
    "master of else is brought",
    "Roll thou to realms",
    "Listen to my voice obey",
    "She shall be one with the light",
    "Seek ye the flame of the Earth's light bathe",
    "and light force into thy brain",
    "wisdom of red men called from the purpose",
    "dug into darkness used dark magic called",
    "All who can look to they are forfeit",
    "All just as were they called",
    "making hidden faces plans",
    "Then they Atlantis the shadows",
    "they to float on man",
    "force brought the state of man",
    "Then said on the glory",
    "only by the baby",
    "Some they from the kingdom",
)


def tokenize(text: str) -> List[str]:
    return re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?(?:-[A-Za-z]+)?", text)


def split_sentences(text: str) -> List[str]:
    return [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+", text.strip())
        if sentence.strip()
    ]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def primary_text(path: Path | None) -> Tuple[str, str, str]:
    if path:
        content = path.read_bytes()
        return content.decode("utf-8", "replace"), str(path), sha256(content)
    request = urllib.request.Request(
        PRIMARY_OCR_URL, headers={"User-Agent": "DAXDA-text-audit/1.0"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        content = response.read()
    return content.decode("utf-8", "replace"), PRIMARY_OCR_URL, sha256(content)


def normalized_ocr(text: str) -> str:
    text = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", text)
    return re.sub(r"\s+", " ", text).casefold()


def levenshtein(left: str, right: str) -> int:
    row = list(range(len(right) + 1))
    for i, a in enumerate(left, start=1):
        previous, row[0] = row[0], i
        for j, b in enumerate(right, start=1):
            old = row[j]
            row[j] = min(row[j] + 1, row[j - 1] + 1, previous + (a != b))
            previous = old
    return row[-1]


def source_forensics(raw_path: Path, normalized_path: Path) -> Tuple[Dict, str, List[str]]:
    raw_bytes = raw_path.read_bytes()
    raw = raw_bytes.decode("utf-8")
    starts = [match.start() for match in re.finditer(re.escape(MARKER), raw)]
    if len(starts) != 2:
        raise ValueError(f"Expected two repeated blocks, found {len(starts)}")
    blocks = [
        raw[starts[0]:starts[1]],
        raw[starts[1]:],
    ]
    if blocks[0] != blocks[1]:
        raise ValueError("The two repeated blocks are not byte-identical")
    first_passage = blocks[0].index(PASSAGE_START)
    command_prefix = blocks[0][:first_passage]
    passage = blocks[0][first_passage:]
    normalized_expected = re.sub(r"[ \t]{2,}", " ", passage).strip()
    norm_bytes = normalized_path.read_bytes()
    if norm_bytes.decode("utf-8") != normalized_expected:
        raise ValueError("Normalized copy does not match the documented transform")

    raw_tokens = tokenize(raw)
    passage_tokens = tokenize(passage)
    unicode_tokens = re.findall(
        r"[^\W_]+(?:['’][^\W_]+)?", passage, flags=re.UNICODE
    )
    passage_sentences = split_sentences(passage)
    sentence_counts = Counter(sentence.casefold() for sentence in passage_sentences)

    return (
        {
            "raw": {
                "sha256": sha256(raw_bytes),
                "utf8_bytes": len(raw_bytes),
                "token_count_script_rule": len(raw_tokens),
                "unique_casefolded_tokens_script_rule": len(
                    {token.casefold() for token in raw_tokens}
                ),
                "sentence_segments": len(split_sentences(raw)),
                "paragraphs_by_nonempty_line": len(
                    [line for line in raw.splitlines() if line.strip()]
                ),
            },
            "wrapper_bytes": len(raw[:starts[0]].encode("utf-8")),
            "occurrences": [
                {
                    "bytes": len(block.encode("utf-8")),
                    "sha256": sha256(block.encode("utf-8")),
                }
                for block in blocks
            ],
            "blocks_byte_identical": True,
            "command_prefix_bytes": len(command_prefix.encode("utf-8")),
            "passage": {
                "sha256": sha256(passage.encode("utf-8")),
                "utf8_bytes": len(passage.encode("utf-8")),
                "token_count_script_rule": len(passage_tokens),
                "unique_casefolded_tokens": len(
                    {token.casefold() for token in passage_tokens}
                ),
                "token_count_unicode_letter_runs": len(unicode_tokens),
                "sentence_segments": len(passage_sentences),
                "repeated_exact_sentences": [
                    sentence
                    for sentence, count in sentence_counts.items()
                    if count > 1
                ],
            },
            "normalized_copy": {
                "sha256": sha256(norm_bytes),
                "utf8_bytes": len(norm_bytes),
                "matches_collapsed_ascii_whitespace_transform": True,
            },
            "tokenizer_reconciliation": (
                "The script tokenizer keeps hyphenated compounds as one token; "
                "the Unicode-letter-run counter splits the two hyphenated forms "
                "three-cornered and blue-lit, producing 801 rather than 799."
            ),
        },
        passage,
        passage_sentences,
    )


def source_comparison(passage: str, primary: str) -> Dict:
    primary_norm = normalized_ocr(primary)
    passage_tokens = re.findall(r"[a-z]+(?:'[a-z]+)?", passage.casefold())
    witness_tokens = re.findall(r"[a-z]+(?:'[a-z]+)?", primary_norm)
    matcher = difflib.SequenceMatcher(None, passage_tokens, witness_tokens)
    matching_blocks = [
        block for block in matcher.get_matching_blocks() if block.size >= 8
    ]
    exact_phrases = [
        "Fill thou my body with Spirit of Light",
        "Name them by name, I, the Seven",
        "Untanas, Quertas, Chietal",
        "Goyana, Huer",
        "Semveta",
        "Turn not thy face from the Light",
        "Know, O man, thou art complex",
        "Only through blood could they have formed being",
        "the three-cornered pathway",
    ]
    phrase_hits = {
        phrase: phrase.casefold() in primary_norm for phrase in exact_phrases
    }

    submitted_names = [
        "Untanis", "quertus", "siete", "Goyana", "puerta", "simfeta", "ardal"
    ]
    witness_names = [
        "Untanas", "Quertas", "Chietal", "Goyana", "Huertal", "Semveta", "Ardal"
    ]
    name_comparison = []
    for submitted, witness in zip(submitted_names, witness_names):
        distance = levenshtein(submitted.casefold(), witness.casefold())
        name_comparison.append(
            {
                "submitted": submitted,
                "digitized_witness": witness,
                "levenshtein_distance": distance,
                "max_length_normalized_similarity": round(
                    1 - distance / max(len(submitted), len(witness)), 6
                ),
            }
        )

    source_edition_claims = {
        "digitized_witness": (
            "Internet Archive item the_emerald_tablets_of_thoth_202202, "
            "OCR derivative of a 48-page scanned text"
        ),
        "published_date_of_this_witness": "not established by item metadata",
        "secondary_bibliographic_claim": (
            "Some secondary references list a Doreal 1930 edition, while other "
            "scholarship treats the publication chronology as uncertain."
        ),
        "textual_scope": [
            "Tablet VI: The Key of Magic (invocation and seven names)",
            "Tablet VII: The Seven Lords (light passage)",
            "Tablet VIII: The Key of Mysteries (Earth/fire/Atlantis passage)",
        ],
    }
    return {
        "source_url": PRIMARY_OCR_URL,
        "phrase_presence_in_normalized_ocr": phrase_hits,
        "ordered_token_alignment": {
            "tokenization": (
                "Case-folded alphabetic tokens; hyphenated compounds split; "
                "SequenceMatcher matching blocks of at least eight tokens."
            ),
            "submitted_token_count": len(passage_tokens),
            "witness_token_count": len(witness_tokens),
            "matched_tokens_in_reported_blocks": sum(
                block.size for block in matching_blocks
            ),
            "submitted_token_coverage": round(
                sum(block.size for block in matching_blocks)
                / len(passage_tokens),
                6,
            ),
            "blocks": [
                {
                    "submitted_token_start": block.a,
                    "witness_token_start": block.b,
                    "token_count": block.size,
                    "text": " ".join(
                        passage_tokens[block.a:block.a + block.size]
                    ),
                }
                for block in matching_blocks
            ],
            "interpretation_limit": (
                "This is ordered lexical corroboration, not a sentence-by-sentence "
                "proof of exact copying; OCR omissions, edits, and common phrasing "
                "affect the alignment."
            ),
        },
        "submitted_to_witness_name_comparison": name_comparison,
        "mean_normalized_string_similarity": round(
            sum(x["max_length_normalized_similarity"] for x in name_comparison)
            / len(name_comparison),
            6,
        ),
        "limits": [
            "Phrase presence in an OCR derivative is textual corroboration, not proof "
            "that the supplied variants were caused by speech recognition.",
            "The seven target forms are treated as a positional comparison; the "
            "spelling differences alone do not establish an audio mechanism.",
            "The digitized witness is not demonstrated to be the exact edition or "
            "transcript source used by the investigator.",
        ],
        "edition_assessment": source_edition_claims,
    }


def number_analysis(passage: str) -> Dict:
    words = [token.casefold() for token in tokenize(passage)]
    counts = Counter(
        component
        for word in words
        for component in word.split("-")
        if component in NUMBER_WORDS
    )
    seven_sequence = [3, 4, 5, 6, 7, 8, 9]
    return {
        "literal_number_token_counts": {
            word: counts[word]
            for word in [
                "one", "two", "three", "four", "five", "six", "seven",
                "eight", "nine", "siete",
            ]
        },
        "three_to_nine": {
            "sequence": seven_sequence,
            "count": len(seven_sequence),
            "sum": sum(seven_sequence),
            "mean": sum(seven_sequence) / len(seven_sequence),
            "difference_between_adjacent_terms": [
                seven_sequence[i + 1] - seven_sequence[i]
                for i in range(len(seven_sequence) - 1)
            ],
            "3_plus_4_plus_5_pythagorean_identity": 3**2 + 4**2 == 5**2,
            "group_sums": [sum((3, 4, 5)), sum((6, 7, 8, 9))],
        },
        "interpretation": (
            "The digitized Tablet VII explicitly identifies Three through Nine "
            "as the cycles from which the Seven descend. In the submitted wording, "
            "I is best read as the speaker in context, not a numeral. The passage "
            "does not state that 1 and 2 are reserved for Unity and Duality."
        ),
    }


def sentence_features(sentence: str) -> Dict:
    tokens = [token.casefold() for token in tokenize(sentence)]
    return {
        "tokens": tokens,
        "numbers": any(token.split("-")[0] in NUMBER_WORDS for token in tokens),
        "syntactic_marker": any(token in IMPERATIVE_MARKERS for token in tokens),
        "light_hits": sum(token in LIGHT_TERMS for token in tokens),
        "dark_hits": sum(token in DARK_TERMS for token in tokens),
        "motif": any(token in THEMATIC_TERMS for token in tokens),
        "hardcoded_garble_match": any(
            substring in sentence for substring in GARBLED_SUBSTRINGS
        ),
    }


def feature_vector(features: Sequence[Dict], historical_value: float = 1.0) -> List[float]:
    sentence_count = max(1, len(features))
    all_tokens = [token for item in features for token in item["tokens"]]
    token_count = max(1, len(all_tokens))
    unique_count = len(set(all_tokens))
    number_count = sum(item["numbers"] for item in features)
    syntactic_count = sum(item["syntactic_marker"] for item in features)
    light = sum(item["light_hits"] for item in features)
    dark = sum(item["dark_hits"] for item in features)
    motif_count = sum(item["motif"] for item in features)
    garble_count = sum(item["hardcoded_garble_match"] for item in features)
    return [
        unique_count / token_count,
        number_count / sentence_count,
        syntactic_count / sentence_count,
        light / (light + dark) if light + dark else 0.5,
        motif_count / sentence_count,
        historical_value,
        (sentence_count - garble_count) / sentence_count,
    ]


def angle_degrees(left: Sequence[float], right: Sequence[float]) -> float:
    dot = sum(a * b for a, b in zip(left, right))
    norm = math.sqrt(
        sum(a * a for a in left) * sum(b * b for b in right)
    )
    cosine = max(-1.0, min(1.0, dot / norm))
    return math.degrees(math.acos(cosine))


def cross_grade_bivector(left: Sequence[float], right: Sequence[float]) -> Dict[str, float]:
    return {
        f"e{i + 1}{j + 1}": left[i] * right[j] - left[j] * right[i]
        for i in range(len(left))
        for j in range(i + 1, len(left))
    }


def geometric_controls(sentences: Sequence[str], transition_index: int) -> Dict:
    features = [sentence_features(sentence) for sentence in sentences]
    left = feature_vector(features[:transition_index])
    right = feature_vector(features[transition_index:])
    observed = angle_degrees(left, right)

    ablations = {}
    for label, drop in [
        ("drop_constant_historical_axis", {5}),
        ("drop_hand_coded_fidelity_axis", {6}),
        ("drop_both_axes", {5, 6}),
    ]:
        l = [x for i, x in enumerate(left) if i not in drop]
        r = [x for i, x in enumerate(right) if i not in drop]
        ablations[label] = angle_degrees(l, r)

    rng = random.Random(20261213)
    indices = list(range(len(features)))
    right_size = len(sentences) - transition_index
    control_angles = []
    for _ in range(10_000):
        right_indices = set(rng.sample(indices, right_size))
        left_features = [features[i] for i in indices if i not in right_indices]
        right_features = [features[i] for i in indices if i in right_indices]
        control_angles.append(
            angle_degrees(
                feature_vector(left_features), feature_vector(right_features)
            )
        )
    control_angles.sort()
    n = len(control_angles)
    quantiles = {
        str(q): control_angles[int((n - 1) * q)]
        for q in (0, 0.01, 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99, 1)
    }
    greater_or_equal = sum(value >= observed for value in control_angles)
    bivector = cross_grade_bivector(left, right)
    top_bivectors = sorted(
        bivector.items(), key=lambda item: abs(item[1]), reverse=True
    )[:8]
    return {
        "feature_definition": (
            "Exact replication of the provided Phase I script's seven ratios, "
            "including its hard-coded constant historical axis and hand-picked "
            "garbled-substring list."
        ),
        "observed_split": {
            "left_sentences": transition_index,
            "right_sentences": len(sentences) - transition_index,
            "left_vector": left,
            "right_vector": right,
            "angle_degrees": observed,
            "top_bivector_coefficients": top_bivectors,
        },
        "axis_ablation_angles_degrees": ablations,
        "random_partition_control": {
            "seed": 20261213,
            "permutations": n,
            "preserved": (
                "the exact 70-sentence inventory and 54/16 group sizes; sentence "
                "order within each sampled group remains original"
            ),
            "angle_quantiles_degrees": quantiles,
            "observed_angle_at_or_above_count": greater_or_equal,
            "empirical_upper_tail_fraction": greater_or_equal / n,
            "interpretation_limit": (
                "This is a conditional descriptive control, not a confirmatory "
                "p-value: the boundary, feature sets, and hand-coded fidelity "
                "axis were chosen after inspecting the text, and sentences are "
                "not exchangeable under a literary narrative."
            ),
        },
        "geometric_limit": (
            "The bivector coefficients are consequences of the chosen feature "
            "coordinates and split. Rotor norm/grade invariance is generic "
            "Cl(7,0) algebra, not passage-specific evidence."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-corpus", required=True, type=Path)
    parser.add_argument("--normalized-corpus", required=True, type=Path)
    parser.add_argument("--primary-ocr", type=Path)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("HERMES_PHASE_II_RESULTS.json"),
    )
    args = parser.parse_args()

    for path in (args.raw_corpus, args.normalized_corpus):
        if not path.is_file():
            raise FileNotFoundError(path)

    forensic, passage, sentences = source_forensics(
        args.raw_corpus, args.normalized_corpus
    )
    primary, primary_source, primary_sha = primary_text(args.primary_ocr)
    transition_index = next(
        (index for index, sentence in enumerate(sentences) if TRANSITION in sentence),
        None,
    )
    if transition_index is None:
        raise ValueError("The declared narrative-transition sentence was not found")

    report = {
        "report_kind": "independent_phase_ii_validation",
        "hermes_executed": False,
        "source_forensics": forensic,
        "primary_text_witness": {
            "source": primary_source,
            "sha256_downloaded_ocr_bytes": primary_sha,
            "comparison": source_comparison(passage, primary),
        },
        "number_analysis": number_analysis(passage),
        "geometric_control": geometric_controls(sentences, transition_index),
        "conclusions": {
            "confirmed": [
                "The archived raw corpus contains two byte-identical command-plus-passage blocks.",
                "The 3-through-9 sequence is explicitly present in Doreal's digitized Tablet VII.",
                "The submitted seven unusual forms align positionally with seven spellings in the digitized Tablet VI invocation, with variants.",
                "The submitted wording is a modified/transcribed excerpt drawing on Tablets VI, VII, and VIII.",
            ],
            "not_confirmed": [
                "That the variants were specifically caused by automatic speech recognition; no audio or transcript provenance is available.",
                "That 1 and 2 are assigned to Unity/Duality in this text.",
                "That the reported Cl(7,0) angle or Spin(7) invariance is a hidden or text-specific physical invariant.",
                "That the digitized witness is the exact print edition used by the investigator.",
            ],
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {args.output}")
    print(
        "raw_sha256={raw} passage_sha256={passage} exact_duplicate={duplicate}".format(
            raw=forensic["raw"]["sha256"],
            passage=forensic["passage"]["sha256"],
            duplicate=forensic["blocks_byte_identical"],
        )
    )
    control = report["geometric_control"]
    print(
        "angle={:.6f} control_max={:.6f} controls_ge_angle={}".format(
            control["observed_split"]["angle_degrees"],
            control["random_partition_control"]["angle_quantiles_degrees"]["1"],
            control["random_partition_control"]["observed_angle_at_or_above_count"],
        )
    )


if __name__ == "__main__":
    main()
