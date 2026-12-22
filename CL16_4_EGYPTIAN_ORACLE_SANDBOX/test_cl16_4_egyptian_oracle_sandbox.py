#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
PyTest Verification Suite for DAXDA Multi-Engine Analysis & Verbatim Sandbox:
The Egyptian Oracle Project: Ancient Ceremony in Augmented Reality
(Edited by Robyn Gillam and Jeffrey Jacobson, Bloomsbury Egyptology, 2015/2017;
PublicVR / NEH Digital Humanities Start-Up Grant #HD-51209-10, OraclePublicSource-v1.4)
"""

from __future__ import annotations

import copy
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from egyptian_oracle_verbatim_sandbox import (
    UnityV14OracleEngine,
    run_verbatim_egyptian_oracle_sandbox,
    sha256_canonical,
)
from run_cl16_4_egyptian_oracle_analysis import run_egyptian_oracle_daxda_campaign
from verbatim_corpus_and_data import (
    ALTERNATE_ESNA_SCENES,
    BOOK_METADATA,
    PRIMARY_CEREMONY_SCENES,
    RAW_QUESTIONNAIRE_ROWS_151,
    VERBATIM_ROLE_CARDS,
)


def test_verbatim_sources_and_corpus_completeness() -> None:
    src_dir = HERE / "verbatim_sources"
    required_files = [
        "README.TXT",
        "StoryBoard-13.doc",
        "StoryBoard-13.txt",
        "Cards-9.doc",
        "OracleSourceGuide-v3.pdf",
        "AnimControl.cs",
        "BoatControl.cs",
        "cameraControllerAnimated.cs",
        "MoveAroundScript.cs",
        "MoveAroundScript_Boat.cs",
        "micInputScript.cs",
        "CameraFade.cs",
    ]
    for fname in required_files:
        p = src_dir / fname
        assert p.is_file() and p.stat().st_size > 0, f"Missing archived PublicVR source file: {fname}"

    assert BOOK_METADATA["title"] == "The Egyptian Oracle Project: Ancient Ceremony in Augmented Reality"
    assert len(VERBATIM_ROLE_CARDS) == 6
    assert sum(c["card_count"] for c in VERBATIM_ROLE_CARDS) == 15
    assert len(PRIMARY_CEREMONY_SCENES) == 7
    assert len(ALTERNATE_ESNA_SCENES) == 5
    assert len(RAW_QUESTIONNAIRE_ROWS_151) == 151


def test_isolated_prover_verifier_sandbox_all_14_invariants() -> None:
    res = run_verbatim_egyptian_oracle_sandbox()
    assert res["sandbox_architecture"] == "DAXDA_PROVER_VERIFIER_SPAWN_ISOLATED"
    assert res["runner_trace"]["runner_process_isolated"] is True
    ver = res["independent_verification"]
    assert ver["verifier_isolated"] is True
    assert ver["total_invariants_checked"] == 14
    assert ver["invariants_passed"] == 14, f"Failed checks: {[c for c in ver['checks'] if not c['passed']]}"
    assert ver["all_passed"] is True


def test_anim_control_sanctuary_head_spin_bug_and_arm_fix() -> None:
    eng = UnityV14OracleEngine()
    eng.press_function_key("F10")
    f4 = eng.press_function_key("F4")
    assert f4["sanctuary_doors_open"] is True
    assert f4["in_sanctuary"] == "yes"

    # Before moving arms, 8-tap FIR buffer + incremental LateUpdate Rotate spins > 360 deg in 18 frames (0.30s)
    spin = eng.step_priest_anim_control(
        button=None, trigger=0.0, left_lr=0.5, left_ud=0.0, right_lr=0.0, right_ud=0.0, frames=18
    )
    assert spin["arm_has_moved_since_emergence"] is False
    assert abs(spin["head_yaw_deg"] - 435.0) < 1e-6

    # Moving arms activates sampleAnims() pose reset and stabilizes yaw to +30.0 deg
    fixed = eng.step_priest_anim_control(
        button="Right Bumper", trigger=0.55, left_lr=0.5, left_ud=-0.2, right_lr=0.0, right_ud=-0.65, frames=24
    )
    assert fixed["arm_has_moved_since_emergence"] is True
    assert abs(fixed["head_yaw_deg"] - 30.0) < 1e-6
    assert fixed["total_layer_weight"] <= 1.0001


def test_boat_control_context_switch_and_non_profanation_backward_walk() -> None:
    eng = UnityV14OracleEngine()
    f4 = eng.press_function_key("F4")
    assert f4["priest_facing_boat_dot"] > 0.85
    r_sanc = eng.step_boat_dpad(left_right=+1.0, up_down=0.0)
    assert r_sanc["triggered_boat_clip"] == "Selection_Right_copy_copy"

    f5 = eng.press_function_key("F5")
    assert f5["in_sanctuary"] == "no"
    assert f5["priest_facing_boat_dot"] > 0.85
    r_court = eng.step_boat_dpad(left_right=+1.0, up_down=0.0)
    assert r_court["triggered_boat_clip"] == "SelectionCourtyard_Right"

    f6 = eng.press_function_key("F6")
    assert f6["priest_facing_boat_dot"] > 0.85
    f7 = eng.press_function_key("F7")
    assert f7["screen_fade_alpha"] == 1.0


def test_osc_port_31841_lipsync_ratios_and_cutoff_clamping() -> None:
    eng = UnityV14OracleEngine()
    osc = eng.compute_osc_lipsync(raw_mic_amplitude=1.42, factor=0.04)
    assert osc["udp_endpoint"] == "127.0.0.1:31841"
    assert osc["clamped_mic_in"] == 1.0
    assert abs(osc["lowerLip_dx"] - 0.04) < 1e-9
    assert abs(osc["lowerLipLeft_dx"] - 0.01) < 1e-9
    assert abs(osc["lowerLipRight_dx"] - 0.01) < 1e-9
    assert abs(osc["upperLip_dx"] - (-0.02)) < 1e-9
    assert abs(osc["upperLipLeft_dx"] - (-0.005)) < 1e-9
    assert abs(osc["upperLipRight_dx"] - (-0.005)) < 1e-9


def test_n151_raw_questionnaire_statistical_replication() -> None:
    res = run_verbatim_egyptian_oracle_sandbox()
    emp = res["runner_trace"]["empirical_questionnaire_replication"]
    assert emp["total_digitized_rows"] == 151
    assert emp["venue_counts"] == {"iED": 36, "PST": 26, "ET": 12, "WD": 77}
    assert emp["gender_counts"] == {"M": 81, "F": 63, "unreported": 7}
    assert emp["correlation_enjoy_vs_learn_all"]["n"] == 150
    assert 0.44 <= emp["correlation_enjoy_vs_learn_all"]["r"] <= 0.46
    assert emp["correlation_enjoy_vs_learn_all"]["p_two_tailed"] < 1e-6
    assert 0.37 <= emp["correlation_enjoy_vs_learn_first3"]["r"] <= 0.39
    assert 0.53 <= emp["correlation_enjoy_vs_learn_wd_school"]["r"] <= 0.55
    assert emp["welch_t_wd_vs_others_learning"]["p_two_tailed"] < 0.05
    assert 0.08 <= emp["welch_t_female_vs_male_enjoyment"]["p_two_tailed"] <= 0.10


def test_daxda_multi_engine_campaign_and_deterministic_reproducibility() -> None:
    r1 = run_egyptian_oracle_daxda_campaign()
    r2 = run_egyptian_oracle_daxda_campaign()

    assert r1["summary"]["sandbox_invariants_passed"] == 14
    assert r1["summary"]["subsystems_passed"] == 10
    assert r1["summary"]["controls_blocked"] == 3

    for sub in r1["evaluated_subsystems"]:
        assert sub["cl16_4_metrics"]["quadratic_norm_Q"] >= 10.0
        assert sub["cl16_4_config"]["hypervalidator_passed"] is True
        assert sub["cl70_v13_metrics"]["status"] == "PASS"
        assert sub["dexter_886_ops"]["AOG_1_authority_output_gate"] == "PASS"

    for ctrl in r1["falsified_controls"]:
        assert ctrl["cl16_4_metrics"]["quadratic_norm_Q"] <= 0.0
        assert ctrl["dexter_886_ops"]["AOG_1_authority_output_gate"] == "BLOCK"

    # Canonical payload determinism excluding wall-clock timestamp & elapsed runtime
    c1 = copy.deepcopy(r1)
    c2 = copy.deepcopy(r2)
    for c in (c1, c2):
        c.pop("generated_utc", None)
        c.pop("elapsed_sec", None)
        c.pop("sha256_receipt", None)
        for s in c["evaluated_subsystems"] + c["falsified_controls"]:
            binding = s["dexter_886_ops"].pop("nicole_gate_binding", "")
            assert "verdict='PASS'" in binding and "publication_permitted=True" in binding
            s["v14_886_op_receipt"].pop("timestamp_utc", None)
            s["v14_886_op_receipt"].pop("receipt_id", None)
    assert sha256_canonical(c1) == sha256_canonical(c2)

    out_dir = HERE / "outputs"
    html_path = out_dir / "egyptian_oracle_ar_sandbox.html"
    json_path = out_dir / "cl16_4_egyptian_oracle_report.json"
    md_path = out_dir / "CL16_4_EGYPTIAN_ORACLE_REPORT.md"
    assert html_path.is_file() and html_path.stat().st_size > 25000
    assert json_path.is_file() and len(json.loads(json_path.read_text(encoding="utf-8"))["evaluated_subsystems"]) == 10
    assert md_path.is_file() and "14 / 14 PASS" in md_path.read_text(encoding="utf-8")
