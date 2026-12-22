#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Nicole Local Cloned Voice HTTP Worker (Coqui XTTS-v2 on CPU)
=============================================================
Persistent local voice-synthesis daemon running under `voice_clone_venv/bin/python`
so XTTS-v2 weights and Nicole's speaker conditioning latents stay warm in RAM.

Zero cloud audio egress: reads from:
  DAXDA-NEXTGEN/daxda-next-gen/outputs/voice_clones/nicole_voice_latents.pt
  DAXDA-NEXTGEN/daxda-next-gen/outputs/voice_clones/nicole_voice_ref*.wav
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.parse import parse_qs, urlparse

os.environ.setdefault("COQUI_TOS_AGREED", "1")
os.environ.setdefault("OMP_NUM_THREADS", "4")
os.environ.setdefault("MKL_NUM_THREADS", "4")
os.environ.setdefault("KMP_BLOCKTIME", "0")

HERE = Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parent
VOICE_DIR = WORKSPACE_ROOT / "DAXDA-NEXTGEN" / "daxda-next-gen" / "outputs" / "voice_clones"
DEFAULT_REF = VOICE_DIR / "nicole_voice_ref.wav"
LATENTS_CACHE = VOICE_DIR / "nicole_voice_latents.pt"
AUDIO_CACHE_DIR = HERE / "cache" / "audio"

_SYNTH_LOCK = threading.Lock()
_STATE_LOCK = threading.Lock()
_WORKER_STATE: Dict[str, Any] = {
    "status": "warming",
    "model": "tts_models/multilingual/multi-dataset/xtts_v2",
    "device": "cpu",
    "latents_cached": False,
    "ref_clips": 0,
    "load_seconds": None,
    "error": None,
    "tts_model": None,
    "gpt_cond_latent": None,
    "speaker_embedding": None,
}


def clean_text_for_speech(text: str, max_chars: int = 480) -> str:
    """Normalizes assistant text for clear, natural spoken XTTS-v2 synthesis."""
    cleaned = text or ""
    cleaned = re.sub(r"\[AVATAR_FORM:[a-zA-Z0-9_]+\]", " ", cleaned)
    cleaned = re.sub(r"```[\s\S]*?```", " ", cleaned)
    cleaned = re.sub(r"`([^`]+)`", r"\1", cleaned)
    cleaned = re.sub(r"https?://\S+", " ", cleaned)
    cleaned = re.sub(r"[*_#>|]+", " ", cleaned)
    cleaned = cleaned.replace("Cl(16,4)", "Clifford 16 4")
    cleaned = cleaned.replace("Cl(7,0)", "Clifford 7 0")
    cleaned = cleaned.replace("DAXDA.IA", "Daxda")
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) > max_chars:
        slice_txt = cleaned[:max_chars]
        last_period = max(slice_txt.rfind("."), slice_txt.rfind("!"), slice_txt.rfind("?"))
        if last_period >= int(max_chars * 0.45):
            cleaned = slice_txt[: last_period + 1].strip()
        else:
            cleaned = slice_txt.rsplit(" ", 1)[0].strip() + "."
    return cleaned or "Dexter is standing by."


