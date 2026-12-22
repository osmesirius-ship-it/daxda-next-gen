#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Verification test suite for CL16_4_NOVEL_MUSICAL_DISCOVERIES.
Verifies Cl(16,4) / Cl(7,0) / Dexter multi-engine governance, mathematical acoustics
invariants, falsified control rejection, WAV/MIDI file integrity, and SHA-256 provenance.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import wave

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parent
OUT_DIR = HERE / "outputs"
JSON_REPORT = OUT_DIR / "cl16_4_10_novel_musical_discoveries.json"
MD_REPORT = OUT_DIR / "CL16_4_10_NOVEL_MUSICAL_DISCOVERIES_REPORT.md"
HTML_STUDIO = OUT_DIR / "cl16_4_musical_discoveries_studio.html"


def _load_report() -> dict:
    assert JSON_REPORT.exists(), f"Missing JSON report: {JSON_REPORT}"
    return json.loads(JSON_REPORT.read_text(encoding="utf-8"))


def test_ten_novel_discoveries_and_sha256_receipt() -> None:
    report = _load_report()
    discoveries = report["novel_musical_discoveries"]
    assert len(discoveries) == 10
    ids = [d["hypothesis_id"] for d in discoveries]
    assert ids == [f"MUS-NOV-{i:02d}" for i in range(1, 11)]

    # Verify canonical SHA-256 receipt
    saved_receipt = report["sha256_receipt"]
    payload_copy = {k: v for k, v in report.items() if k != "sha256_receipt"}
    raw = json.dumps(payload_copy, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    expected = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    assert saved_receipt == expected


def test_cl16_4_and_dexter_governance_verdicts() -> None:
    report = _load_report()
    for d in report["novel_musical_discoveries"]:
        assert d["cl16_4_metrics"]["quadratic_norm_Q"] >= 12.0, d["hypothesis_id"]
        assert d["cl16_4_config"]["hypervalidator_passed"] is True, d["hypothesis_id"]
        assert d["cl16_4_config"]["lyapunov_stability_score"] == 0.2, d["hypothesis_id"]
        assert d["dexter_886_ops"]["AOG_1_authority_output_gate"] == "PASS", d["hypothesis_id"]

    controls = report["falsified_controls"]
    assert len(controls) == 3
    for c in controls:
        assert c["cl16_4_metrics"]["quadratic_norm_Q"] <= 0.0, c["hypothesis_id"]
        assert c["dexter_886_ops"]["AOG_1_authority_output_gate"] == "BLOCK", c["hypothesis_id"]


def test_first_principles_mathematical_acoustics_invariants() -> None:
    report = _load_report()
    by_id = {d["hypothesis_id"]: d["first_principles_metrics"] for d in report["novel_musical_discoveries"]}

    # 1. Phi quasicrystal roughness reduction > 10%
    assert by_id["MUS-NOV-01"]["roughness_reduction_pct"] > 10.0
    # 2. 13-limit otonal/utonal mirror geometric center drift == 0
    assert by_id["MUS-NOV-02"]["geometric_center_drift_cents"] < 1e-6
    # 3. Bessel membrane roughness reduction > 10%
    assert by_id["MUS-NOV-03"]["roughness_reduction_pct"] > 10.0
    # 4. Septimal-pental comma cancellation exact 0.000 cents drift over 3 cycles
    assert by_id["MUS-NOV-04"]["measured_3_cycle_drift_cents"] < 1e-9
    # 5. Euler-Bernoulli free bar 2nd mode ratio ≈ 2.75654 and roughness reduction > 10%
    assert abs(by_id["MUS-NOV-05"]["equivalence_frame_ratio"] - 2.756536) < 1e-4
    assert by_id["MUS-NOV-05"]["roughness_reduction_pct"] > 10.0
    # 6. Polyrhythmic-harmonic dilation variance == 0
    assert by_id["MUS-NOV-06"]["isomorphism_ratio_variance"] < 1e-12
    # 7. Ghost-tonic missing-fundamental suppression < -60 dB and autocorrelation > 0.75
    assert by_id["MUS-NOV-07"]["fundamental_suppression_db"] < -60.0
    assert by_id["MUS-NOV-07"]["autocorrelation_at_1_over_f0"] > 0.75
    # 8. Tartini distortion errors == 0 cents
    assert by_id["MUS-NOV-08"]["tartini_lattice_quadratic_error_cents"] < 1e-7
    assert by_id["MUS-NOV-08"]["tartini_lattice_cubic_error_cents"] < 1e-7
    # 9. 31-EDO strict 2-step-size MOS & < 3.5 cents RMS 7-limit error (vs >15 cents in 12-TET)
    assert by_id["MUS-NOV-09"]["is_strict_mos_two_step_sizes"] is True
    assert by_id["MUS-NOV-09"]["rms_7limit_error_31edo_cents"] < 3.5
    assert by_id["MUS-NOV-09"]["rms_7limit_error_12tet_cents"] > 15.0
    # 10. Shepard-Risset T^2 torus boundary closure error < 1e-4
    assert by_id["MUS-NOV-10"]["torus_boundary_closure_error"] < 1e-4


def test_synthesized_wav_midi_and_studio_artifacts() -> None:
    report = _load_report()
    assert MD_REPORT.exists()
    assert HTML_STUDIO.exists()

    for d in report["novel_musical_discoveries"]:
        wav_path = WORKSPACE_ROOT / d["audio_wav"]
        mid_path = WORKSPACE_ROOT / d["midi_file"]
        assert wav_path.exists(), f"Missing WAV: {wav_path}"
        assert mid_path.exists(), f"Missing MIDI: {mid_path}"

        with wave.open(str(wav_path), "rb") as wf:
            assert wf.getnchannels() == 1
            assert wf.getsampwidth() == 2
            assert wf.getframerate() == 44100
            assert wf.getnframes() > 44100 * 10  # Each etude > 10 seconds

        mid_bytes = mid_path.read_bytes()
        assert mid_bytes[:4] == b"MThd"
        assert b"MTrk" in mid_bytes
        assert len(mid_bytes) > 100
