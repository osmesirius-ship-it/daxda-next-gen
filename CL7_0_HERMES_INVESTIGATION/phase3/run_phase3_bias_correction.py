#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA HERMES — PHASE III: BOUNDARY-SELECTION-BIAS CORRECTION & INDEPENDENT REPRODUCTION
---------------------------------------------------------------------------------------
Strictly non-destructive continuation of Phase I and Phase II.
Resolves the Phase II post-selection / look-elsewhere bias by testing the observed
maximum Cl(7,0) angle across ALL 51 interior split points k in [10, 60] against
N = 1,000 deterministic permutations where EVERY null permutation is also allowed
to pick its own maximum angle across all k in [10, 60] (exact Westfall-Young /
max-statistic family-wise error correction).

Separates DAXDA's three distinct epistemological layers:
  Layer 1 — Deterministic Computation (exact reproducibility)
  Layer 2 — Evidentiary Evaluation (evidence-tier classification)
  Layer 3 — Discovery Validation (bias-corrected null-model survival)
"""

import hashlib
import json
import math
import random
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

PHASE1_DIR = Path(__file__).resolve().parent.parent
PHASE2_DIR = PHASE1_DIR / "phase2"
PHASE3_DIR = Path(__file__).resolve().parent
RAW_PATH = PHASE1_DIR / "source_corpus_raw.txt"
P3_JSON_PATH = PHASE3_DIR / "phase3_bias_correction_report.json"

sys.path.insert(0, str(PHASE1_DIR))
from run_cl7_0_hermes_investigation import (
    ALL_SYMBOLIC_TERMS,
    DARK_TERMS,
    GARBLED_SENTENCE_SUBSTRINGS,
    IMPERATIVE_MARKERS,
    LIGHT_TERMS,
    NUMBER_WORDS,
    split_sentences,
    tokenize as tokenize_799,
)

_RE_801 = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
ARCHAIC_WORDS = {"thou", "thee", "thy", "thine", "ye", "art", "shalt", "unto", "whence"}
FIRST_PERSON = {"i", "me", "my"}
NUMERAL_WORDS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}


def angle_deg(v1: List[float], v2: List[float]) -> float:
    n1 = math.sqrt(sum(x * x for x in v1))
    n2 = math.sqrt(sum(y * y for y in v2))
    if n1 < 1e-15 or n2 < 1e-15:
        return 0.0
    dot = sum(x * y for x, y in zip(v1, v2))
    cos_t = max(-1.0, min(1.0, dot / (n1 * n2)))
    return math.degrees(math.acos(cos_t))


def extract_sent_stats_B(s: str) -> Tuple[int, int, int, int, int, int, int]:
    """Per-sentence additive sufficient statistics for Encoding B (801-tokenizer)."""
    toks = [t.lower() for t in _RE_801.findall(s)]
    n = len(toks)
    arch = sum(1 for t in toks if t in ARCHAIC_WORDS)
    fp = sum(1 for t in toks if t in FIRST_PERSON)
    num = sum(1 for t in toks if t in NUMERAL_WORDS)
    lgt = sum(1 for t in toks if t in LIGHT_TERMS)
    drk = sum(1 for t in toks if t in DARK_TERMS)
    pnc = sum(1 for ch in s if ch in ".,;:?!-")
    return (n, arch, fp, num, lgt, drk, pnc)


def vec_B_from_sums(sums: Tuple[int, ...], n_sents: int) -> List[float]:
    n, arch, fp, num, lgt, drk, pnc = sums
    dn = max(1, n)
    ds = max(1, n_sents)
    return [
        min(1.0, (n / ds) / 30.0),
        arch / dn,
        fp / dn,
        num / dn,
        lgt / dn,
        drk / dn,
        pnc / dn,
    ]


def max_angle_B_over_k(stats_list: List[Tuple[int, ...]], k_min: int = 10, k_max: int = 60) -> Tuple[float, int]:
    """Exact maximum Cl(7,0) angle of Encoding B over all interior splits k in [k_min, k_max]."""
    m = len(stats_list)
    # Build prefix sums
    pref = [(0, 0, 0, 0, 0, 0, 0)]
    for st in stats_list:
        p = pref[-1]
        pref.append(tuple(p[i] + st[i] for i in range(7)))
    tot = pref[-1]

    best_ang = -1.0
    best_k = k_min
    for k in range(k_min, k_max + 1):
        s1 = pref[k]
        s2 = tuple(tot[i] - s1[i] for i in range(7))
        ang = angle_deg(vec_B_from_sums(s1, k), vec_B_from_sums(s2, m - k))
        if ang > best_ang:
            best_ang = ang
            best_k = k
    return best_ang, best_k


def extract_sent_stats_P1(s: str) -> Dict:
    toks = [t.lower() for t in tokenize_799(s)]
    return {
        "n_toks": len(toks),
        "tok_set": set(toks),
        "has_num": int(any(p in NUMBER_WORDS for t in toks for p in t.split("-"))),
        "has_syn": int(any(t in IMPERATIVE_MARKERS for t in toks)),
        "l_hits": sum(1 for t in toks if t in LIGHT_TERMS),
        "d_hits": sum(1 for t in toks if t in DARK_TERMS),
        "has_sym": int(any(t in ALL_SYMBOLIC_TERMS for t in toks)),
        "is_garb": int(any(sub in s for sub in GARBLED_SENTENCE_SUBSTRINGS)),
    }


def max_angle_P1_over_k(st_list: List[Dict], k_min: int = 10, k_max: int = 60) -> Tuple[float, int]:
    """Exact maximum Cl(7,0) angle of Phase I encoding over all interior splits k in [k_min, k_max]."""
    m = len(st_list)
    # Precompute prefix unique counts and suffix unique counts
    pref_uniq = [0] * (m + 1)
    seen = set()
    for i, st in enumerate(st_list):
        seen |= st["tok_set"]
        pref_uniq[i + 1] = len(seen)
    suff_uniq = [0] * (m + 1)
    seen = set()
    for i in range(m - 1, -1, -1):
        seen |= st_list[i]["tok_set"]
        suff_uniq[i] = len(seen)

    keys = ("n_toks", "has_num", "has_syn", "l_hits", "d_hits", "has_sym", "is_garb")
    pref = {key: [0] * (m + 1) for key in keys}
    for i, st in enumerate(st_list):
        for key in keys:
            pref[key][i + 1] = pref[key][i] + st[key]

    best_ang = -1.0
    best_k = k_min
    for k in range(k_min, k_max + 1):
        n1_s, n2_s = k, m - k
        t1 = max(1, pref["n_toks"][k])
        t2 = max(1, pref["n_toks"][m] - pref["n_toks"][k])
        l1, d1 = pref["l_hits"][k], pref["d_hits"][k]
        l2, d2 = pref["l_hits"][m] - l1, pref["d_hits"][m] - d1

        v1 = [
            pref_uniq[k] / t1,
            pref["has_num"][k] / n1_s,
            pref["has_syn"][k] / n1_s,
            (l1 / (l1 + d1)) if (l1 + d1) > 0 else 0.5,
            pref["has_sym"][k] / n1_s,
            1.0,
            (n1_s - pref["is_garb"][k]) / n1_s,
        ]
        v2 = [
            suff_uniq[k] / t2,
            (pref["has_num"][m] - pref["has_num"][k]) / n2_s,
            (pref["has_syn"][m] - pref["has_syn"][k]) / n2_s,
            (l2 / (l2 + d2)) if (l2 + d2) > 0 else 0.5,
            (pref["has_sym"][m] - pref["has_sym"][k]) / n2_s,
            1.0,
            (n2_s - (pref["is_garb"][m] - pref["is_garb"][k])) / n2_s,
        ]
        ang = angle_deg(v1, v2)
        if ang > best_ang:
            best_ang = ang
            best_k = k
    return best_ang, best_k


def summarize(obs: float, dist: List[float]) -> Dict:
    mean_d = sum(dist) / len(dist)
    std_d = math.sqrt(sum((x - mean_d) ** 2 for x in dist) / len(dist))
    p_emp = (1 + sum(1 for x in dist if x >= obs)) / (len(dist) + 1)
    z = (obs - mean_d) / std_d if std_d > 1e-12 else 0.0
    return {
        "observed": round(obs, 6),
        "null_max_mean": round(mean_d, 6),
        "null_max_std": round(std_d, 6),
        "null_max_95th_pct": round(sorted(dist)[int(0.95 * len(dist))], 6),
        "null_max_99th_pct": round(sorted(dist)[int(0.99 * len(dist))], 6),
        "z_score": round(z, 4),
        "corrected_max_stat_p": round(p_emp, 6),
        "survives_alpha_0_05": p_emp < 0.05,
        "survives_alpha_0_01": p_emp < 0.01,
    }


def main():
    raw_text = RAW_PATH.read_text(encoding="utf-8")
    s_idx = raw_text.index("Using these words and thou shalt be free.")
    e_idx = raw_text.index("able to send him back to his place.") + len("able to send him back to his place.")
    body = raw_text[s_idx:e_idx]
    body_sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
    sents = split_sentences(body)

    K_MIN, K_MAX = 10, 60
    N_SIM = 1000
    rng = random.Random(20261214)

    # Observed max-over-all-k in [10, 60]
    st_B = [extract_sent_stats_B(s) for s in sents]
    st_P1 = [extract_sent_stats_P1(s) for s in sents]

    obs_max_B, obs_k_B = max_angle_B_over_k(st_B, K_MIN, K_MAX)
    obs_max_P1, obs_k_P1 = max_angle_P1_over_k(st_P1, K_MIN, K_MAX)

    # Also compute exact observed angle at k=54 for both
    obs_k54_B, _ = max_angle_B_over_k(st_B, 54, 54)
    obs_k54_P1, _ = max_angle_P1_over_k(st_P1, 54, 54)

    # Exact max-over-k null distributions under BOTH sentence-order permutation AND word permutation
    sent_toks = [_RE_801.findall(s) for s in sents]
    sent_lens = [len(st) for st in sent_toks]
    all_words = [w for st in sent_toks for w in st]

    null_B_sent_max, null_B_word_max = [], []
    null_P1_sent_max, null_P1_word_max = [], []

    for _ in range(N_SIM):
        # 1. Sentence-order permutation (preserves exact sentences, searches all k in [10, 60])
        idx_perm = list(range(len(sents)))
        rng.shuffle(idx_perm)
        perm_B = [st_B[i] for i in idx_perm]
        perm_P1 = [st_P1[i] for i in idx_perm]
        mb_s, _ = max_angle_B_over_k(perm_B, K_MIN, K_MAX)
        mp_s, _ = max_angle_P1_over_k(perm_P1, K_MIN, K_MAX)
        null_B_sent_max.append(mb_s)
        null_P1_sent_max.append(mp_s)

        # 2. Word-level permutation preserving exact sentence lengths, searches all k in [10, 60]
        shuf = list(all_words)
        rng.shuffle(shuf)
        pos = 0
        w_sents = []
        for sl in sent_lens:
            w_sents.append(" ".join(shuf[pos:pos + sl]) + ".")
            pos += sl
        mb_w, _ = max_angle_B_over_k([extract_sent_stats_B(s) for s in w_sents], K_MIN, K_MAX)
        mp_w, _ = max_angle_P1_over_k([extract_sent_stats_P1(s) for s in w_sents], K_MIN, K_MAX)
        null_B_word_max.append(mb_w)
        null_P1_word_max.append(mp_w)

    res = {
        "meta": {
            "phase": "Phase III — Boundary-Selection-Bias Correction & Independent Reproduction",
            "body_sha256": body_sha,
            "body_bytes": len(body.encode("utf-8")),
            "sentence_count": len(sents),
            "interior_boundary_range": [K_MIN, K_MAX],
            "boundaries_searched_per_permutation": K_MAX - K_MIN + 1,
            "monte_carlo_n": N_SIM,
            "random_seed": 20261214,
            "hermes_registered_command_matches": 0,
        },
        "observed_peaks_over_k10_to_60": {
            "Encoding_B_SyntacticSemantic": {
                "global_peak_k": obs_k_B,
                "global_peak_angle_deg": round(obs_max_B, 6),
                "angle_at_k54_deg": round(obs_k54_B, 6),
                "peak_is_at_k54_boundary": (obs_k_B == 54),
            },
            "Phase1_Original": {
                "global_peak_k": obs_k_P1,
                "global_peak_angle_deg": round(obs_max_P1, 6),
                "angle_at_k54_deg": round(obs_k54_P1, 6),
                "peak_is_at_k54_boundary": (obs_k_P1 == 54),
            },
        },
        "boundary_selection_corrected_tests": {
            "Encoding_B_max_stat_vs_sent_perm": summarize(obs_max_B, null_B_sent_max),
            "Encoding_B_k54_vs_sent_perm_max_null": summarize(obs_k54_B, null_B_sent_max),
            "Encoding_B_max_stat_vs_word_perm": summarize(obs_max_B, null_B_word_max),
            "Phase1_max_stat_vs_sent_perm": summarize(obs_max_P1, null_P1_sent_max),
            "Phase1_k54_vs_sent_perm_max_null": summarize(obs_k54_P1, null_P1_sent_max),
            "Phase1_max_stat_vs_word_perm": summarize(obs_max_P1, null_P1_word_max),
        },
    }

    P3_JSON_PATH.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("OK — Phase III boundary-selection-bias correction complete.")
    print(f"Encoding B global peak over k=10..60: k={obs_k_B} ({obs_max_B:.4f} deg) | at k=54: {obs_k54_B:.4f} deg")
    print(f"  vs Sent-Perm Max-Stat Null: mean={res['boundary_selection_corrected_tests']['Encoding_B_max_stat_vs_sent_perm']['null_max_mean']:.2f} deg, 95th={res['boundary_selection_corrected_tests']['Encoding_B_max_stat_vs_sent_perm']['null_max_95th_pct']:.2f} deg, p={res['boundary_selection_corrected_tests']['Encoding_B_max_stat_vs_sent_perm']['corrected_max_stat_p']}")
    print(f"  vs Word-Perm Max-Stat Null: mean={res['boundary_selection_corrected_tests']['Encoding_B_max_stat_vs_word_perm']['null_max_mean']:.2f} deg, 95th={res['boundary_selection_corrected_tests']['Encoding_B_max_stat_vs_word_perm']['null_max_95th_pct']:.2f} deg, p={res['boundary_selection_corrected_tests']['Encoding_B_max_stat_vs_word_perm']['corrected_max_stat_p']}")
    print(f"Phase 1 global peak over k=10..60:    k={obs_k_P1} ({obs_max_P1:.4f} deg) | at k=54: {obs_k54_P1:.4f} deg")
    print(f"  vs Sent-Perm Max-Stat Null: mean={res['boundary_selection_corrected_tests']['Phase1_max_stat_vs_sent_perm']['null_max_mean']:.2f} deg, 95th={res['boundary_selection_corrected_tests']['Phase1_max_stat_vs_sent_perm']['null_max_95th_pct']:.2f} deg, p={res['boundary_selection_corrected_tests']['Phase1_max_stat_vs_sent_perm']['corrected_max_stat_p']}")
    print(f"  k=54 vs Sent-Perm Max Null: p={res['boundary_selection_corrected_tests']['Phase1_k54_vs_sent_perm_max_null']['corrected_max_stat_p']}")


if __name__ == "__main__":
    main()