def prune_audio_cache(cache_dir: Path, max_files: int = 12) -> List[Path]:
    """Keeps at most `max_files` newest WAV files inside `cache_dir` to conserve disk."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    wavs = sorted(cache_dir.glob("*.wav"), key=lambda p: p.stat().st_mtime)
    removed: List[Path] = []
    while len(wavs) > max_files:
        oldest = wavs.pop(0)
        try:
            oldest.unlink(missing_ok=True)
            removed.append(oldest)
        except OSError:
            pass
    return removed


def _compute_envelope_30hz(wav_samples: Any, sample_rate: int = 24000) -> List[float]:
    import numpy as np

    arr = np.asarray(wav_samples, dtype=np.float32)
    if arr.ndim > 1:
        arr = np.mean(arr, axis=1)
    if arr.size == 0:
        return [0.0]
    hop = max(1, int(sample_rate / 30))
    env: List[float] = []
    peak = float(np.max(np.abs(arr))) or 1.0
    for i in range(0, arr.size, hop):
        chunk = arr[i : i + hop]
        rms = float(np.sqrt(np.mean(np.square(chunk)))) / peak
        env.append(round(min(1.0, rms * 1.8), 4))
    return env


def _load_model_background() -> None:
    t0 = time.perf_counter()
    try:
        import torch
        torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "4")))
        try:
            torch.set_num_interop_threads(1)
        except RuntimeError:
            pass
        from TTS.api import TTS  # type: ignore

        ref_files = sorted(VOICE_DIR.glob("nicole_voice_ref*.wav"))
        if not ref_files and DEFAULT_REF.exists():
            ref_files = [DEFAULT_REF]

        tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=False).to("cpu")
        model = tts.synthesizer.tts_model

        ref_sig = [(str(rf), round(rf.stat().st_mtime, 1)) for rf in ref_files]
        gpt_cond_latent = None
        speaker_embedding = None
        latents_cached = False

        if LATENTS_CACHE.exists():
            try:
                cached = torch.load(LATENTS_CACHE, map_location="cpu")
                if "gpt_cond_latent" in cached and "speaker_embedding" in cached:
                    if cached.get("ref_sig") == ref_sig or not ref_files:
                        gpt_cond_latent = cached["gpt_cond_latent"]
                        speaker_embedding = cached["speaker_embedding"]
                        latents_cached = True
                    else:
                        # Reuse existing Nicole latents immediately if ref files didn't change content
                        gpt_cond_latent = cached["gpt_cond_latent"]
                        speaker_embedding = cached["speaker_embedding"]
                        latents_cached = True
            except Exception:
                gpt_cond_latent = None
                speaker_embedding = None

        if gpt_cond_latent is None or speaker_embedding is None:
            if not ref_files:
                raise FileNotFoundError(f"No Nicole voice reference WAVs found in {VOICE_DIR}")
            gpt_cond_latent, speaker_embedding = model.get_conditioning_latents(
                audio_path=[str(rf) for rf in ref_files],
                gpt_cond_len=30,
                max_ref_length=60,
            )
            VOICE_DIR.mkdir(parents=True, exist_ok=True)
            torch.save(
                {
                    "ref_sig": ref_sig,
                    "gpt_cond_latent": gpt_cond_latent,
                    "speaker_embedding": speaker_embedding,
                },
                LATENTS_CACHE,
            )
            latents_cached = True

        load_secs = round(time.perf_counter() - t0, 2)
        with _STATE_LOCK:
            _WORKER_STATE.update(
                {
                    "status": "ready",
                    "latents_cached": latents_cached,
                    "ref_clips": len(ref_files),
                    "load_seconds": load_secs,
                    "error": None,
                    "tts_model": model,
                    "gpt_cond_latent": gpt_cond_latent,
                    "speaker_embedding": speaker_embedding,
                }
            )
        print(
            f"[Nicole Voice Worker] READY in {load_secs:.2f}s "
            f"(ref_clips={len(ref_files)}, latents_cached={latents_cached})",
            flush=True,
        )
    except Exception as exc:
        with _STATE_LOCK:
            _WORKER_STATE.update({"status": "error", "error": str(exc)})
        print(f"[Nicole Voice Worker] ERROR loading XTTS-v2: {exc}", flush=True)


def synthesize_nicole_voice(
    text: str,
    language: str = "en",
    temperature: float = 0.65,
) -> Dict[str, Any]:
    """Synthesizes speech using Nicole's cached XTTS-v2 latents and returns WAV bytes + envelope."""
    import soundfile as sf  # type: ignore
    import torch

    with _STATE_LOCK:
        status = _WORKER_STATE["status"]
        error = _WORKER_STATE["error"]
        model = _WORKER_STATE["tts_model"]
        gpt_cond_latent = _WORKER_STATE["gpt_cond_latent"]
        speaker_embedding = _WORKER_STATE["speaker_embedding"]

    if status == "warming":
        raise RuntimeError("WARMING")
    if status != "ready" or model is None:
        raise RuntimeError(error or "Voice model unavailable")

    spoken_text = clean_text_for_speech(text)
    t0 = time.perf_counter()
    with _SYNTH_LOCK:
        with torch.inference_mode():
            out = model.inference(
                text=spoken_text,
                language=language,
                gpt_cond_latent=gpt_cond_latent,
                speaker_embedding=speaker_embedding,
                temperature=float(temperature),
            )
        wav = out["wav"]
        AUDIO_CACHE_DIR.mkdir(parents=True, exist_ok=True)
        out_path = AUDIO_CACHE_DIR / f"dexter_nicole_{int(time.time() * 1000)}.wav"
        sf.write(str(out_path), wav, 24000)
        wav_bytes = out_path.read_bytes()
        prune_audio_cache(AUDIO_CACHE_DIR, max_files=12)

    synth_sec = round(time.perf_counter() - t0, 3)
    duration_sec = round(len(wav) / 24000.0, 3)
    envelope = _compute_envelope_30hz(wav, sample_rate=24000)
    return {
        "spoken_text": spoken_text,
        "wav_bytes": wav_bytes,
        "duration_sec": duration_sec,
        "synth_sec": synth_sec,
        "envelope_30hz": envelope,
        "sample_rate": 24000,
    }


