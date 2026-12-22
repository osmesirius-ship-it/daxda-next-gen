#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Playable Audio & MIDI Etude Generator — DISC-MUSI-ae819b82
==========================================================
Discovery: 7-Limit Just Intonation Lattice + Self-Similar Fractal Meter
Outputs:
  - etude_7limit_fractal.wav     (30s playable 7-limit JI fractal-meter etude)
  - control_12tet_straight.wav   (30s matched 12-TET straight-meter control)
  - etude_7limit_fractal.mid     (Standard Type-0 MIDI with pitch-bend JI tuning)
Zero external dependencies (Python 3 stdlib only).
"""

from __future__ import annotations

import math
import os
import struct
import wave
from typing import List, Tuple

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLE_RATE = 44100
BASE_FREQ = 220.0  # A3 = 220 Hz

# 7-limit Just Intonation lattice ratios (1/1, 9/8, 7/6, 5/4, 4/3, 7/5, 3/2, 7/4, 2/1)
JI_7LIMIT_RATIOS = [
    1.0,
    9.0 / 8.0,
    7.0 / 6.0,
    5.0 / 4.0,
    4.0 / 3.0,
    7.0 / 5.0,
    3.0 / 2.0,
    7.0 / 4.0,
    2.0,
]

# Matched 12-TET semitone approximations for control comparison
TET12_SEMITONES = [0, 2, 3, 4, 5, 6, 7, 10, 12]

# Self-similar fractal rhythmic motif (3:2:2 macro & micro proportion)
FRACTAL_WEIGHTS = [3, 2, 2]


def build_fractal_durations(total_sec: float, levels: int = 2) -> List[float]:
    """Subdivides total_sec recursively using the 3:2:2 self-similar ratio."""
    durs = [total_sec]
    for _ in range(levels):
        nxt = []
        w_sum = sum(FRACTAL_WEIGHTS)
        for d in durs:
            for w in FRACTAL_WEIGHTS:
                nxt.append(d * (w / w_sum))
        durs = nxt
    return durs


def synth_note(freq: float, dur_sec: float, amp: float = 0.28) -> List[float]:
    """Warm additive synthesis (fundamental + soft odd/even harmonics + smooth ADSR)."""
    n_samples = int(SAMPLE_RATE * dur_sec)
    samples = []
    attack = max(1, int(0.03 * SAMPLE_RATE))
    release = max(1, int(min(0.18, dur_sec * 0.45) * SAMPLE_RATE))
    for i in range(n_samples):
        t = i / SAMPLE_RATE
        # Envelope
        if i < attack:
            env = i / attack
        elif i > n_samples - release:
            env = max(0.0, (n_samples - i) / release)
        else:
            env = 1.0 - 0.25 * ((i - attack) / max(1, n_samples - attack - release))
        # Soft plucked/bowed timbre
        val = (
            1.00 * math.sin(2.0 * math.pi * freq * t)
            + 0.35 * math.sin(2.0 * math.pi * 2.0 * freq * t) * math.exp(-2.2 * t)
            + 0.18 * math.sin(2.0 * math.pi * 3.0 * freq * t) * math.exp(-3.5 * t)
            + 0.08 * math.sin(2.0 * math.pi * 5.0 * freq * t) * math.exp(-5.0 * t)
        )
        samples.append(amp * env * val)
    return samples


def write_wav(path: str, mono_samples: List[float]) -> None:
    peak = max((abs(s) for s in mono_samples), default=1.0)
    scale = 0.88 / max(peak, 1e-6)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for s in mono_samples:
            iv = int(max(-32767, min(32767, s * scale * 32767)))
            frames.extend(struct.pack("<h", iv))
        wf.writeframes(bytes(frames))


def encode_varlen(val: int) -> bytes:
    out = [val & 0x7F]
    val >>= 7
    while val:
        out.append((val & 0x7F) | 0x80)
        val >>= 7
    return bytes(reversed(out))


def write_midi_ji(path: str, events: List[Tuple[float, float]]) -> None:
    """Writes a standard Type-0 MIDI file (A3=57) with pitch-bend cents for 7-limit JI."""
    tpq = 480
    tempo_us = 500000  # 120 BPM (0.5s per quarter)
    track = bytearray()
    # Tempo meta event
    track.extend(b"\x00\xFF\x51\x03" + tempo_us.to_bytes(3, "big"))
    # Program change: acoustic grand / warm pad (program 89 = Warm Pad)
    track.extend(b"\x00\xC0\x59")

    for freq, dur_sec in events:
        midi_float = 69.0 + 12.0 * math.log2(freq / 440.0)
        midi_note = int(round(midi_float))
        cents_off = (midi_float - midi_note) * 100.0
        # Standard +/- 200 cents pitch bend range -> 0..16383 centered at 8192
        bend = int(max(0, min(16383, round(8192 + (cents_off / 200.0) * 8192))))
        lsb = bend & 0x7F
        msb = (bend >> 7) & 0x7F
        ticks = max(1, int(round((dur_sec / 0.5) * tpq)))
        # Pitch bend + Note On
        track.extend(b"\x00\xE0" + bytes([lsb, msb]))
        track.extend(b"\x00\x90" + bytes([midi_note, 96]))
        # Note Off after ticks
        track.extend(encode_varlen(ticks) + b"\x80" + bytes([midi_note, 0]))

    track.extend(b"\x00\xFF\x2F\x00")
    header = b"MThd" + struct.pack(">IHHH", 6, 0, 1, tpq)
    trk_chunk = b"MTrk" + struct.pack(">I", len(track)) + bytes(track)
    with open(path, "wb") as f:
        f.write(header + trk_chunk)


def render_etudes() -> None:
    # 30-second piece split into 3 macro-phrases (3:2:2 ratio) each subdivided 3:2:2 -> 27 events
    fractal_durs = build_fractal_durations(30.0, levels=3)  # 27 notes
    # Melodic contour moving through 7-limit harmonic consonance & septimal color (7/6, 7/5, 7/4)
    contour = [
        0, 6, 3, 7, 6, 4, 2, 3, 0,
        6, 7, 8, 5, 6, 3, 1, 2, 0,
        0, 3, 5, 7, 6, 4, 3, 1, 0,
    ]
    drone_indices = [0, 0, 6, 0, 4, 0, 6, 0, 0]

    # 1. 7-Limit Just Intonation + Fractal Meter
    ji_mix: List[float] = []
    midi_events: List[Tuple[float, float]] = []
    for idx, dur in enumerate(fractal_durs):
        r_mel = JI_7LIMIT_RATIOS[contour[idx % len(contour)]]
        r_bas = JI_7LIMIT_RATIOS[drone_indices[(idx // 3) % len(drone_indices)]] * 0.5
        mel_freq = BASE_FREQ * r_mel
        bas_freq = BASE_FREQ * r_bas
        mel_sig = synth_note(mel_freq, dur, amp=0.30)
        bas_sig = synth_note(bas_freq, dur, amp=0.22)
        ji_mix.extend(a + b for a, b in zip(mel_sig, bas_sig))
        midi_events.append((mel_freq, dur))

    # 2. Matched 12-TET Straight-Meter Control (same 27 notes, equal duration 30/27 s)
    ctrl_dur = 30.0 / len(fractal_durs)
    ctrl_mix: List[float] = []
    for idx in range(len(fractal_durs)):
        s_mel = TET12_SEMITONES[contour[idx % len(contour)]]
        s_bas = TET12_SEMITONES[drone_indices[(idx // 3) % len(drone_indices)]] - 12
        mel_freq = BASE_FREQ * (2.0 ** (s_mel / 12.0))
        bas_freq = BASE_FREQ * (2.0 ** (s_bas / 12.0))
        mel_sig = synth_note(mel_freq, ctrl_dur, amp=0.30)
        bas_sig = synth_note(bas_freq, ctrl_dur, amp=0.22)
        ctrl_mix.extend(a + b for a, b in zip(mel_sig, bas_sig))

    wav_ji = os.path.join(OUT_DIR, "etude_7limit_fractal.wav")
    wav_ctrl = os.path.join(OUT_DIR, "control_12tet_straight.wav")
    mid_ji = os.path.join(OUT_DIR, "etude_7limit_fractal.mid")

    write_wav(wav_ji, ji_mix)
    write_wav(wav_ctrl, ctrl_mix)
    write_midi_ji(mid_ji, midi_events)
    print(f"Generated:\n  {wav_ji}\n  {wav_ctrl}\n  {mid_ji}")


if __name__ == "__main__":
    render_etudes()
