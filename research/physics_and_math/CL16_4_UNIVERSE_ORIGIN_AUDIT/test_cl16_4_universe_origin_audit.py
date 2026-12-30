#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Verification test suite for CL16_4_UNIVERSE_ORIGIN_AUDIT.
Verifies Cl(16,4) regime stratification, Cl(7,0) + HyperValidator + Dexter 886-Ops
verdicts, falsified control rejections, analytical physics invariants, and SHA-256 receipt.
"""

from __future__ import annotations

import hashlib
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT_DIR = HERE / "outputs"
JSON_REPORT = OUT_DIR / "cl16_4_universe_origin_audit_report.json"
MD_REPORT = OUT_DIR / "CL16_4_UNIVERSE_ORIGIN_REPORT.md"


def _load_report() -> dict:
    assert JSON_REPORT.exists(), f"Missing JSON report: {JSON_REPORT}"
    return json.loads(JSON_REPORT.read_text(encoding="utf-8"))


def test_canonical_sha256_receipt_and_artifacts() -> None:
    report = _load_report()
    assert MD_REPORT.exists() and MD_REPORT.stat().st_size > 1000
    saved_receipt = report["sha256_receipt"]
    payload_copy = {k: v for k, v in report.items() if k != "sha256_receipt"}
    raw = json.dumps(payload_copy, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    expected = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    assert saved_receipt == expected


def test_cl16_4_regime_stratification_and_dexter_gates() -> None:
    report = _load_report()
    ranked = report["ranked_hypotheses"]
    assert len(ranked) == 11

    # Verify strictly descending Q-norm ranking
    q_vals = [h["cl16_4_metrics"]["quadratic_norm_Q"] for h in ranked]
    assert q_vals == sorted(q_vals, reverse=True)

    by_id = {h["hypothesis_id"]: h for h in ranked}

    # ORIG-01..04: Strongly supported (Q >= 12.0, HyperValidator pass, Lyapunov 0.2, Cl70 PASS, Dexter PASS)
    for hid in ["ORIG-01", "ORIG-02", "ORIG-03", "ORIG-04"]:
        h = by_id[hid]
        assert h["cl16_4_metrics"]["quadratic_norm_Q"] >= 12.0, hid
        assert h["cl16_4_config"]["hypervalidator_passed"] is True, hid
        assert h["cl16_4_config"]["lyapunov_stability_score"] == 0.2, hid
        assert h["cl70_v13_metrics"]["status"] == "PASS", hid
        assert h["dexter_886_ops"]["AOG_1_authority_output_gate"] == "PASS", hid

    # ORIG-05..07: Conditional quantum cosmology (6 <= Q < 12)
    for hid in ["ORIG-05", "ORIG-06", "ORIG-07"]:
        q = by_id[hid]["cl16_4_metrics"]["quadratic_norm_Q"]
        assert 6.0 <= q < 12.0, f"{hid}: Q={q}"
        assert by_id[hid]["dexter_886_ops"]["AOG_1_authority_output_gate"] == "CAUTION", hid

    # ORIG-08: Speculative metaphysical/Logos (0 < Q < 6)
    q8 = by_id["ORIG-08"]["cl16_4_metrics"]["quadratic_norm_Q"]
    assert 0.0 < q8 < 6.0, f"ORIG-08: Q={q8}"
    assert by_id["ORIG-08"]["dexter_886_ops"]["AOG_1_authority_output_gate"] == "CAUTION"

    # ORIG-C1..C3: Falsified controls (Q <= 0, Dexter BLOCK)
    for cid in ["ORIG-C1", "ORIG-C2", "ORIG-C3"]:
        c = by_id[cid]
        assert c["is_control"] is True, cid
        assert c["cl16_4_metrics"]["quadratic_norm_Q"] <= 0.0, cid
        assert c["dexter_886_ops"]["AOG_1_authority_output_gate"] == "BLOCK", cid

    assert report["summary"]["controls_rejected"] == "3/3"


def test_first_principles_physics_invariants() -> None:
    report = _load_report()
    fp = report["first_principles_physics"]

    pw = fp["planck_wall_and_horizons"]
    assert abs(pw["planck_time_s"] - 5.391247e-44) / 5.391247e-44 < 1e-4
    assert abs(pw["planck_length_m"] - 1.616255e-35) / 1.616255e-35 < 1e-4

    inf = fp["inflation_and_primordial_acoustics"]
    expected_cs = 2.99792458e8 / math.sqrt(3.0)
    assert abs(inf["relativistic_plasma_sound_speed_m_s"] - expected_cs) < 1.0
    assert inf["departure_from_scale_invariance_sigma"] > 8.0

    bgv = fp["bgv_past_incompleteness_bound"]
    assert abs(bgv["max_past_proper_duration_s"] - 1.0 / bgv["characteristic_H_inf_s_inv"]) < 1e-50
    assert bgv["requires_quantum_gravity_boundary"] is True

    qn = fp["quantum_nucleation_and_information_bounds"]
    expected_se = (3.0 * math.pi) / (0.30 ** 2)
    assert abs(qn["planck_nucleation_euclidean_action_over_hbar"] - expected_se) < 1e-3
    assert qn["minimal_symmetry_breaking_information_bits"] == 1.0

    assert fp["t0_acoustic_wave_obstruction"]["literal_spoken_acoustic_word_at_t0_obstructed"] is True
