#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Verification test suite for CL16_4_COSMIC_SOUNDS_AI_MUSIC.
Verifies exact 5-minute (300.0 s) stereo 44.1 kHz 16-bit WAV audio specs,
signal quality (headroom, RMS, zero DC drift, stereo decorrelation, 5-min dynamics,
fade-in/out), MIDI integrity, Cl(16,4)/Cl(7,0)/GeometricWaveformBridge/Dexter
verdicts, falsified control rejection, prompt packs, and SHA-256 receipts.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parent
OUT_DIR = HERE / "outputs"
MANIFEST_JSON = OUT_DIR / "cl16_4_5_cosmic_sounds_manifest.json"
REPORT_MD = OUT_DIR / "CL16_4_5_NOVEL_COSMIC_SOUNDS_REPORT.md"
PROMPTS_MD = OUT_DIR / "AI_MUSIC_GENERATION_PROMPT_PACK.md"
PROMPTS_JSON = OUT_DIR / "ai_music_generation_prompts.json"
STUDIO_HTML = OUT_DIR / "cl16_4_cosmic_sounds_studio.html"


def _load_manifest() -> dict:
    assert MANIFEST_JSON.exists(), f"Missing manifest JSON: {MANIFEST_JSON}"
    return json.loads(MANIFEST_JSON.read_text(encoding="utf-8"))


def _sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            blk = fh.read(1024 * 1024)
            if not blk:
                break
            h.update(blk)
    return h.hexdigest()


def test_manifest_and_canonical_sha256_receipt() -> None:
    manifest = _load_manifest()
    tracks = manifest["cosmic_sounds"]
    assert len(tracks) == 5
    assert [t["id"] for t in tracks] == [f"COS-NOV-{i:02d}" for i in range(1, 6)]
    assert manifest["summary"]["cosmic_sounds_passed"] == 5
    assert manifest["summary"]["falsified_controls_rejected"] == 2
    assert abs(manifest["summary"]["total_duration_sec"] - 1500.0) < 1e-3

    saved_receipt = manifest["sha256_receipt"]
    payload_copy = {k: v for k, v in manifest.items() if k != "sha256_receipt"}
    raw = json.dumps(payload_copy, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    expected = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    assert saved_receipt == expected


def test_cl_engines_and_falsified_controls() -> None:
    manifest = _load_manifest()
    for t in manifest["cosmic_sounds"]:
        tid = t["id"]
        assert t["cl16_4_metrics"]["quadratic_norm_Q"] >= 12.0, tid
        assert t["cl16_4_config"]["hypervalidator_passed"] is True, tid
        assert t["cl16_4_config"]["lyapunov_stability_score"] == 0.2, tid
        assert t["cl70_v13_metrics"]["status"] == "PASS", tid
        assert t["waveform_bridge"]["blade_channels"]["e15_adversarial"] < 0.15, tid
        assert t["waveform_bridge"]["adversarial_anomaly"] is False, tid
        assert t["dexter_886_ops"]["AOG_1_authority_output_gate"] == "PASS", tid

        # Verify Cl(16,4) rotor trajectories actually ran across 601 keyframes with unit norm
        rotor = t["rotor_summary"]
        assert rotor["keyframes"] == 601, tid
        for sub_name, sub_stats in rotor["subspaces"].items():
            assert sub_stats["max_unit_norm_error"] < 1e-9, f"{tid}:{sub_name}"

    controls = manifest["falsified_controls"]
    assert len(controls) == 2
    for c in controls:
        assert c["cl16_4_metrics"]["quadratic_norm_Q"] <= 0.0, c["id"]
        assert c["dexter_886_ops"]["AOG_1_authority_output_gate"] == "BLOCK", c["id"]


def test_five_minute_stereo_wav_specs_quality_and_checksums() -> None:
    manifest = _load_manifest()
    for t in manifest["cosmic_sounds"]:
        tid = t["id"]
        wav_path = WORKSPACE_ROOT / t["audio_wav"]
        assert wav_path.exists(), f"Missing WAV: {wav_path}"
        assert _sha256_file(wav_path) == t["audio_wav_sha256"], tid

        with wave.open(str(wav_path), "rb") as wf:
            assert wf.getnchannels() == 2, tid
            assert wf.getsampwidth() == 2, tid
            assert wf.getframerate() == 44100, tid
            n_frames = wf.getnframes()
            assert n_frames == 44100 * 300, f"{tid}: got {n_frames} frames"

            # Verify clean fade-in & fade-out on actual PCM samples at boundaries
            wf.setpos(0)
            head = np.frombuffer(wf.readframes(4410), dtype="<i2").reshape(-1, 2).astype(np.float64) / 32767.0
            wf.setpos(n_frames - 4410)
            tail = np.frombuffer(wf.readframes(4410), dtype="<i2").reshape(-1, 2).astype(np.float64) / 32767.0
            assert np.max(np.abs(head[:64])) < 0.01, f"{tid}: abrupt start"
            assert np.max(np.abs(tail[-64:])) < 0.01, f"{tid}: abrupt end"

        tel = t["telemetry"]
        assert 0.70 <= tel["peak_linear"] <= 0.91, f"{tid}: peak_linear={tel['peak_linear']}"
        assert -28.0 <= tel["rms_dbfs"] <= -8.0, f"{tid}: rms_dbfs={tel['rms_dbfs']}"
        assert tel["max_dc_offset"] < 1e-4, f"{tid}: dc={tel['max_dc_offset']}"
        assert tel["stereo_decorrelation"] > 0.05, f"{tid}: stereo_decorr={tel['stereo_decorrelation']}"
        assert tel["macro_dynamic_span_db"] >= 0.8, f"{tid}: static macro span={tel['macro_dynamic_span_db']}"


def test_midi_prompt_packs_report_and_studio_artifacts() -> None:
    manifest = _load_manifest()
    assert REPORT_MD.exists() and REPORT_MD.stat().st_size > 1000
    assert PROMPTS_MD.exists() and PROMPTS_MD.stat().st_size > 1000
    assert PROMPTS_JSON.exists()
    assert STUDIO_HTML.exists() and STUDIO_HTML.stat().st_size > 2000

    prompts_data = json.loads(PROMPTS_JSON.read_text(encoding="utf-8"))
    assert len(prompts_data["prompts"]) == 5

    for t in manifest["cosmic_sounds"]:
        tid = t["id"]
        mid_path = WORKSPACE_ROOT / t["midi_file"]
        assert mid_path.exists(), f"Missing MIDI: {mid_path}"
        assert _sha256_file(mid_path) == t["midi_file_sha256"], tid
        mid_bytes = mid_path.read_bytes()
        assert mid_bytes[:4] == b"MThd", tid
        assert b"MTrk" in mid_bytes, tid
        assert b"\xFF\x51\x03" in mid_bytes, f"{tid}: missing MIDI tempo meta-event"
        assert len(mid_bytes) > 500, tid