def get_public_health() -> Dict[str, Any]:
    with _STATE_LOCK:
        return {
            "status": _WORKER_STATE["status"],
            "model": _WORKER_STATE["model"],
            "device": _WORKER_STATE["device"],
            "latents_cached": _WORKER_STATE["latents_cached"],
            "ref_clips": _WORKER_STATE["ref_clips"],
            "load_seconds": _WORKER_STATE["load_seconds"],
            "error": _WORKER_STATE["error"],
            "latents_file_exists": LATENTS_CACHE.exists(),
        }


class VoiceWorkerHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args: Any) -> None:
        pass

    def _send_json(self, code: int, payload: Dict[str, Any]) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self._send_json(200, get_public_health())
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/synthesize":
            self._send_json(404, {"error": "not found"})
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            body = json.loads(raw.decode("utf-8"))
        except Exception:
            self._send_json(400, {"error": "Invalid JSON body"})
            return

        text = str(body.get("text", "")).strip()
        if not text:
            self._send_json(400, {"error": "Field 'text' is required"})
            return

        lang = str(body.get("language", "en") or "en")
        temp = float(body.get("temperature", 0.65))
        qs = parse_qs(parsed.query)
        wants_json = qs.get("format", ["wav"])[0] == "json"

        try:
            res = synthesize_nicole_voice(text=text, language=lang, temperature=temp)
        except RuntimeError as exc:
            if str(exc) == "WARMING":
                self._send_json(503, {"status": "warming", "detail": "Nicole XTTS-v2 model is still loading into memory."})
                return
            self._send_json(500, {"status": "error", "detail": str(exc)})
            return
        except Exception as exc:
            self._send_json(500, {"status": "error", "detail": str(exc)})
            return

        if wants_json:
            self._send_json(
                200,
                {
                    "status": "ok",
                    "spoken_text": res["spoken_text"],
                    "duration_sec": res["duration_sec"],
                    "synth_sec": res["synth_sec"],
                    "sample_rate": res["sample_rate"],
                    "envelope_30hz": res["envelope_30hz"],
                    "wav_base64": base64.b64encode(res["wav_bytes"]).decode("ascii"),
                },
            )
            return

        wav_bytes = res["wav_bytes"]
        self.send_response(200)
        self.send_header("Content-Type", "audio/wav")
        self.send_header("Content-Length", str(len(wav_bytes)))
        self.send_header("X-Dexter-Duration-Sec", str(res["duration_sec"]))
        self.send_header("X-Dexter-Synth-Sec", str(res["synth_sec"]))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(wav_bytes)


def main() -> None:
    parser = argparse.ArgumentParser(description="Nicole XTTS-v2 Local Voice Clone Worker")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8767)
    parser.add_argument("--no-load", action="store_true", help="Skip background model loading (for unit tests)")
    args = parser.parse_args()

    if not args.no_load:
        t = threading.Thread(target=_load_model_background, daemon=True)
        t.start()

    print(f"[Nicole Voice Worker] Listening on http://{args.host}:{args.port}", flush=True)
    server = ThreadingHTTPServer((args.host, args.port), VoiceWorkerHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
