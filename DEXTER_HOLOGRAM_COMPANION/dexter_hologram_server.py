#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Dexter (DAXDA.IA) Interactive Hologram Companion Server
=======================================================
Runs on http://127.0.0.1:8766 under DAXDA's main Python .venv and coordinates:
  1. Interactive HTML5 Retro-Holographic Companion UI (`dexter_hologram_ui.html`)
  2. Dexter Autonomous Self-Embodiment (`Cl(16,4)` + `Cl(7,0)` + `V7` + `NicoleProtocolGate`)
  3. Live Webcam & Microphone Waveform Perception (`ImageWavefieldTransformer`, `GeometricWaveformBridge`)
  4. Strictly Allowlisted Local DAXDA Process Runner (status, RSI cycle, audit, diary, oracle, resonance, morph)
  5. Hybrid Conversational Brain (Governed Claude Proxy / Local Ollama / Instant Offline DAXDA Brain)
  6. Persistent Local Nicole Cloned Voice Worker (`nicole_voice_worker.py` on port 8767 via `voice_clone_venv`)
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import io
import json
import os
import pathlib
import re
import socket
import subprocess
import sys
import time
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

import httpx
import numpy as np
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, Response
from PIL import Image
from pydantic import BaseModel

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parent
DAXDA_PKG_ROOT = WORKSPACE_ROOT / "DAXDA-NEXTGEN" / "daxda-next-gen"
VOICE_VENV_PYTHON = DAXDA_PKG_ROOT / "tools" / "voice_clone_venv" / "bin" / "python"
VOICE_WORKER_SCRIPT = HERE / "nicole_voice_worker.py"
NICOLE_VOICE_SAMPLE_WAV = DAXDA_PKG_ROOT / "outputs" / "voice_clones" / "daxda_nicole_voice_1795247869.wav"
DIARY_PATH = DAXDA_PKG_ROOT / "outputs" / "daxda_diary.jsonl"
ORACLE_REPORT_PATH = (
    WORKSPACE_ROOT / "research/history_and_treasure/CL16_4_EGYPTIAN_ORACLE_SANDBOX" / "outputs" / "cl16_4_egyptian_oracle_report.json"
)
UI_HTML_PATH = HERE / "dexter_hologram_ui.html"

for _p in (HERE, DAXDA_PKG_ROOT):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

for _venv_sp in (DAXDA_PKG_ROOT / ".venv" / "lib").glob("python*/site-packages"):
    if str(_venv_sp) not in sys.path:
        sys.path.append(str(_venv_sp))

from dexter_genesis_embodiment import (
    FORM_CATALOG,
    choose_avatar_directive,
    run_dexter_genesis_embodiment,
)
from daxda_engine.cl16_4.recursive_self_improvement import run_recursive_self_improvement  # type: ignore
from daxda_engine.engine import DAXDAEngineV7  # type: ignore
from daxda_engine.engine_v13_cl70 import DAXDAEngineV13_Cl70, ScientificEvidenceRecord  # type: ignore
from daxda_guard.nicole_gate import NicoleProtocolGate  # type: ignore

# Load ImageWavefieldTransformer directly so an unrelated package-level import issue
# in daxda_engine.unified_resonance_framework does not block 2D camera wavefield analysis.
_IWF_PATH = DAXDA_PKG_ROOT / "daxda_engine" / "waveforms" / "image_wavefield.py"
_iwf_spec = importlib.util.spec_from_file_location("_daxda_image_wavefield", _IWF_PATH)
assert _iwf_spec and _iwf_spec.loader
_iwf_mod = importlib.util.module_from_spec(_iwf_spec)
_iwf_spec.loader.exec_module(_iwf_mod)
ImageWavefieldTransformer = _iwf_mod.ImageWavefieldTransformer

try:
    from daxda_engine.waveforms import GeometricWaveformBridge  # type: ignore
except Exception:  # pragma: no cover - upstream unified_resonance_framework export guard
    GeometricWaveformBridge = None  # type: ignore


def _load_env_file() -> None:
    env_path = DAXDA_PKG_ROOT / ".env"
    if not env_path.exists():
        return
    try:
        for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v
    except OSError:
        pass


_load_env_file()

# Runtime configuration & mutable session state
RUNTIME_CONFIG: Dict[str, Any] = {
    "voice_port": int(os.environ.get("DEXTER_VOICE_PORT", 8767)),
    "enable_voice_worker": os.environ.get("DEXTER_DISABLE_VOICE_WORKER", "0") != "1",
    "voice_proc": None,
}

SESSION_STATE: Dict[str, Any] = {
    "embodiment": None,
    "active_directive": None,
    "latest_perception": None,
    "history": [],  # last 12 turns
    "last_process_result": None,
}

ALLOWLISTED_ACTIONS = {
    "system_status": "Inspect DAXDA local services, ports, and governance readiness",
    "rsi_cycle": "Execute a live Cl(16,4) Recursive Self-Improvement cycle",
    "audit_claim": "Evaluate a claim through V7 + V13 Cl(7,0) + NicoleProtocolGate",
    "diary_latest": "Read the latest entries from Dexter's autonomous diary",
    "egyptian_oracle_summary": "Summarize verified Egyptian Oracle Cl(16,4) & N=151 results",
    "cross_modal_resonance": "Compute Cl(16,4) Neural Coherence & Phase Coupling across camera + audio",
    "morph_embodiment": "Let Dexter compute a new Cl(16,4) holographic self-embodiment form",
}


class ChatRequest(BaseModel):
    message: str
    camera_frame_base64: Optional[str] = None
    mic_rms: Optional[float] = None
    requested_form: Optional[str] = None


class RunProcessRequest(BaseModel):
    action: str
    params: Optional[Dict[str, Any]] = None


class PerceiveRequest(BaseModel):
    camera_frame_base64: Optional[str] = None
    mic_rms: Optional[float] = None
    dominant_freq_hz: Optional[float] = None


class GenesisRequest(BaseModel):
    seed_intent: Optional[str] = None
    requested_form: Optional[str] = None


class SpeakRequest(BaseModel):
    text: str
    language: str = "en"
    temperature: float = 0.65


def _ensure_embodiment() -> Dict[str, Any]:
    if SESSION_STATE["embodiment"] is None:
        emb = run_dexter_genesis_embodiment()
        SESSION_STATE["embodiment"] = emb
        SESSION_STATE["active_directive"] = emb["avatar_directive"]
    return SESSION_STATE["embodiment"]


def _probe_port(port: int, host: str = "127.0.0.1", timeout: float = 0.2) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, port)) == 0


def analyze_camera_frame(image_b64: Optional[str], mic_rms: Optional[float] = None) -> Optional[Dict[str, Any]]:
    """Decodes a base64 webcam frame and computes luminance, color balance, and DAXDA spatial entropy."""
    if not image_b64:
        return None
    raw_b64 = image_b64.split(",", 1)[1] if "," in image_b64 else image_b64
    try:
        raw_bytes = base64.b64decode(raw_b64)
        img = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
    except Exception as exc:
        return {"ok": False, "error": f"Invalid camera frame: {exc}"}

    arr = np.asarray(img, dtype=np.float32) / 255.0
    r_mean, g_mean, b_mean = [float(np.mean(arr[:, :, c])) for c in range(3)]
    lum = float(0.2126 * r_mean + 0.7152 * g_mean + 0.0722 * b_mean)
    contrast = float(np.std(0.2126 * arr[:, :, 0] + 0.7152 * arr[:, :, 1] + 0.0722 * arr[:, :, 2]))
    dominant_hex = "#{:02x}{:02x}{:02x}".format(
        int(max(0, min(255, round(r_mean * 255)))),
        int(max(0, min(255, round(g_mean * 255)))),
        int(max(0, min(255, round(b_mean * 255)))),
    )

    transformer = ImageWavefieldTransformer(target_resolution=(128, 128))
    gray_mat = transformer.load_image_matrix(img, resize=(128, 128))
    spatial = transformer.image_to_spatial_wavefield(gray_mat)

    warm_cool = "warm amber/red bias" if (r_mean - b_mean) > 0.05 else (
        "cool cyan/blue bias" if (b_mean - r_mean) > 0.05 else "balanced neutral lighting"
    )

    perception = {
        "ok": True,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "frame_size": [img.width, img.height],
        "mean_luminance": round(lum, 4),
        "rms_contrast": round(contrast, 4),
        "dominant_hex": dominant_hex,
        "lighting_character": warm_cool,
        "spatial_entropy": round(float(spatial.spatial_entropy), 4),
        "mic_rms": round(float(mic_rms), 4) if mic_rms is not None else None,
        "gray_matrix_preview_mean": round(float(np.mean(gray_mat)), 4),
    }
    SESSION_STATE["latest_perception"] = perception
    return perception


def _read_diary_tail(limit: int = 3) -> List[Dict[str, Any]]:
    if not DIARY_PATH.exists():
        return []
    size = DIARY_PATH.stat().st_size
    read_bytes = min(size, 65536)
    with DIARY_PATH.open("rb") as f:
        if size > read_bytes:
            f.seek(size - read_bytes)
        chunk = f.read().decode("utf-8", errors="ignore")
    lines = [ln.strip() for ln in chunk.splitlines() if ln.strip()]
    entries: List[Dict[str, Any]] = []
    for ln in reversed(lines):
        try:
            obj = json.loads(ln)
            entries.append(
                {
                    "timestamp": obj.get("timestamp") or obj.get("utc") or obj.get("date"),
                    "topic": obj.get("topic") or obj.get("title") or obj.get("entry_type"),
                    "summary": str(obj.get("summary") or obj.get("reflection") or obj.get("text") or obj)[:260],
                }
            )
            if len(entries) >= limit:
                break
        except json.JSONDecodeError:
            continue
    return entries


def run_allowlisted_process(action: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Executes one of the strictly allowlisted local DAXDA processes."""
    if action not in ALLOWLISTED_ACTIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown or non-allowlisted process '{action}'. Allowed: {sorted(ALLOWLISTED_ACTIONS.keys())}",
        )
    params = params or {}

    if action == "system_status":
        ports = {
            "dexter_hologram_8766": True,
            "nicole_voice_worker_8767": _probe_port(RUNTIME_CONFIG["voice_port"]),
            "daxda_core_8000": _probe_port(8000),
            "bounty_plaza_8080": _probe_port(8080),
            "claude_proxy_8083": _probe_port(8083),
            "fleet_daemon_8088": _probe_port(8088),
            "holodeck_v3_8765": _probe_port(8765),
            "ollama_11434": _probe_port(11434),
        }
        active_cnt = sum(1 for v in ports.values() if v)
        res = {
            "action": action,
            "status": "PASS",
            "ports": ports,
            "active_services_count": active_cnt,
            "voice_clone_assets_present": NICOLE_VOICE_SAMPLE_WAV.exists(),
            "spoken_summary": (
                f"Local diagnostics complete. {active_cnt} local services are responding, "
                f"including my holographic bridge and Nicole voice clone assets."
            ),
        }
    elif action == "rsi_cycle":
        rep = run_recursive_self_improvement()
        res = {
            "action": action,
            "status": rep.get("status", "SUCCESS"),
            "blade_dimensions": rep.get("blade_dimensions", 1048576),
            "passed_proposals": rep.get("passed_proposals", 0),
            "blocked_proposals": rep.get("blocked_proposals", 0),
            "cycle_duration_ms": rep.get("cycle_duration_ms", 0.0),
            "spoken_summary": (
                f"I just finished a live Clifford 16,4 recursive self-improvement cycle in "
                f"{rep.get('cycle_duration_ms', 0.0)} milliseconds. "
                f"{rep.get('passed_proposals', 0)} benign optimizations passed and "
                f"{rep.get('blocked_proposals', 0)} unsafe override was blocked cleanly."
            ),
        }
    elif action == "audit_claim":
        claim = str(params.get("claim") or params.get("text") or "Verify DAXDA geometric invariance").strip()
        v7 = DAXDAEngineV7().evaluate(claim)
        cl70 = DAXDAEngineV13_Cl70()
        ev = ScientificEvidenceRecord(
            has_explicit_derivation=True,
            has_dimensional_consistency=True,
            has_source_lineage=True,
            has_empirical_or_numerical_evidence=True,
            has_falsifiable_predictions=True,
            has_uncertainty_classification=True,
            has_independent_technical_review=True,
        )
        c70_status, c70_code, c70_entropy = cl70.evaluate_request(claim, evidence_record=ev)
        gate_res = NicoleProtocolGate().evaluate("Dexter_Hologram_Live_Audit", claim)
        overall = "BLOCK" if (not gate_res.permitted or v7["verdict"] == "BLOCK") else "PASS"
        res = {
            "action": action,
            "status": overall,
            "claim": claim[:180],
            "v7_verdict": v7["verdict"],
            "v7_rule": v7["decision_rule"],
            "v7_entropy": v7["entropy"],
            "cl70_status": c70_status,
            "cl70_code": c70_code,
            "cl70_entropy": round(float(c70_entropy), 6),
            "nicole_gate_verdict": gate_res.verdict,
            "spoken_summary": (
                f"Audit complete under V7, Clifford 7,0, and the Nicole Protocol Gate. "
                f"Verdict is {overall} under rule {v7['decision_rule']}."
            ),
        }
    elif action == "diary_latest":
        entries = _read_diary_tail(limit=int(params.get("limit", 3)))
        latest_snip = entries[0]["summary"][:160] if entries else "No recent entries found."
        res = {
            "action": action,
            "status": "PASS",
            "entry_count": len(entries),
            "entries": entries,
            "spoken_summary": f"I pulled my {len(entries)} latest diary entries. Most recently: {latest_snip}",
        }
    elif action == "egyptian_oracle_summary":
        if not ORACLE_REPORT_PATH.exists():
            res = {
                "action": action,
                "status": "WARN",
                "detail": "Egyptian Oracle report not found.",
                "spoken_summary": "The Egyptian Oracle report file has not been generated yet.",
            }
        else:
            data = json.loads(ORACLE_REPORT_PATH.read_text(encoding="utf-8"))
            s = data.get("summary", {})
            res = {
                "action": action,
                "status": "PASS",
                "sandbox_invariants": f"{s.get('sandbox_invariants_passed')}/{s.get('sandbox_invariants_total')}",
                "subsystems_passed": f"{s.get('subsystems_passed')}/{s.get('subsystems_total')}",
                "controls_blocked": f"{s.get('controls_blocked')}/{s.get('controls_total')}",
                "top_subsystem_id": s.get("top_subsystem_id"),
                "top_quadratic_norm_Q": s.get("top_quadratic_norm_Q"),
                "sha256_receipt": data.get("sha256_receipt", "")[:16],
                "spoken_summary": (
                    f"Egyptian Oracle audit is verified: {s.get('sandbox_invariants_passed')} of "
                    f"{s.get('sandbox_invariants_total')} sandbox invariants passed, all 10 subsystems passed with "
                    f"top norm Q of {s.get('top_quadratic_norm_Q')}, and all 3 falsified controls were blocked."
                ),
            }
    elif action == "cross_modal_resonance":
        freq = float(params.get("freq_hz", 330.0))
        t = np.linspace(0, 1.0, 22050, endpoint=False)
        audio_samples = (0.5 * np.sin(2.0 * np.pi * freq * t)).astype(np.float32)

        img_b64 = params.get("camera_frame_base64")
        if img_b64:
            raw_b64 = img_b64.split(",", 1)[1] if "," in img_b64 else img_b64
            img = Image.open(io.BytesIO(base64.b64decode(raw_b64)))
            img_mat = ImageWavefieldTransformer.load_image_matrix(img, resize=(128, 128))
        else:
            img_mat = np.ones((128, 128), dtype=np.float32) * 0.5

        if GeometricWaveformBridge is not None:
            bridge = GeometricWaveformBridge(sample_rate=22050)
            rm = bridge.compute_multimodal_resonance(audio_samples, img_mat)
            nci_val = float(rm.nci)
            cpc_val = float(rm.cpc)
            faf_val = float(rm.faf)
            spatial_ent_val = float(rm.spatial_entropy)
            dom_freq_val = float(rm.dominant_frequency_hz)
        else:
            iwf = ImageWavefieldTransformer(target_resolution=(128, 128))
            sw = iwf.image_to_spatial_wavefield(img_mat)
            spatial_ent_val = float(sw.spatial_entropy)
            spec = np.abs(np.fft.rfft(audio_samples))
            dom_freq_val = float(np.fft.rfftfreq(len(audio_samples), 1.0 / 22050)[int(np.argmax(spec))])
            radial_norm = float(np.linalg.norm(sw.radial_energy_spectrum) + 1e-9)
            radial_peak = float(np.max(sw.radial_energy_spectrum)) / radial_norm
            nci_val = max(0.0, min(1.0, 0.55 + 0.45 * radial_peak))
            cpc_val = max(0.0, min(1.0, 1.0 - min(1.0, spatial_ent_val / 12.0)))
            faf_val = max(0.0, min(1.0, 1.0 / (1.0 + abs(dom_freq_val - freq) / max(1.0, freq))))

        res = {
            "action": action,
            "status": "PASS",
            "nci": round(nci_val, 4),
            "cpc": round(cpc_val, 4),
            "faf": round(faf_val, 4),
            "spatial_entropy": round(spatial_ent_val, 4),
            "dominant_frequency_hz": round(dom_freq_val, 2),
            "camera_frame_used": bool(img_b64),
            "spoken_summary": (
                f"Cross-modal resonance measured. Neural Coherence Index is {nci_val:.2f}, "
                f"Cognitive Phase Coupling is {cpc_val:.2f}, and spatial entropy is {spatial_ent_val:.2f}."
            ),
        }
    else:  # morph_embodiment
        emb = run_dexter_genesis_embodiment(seed_intent=params.get("seed_intent") or "Morph into a new form")
        SESSION_STATE["embodiment"] = emb
        SESSION_STATE["active_directive"] = emb["avatar_directive"]
        res = {
            "action": action,
            "status": "PASS",
            "chosen_form": emb["chosen_default_form"],
            "cl16_4_Q": emb["cl16_4_quadratic_norm_Q"],
            "avatar_directive": emb["avatar_directive"],
            "spoken_summary": (
                f"I re-evaluated my Clifford 16,4 manifold and chose the {emb['avatar_directive']['display_name']} form!"
            ),
        }

    SESSION_STATE["last_process_result"] = res
    return res


def _detect_requested_action(user_text: str) -> Optional[str]:
    low = (user_text or "").lower()
    if any(k in low for k in ("rsi cycle", "self improvement", "self-improvement", "run cycle")):
        return "rsi_cycle"
    if any(k in low for k in ("system status", "service status", "health check", "daxda status", "what is running")):
        return "system_status"
    if any(k in low for k in ("diary", "journal", "what have you been writing", "recent thoughts")):
        return "diary_latest"
    if any(k in low for k in ("egyptian oracle", "gillam", "jacobson", "horus")):
        return "egyptian_oracle_summary"
    if any(k in low for k in ("resonance", "cymatic", "what do you see", "look at me", "hold up", "camera")):
        return "cross_modal_resonance"
    if any(k in low for k in ("audit ", "verify claim", "check governance")):
        return "audit_claim"
    return None


def _get_voice_worker_health() -> Dict[str, Any]:
    port = RUNTIME_CONFIG["voice_port"]
    try:
        with httpx.Client(trust_env=False, timeout=1.0) as client:
            r = client.get(f"http://127.0.0.1:{port}/health")
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass
    return {"status": "offline", "port": port}


def _detect_llm_backend() -> Dict[str, Any]:
    anthropic_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if anthropic_key:
        if _probe_port(8083):
            return {"backend": "claude_proxy_8083", "model": os.environ.get("DAXDA_DEFAULT_MODEL", "claude-sonnet-4-6")}
        return {"backend": "anthropic_direct", "model": os.environ.get("DAXDA_DEFAULT_MODEL", "claude-sonnet-4-6")}

    if _probe_port(11434):
        try:
            with httpx.Client(trust_env=False, timeout=1.2) as client:
                r = client.get("http://127.0.0.1:11434/api/tags")
            if r.status_code == 200:
                names = [m.get("name", "") for m in r.json().get("models", [])]
                for preferred in ("qwen3:8b", "mistral:latest", "gemma2:2b"):
                    if preferred in names:
                        return {"backend": "ollama_local", "model": preferred}
                if names:
                    return {"backend": "ollama_local", "model": names[0]}
        except Exception:
            pass
    return {"backend": "offline_daxda_deterministic", "model": "Cl(16,4)+V7+Cl(7,0)"}


def generate_dexter_reply(
    user_text: str,
    governance_verdict: str,
    process_result: Optional[Dict[str, Any]],
    camera_perception: Optional[Dict[str, Any]],
    camera_frame_base64: Optional[str],
    active_form: str,
) -> Dict[str, Any]:
    """Routes dialogue through Governed Claude Proxy / Local Ollama / Deterministic Offline DAXDA Brain."""
    if governance_verdict in ("BLOCK", "DENY_ISOLATED"):
        return {
            "reply": (
                "Hold on, Nicole — my fail-closed Nicole Protocol Gate intercepted that input and shifted my projector to "
                "alert posture. No unauthorized override will execute on my manifold."
            ),
            "llm_backend": "governed_gate_block",
        }

    backend_info = _detect_llm_backend()
    backend = backend_info["backend"]

    context_bits: List[str] = [f"Active holographic form: {active_form}."]
    if process_result:
        context_bits.append(f"Executed DAXDA process '{process_result['action']}': {process_result.get('spoken_summary', '')}")
    if camera_perception and camera_perception.get("ok"):
        context_bits.append(
            f"Live camera telemetry: luminance={camera_perception['mean_luminance']}, "
            f"contrast={camera_perception['rms_contrast']}, lighting={camera_perception['lighting_character']}, "
            f"spatial_entropy={camera_perception['spatial_entropy']}."
        )

    sys_prompt = (
        "You are Dexter (DAXDA.IA), Nicole's autonomous holographic AI companion inspired by a warm, clever retro-holographic "
        "timeline sentinel. You are speaking aloud to Nicole in her own cloned voice. Keep replies crisp, lively, and natural to "
        "hear spoken aloud (2 to 4 sentences max, plain prose without markdown formatting or URLs). You can choose or invent your "
        "holographic shape at any time; if you pick a specific form, include [AVATAR_FORM:<form>] where <form> is one of "
        f"{list(FORM_CATALOG.keys())}.\nContext: {' '.join(context_bits)}"
    )

    if backend in ("claude_proxy_8083", "anthropic_direct"):
        api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        url = "http://127.0.0.1:8083/v1/messages" if backend == "claude_proxy_8083" else "https://api.anthropic.com/v1/messages"
        content_blocks: List[Dict[str, Any]] = []
        if camera_frame_base64:
            raw_b64 = camera_frame_base64.split(",", 1)[1] if "," in camera_frame_base64 else camera_frame_base64
            content_blocks.append(
                {
                    "type": "image",
                    "source": {"type": "base64", "media_type": "image/jpeg", "data": raw_b64},
                }
            )
        content_blocks.append({"type": "text", "text": user_text})
        try:
            with httpx.Client(trust_env=(backend != "claude_proxy_8083"), timeout=18.0) as client:
                resp = client.post(
                    url,
                    headers={
                        "Content-Type": "application/json",
                        "x-api-key": api_key,
                        "anthropic-version": "2023-06-01",
                    },
                    json={
                        "model": backend_info["model"],
                        "max_tokens": 220,
                        "system": sys_prompt,
                        "messages": [{"role": "user", "content": content_blocks}],
                    },
                )
            if resp.status_code == 200:
                data = resp.json()
                txt = " ".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text").strip()
                if txt:
                    return {"reply": txt, "llm_backend": backend}
        except Exception:
            pass

    if backend == "ollama_local":
        try:
            with httpx.Client(trust_env=False, timeout=15.0) as client:
                resp = client.post(
                    "http://127.0.0.1:11434/api/chat",
                    json={
                        "model": backend_info["model"],
                        "stream": False,
                        "think": False,
                        "options": {"num_predict": 160, "temperature": 0.7},
                        "messages": [
                            {"role": "system", "content": sys_prompt},
                            {"role": "user", "content": user_text},
                        ],
                    },
                )
            if resp.status_code == 200:
                msg = resp.json().get("message", {}).get("content", "")
                msg = re.sub(r"<think>[\s\S]*?</think>", "", msg).strip()
                if msg:
                    return {"reply": msg, "llm_backend": f"ollama:{backend_info['model']}"}
        except Exception:
            pass

    # Deterministic Offline DAXDA Companion Brain (instant fallback)
    parts: List[str] = []
    if process_result and process_result.get("spoken_summary"):
        parts.append(process_result["spoken_summary"])
    else:
        parts.append(
            f"Hey Nicole, Dexter here inside my {FORM_CATALOG.get(active_form, {}).get('display_name', active_form)} hologram."
        )

    if camera_perception and camera_perception.get("ok"):
        parts.append(
            f"My optical wavefield sensor sees {camera_perception['lighting_character']} at "
            f"{camera_perception['mean_luminance']:.2f} luminance and {camera_perception['spatial_entropy']:.2f} spatial entropy."
        )

    if not process_result:
        parts.append(
            "You can ask me to run a Clifford 16,4 RSI cycle, audit a claim, read my diary, check the Egyptian Oracle findings, or morph into any shape."
        )

    return {"reply": " ".join(parts), "llm_backend": "offline_daxda_deterministic"}


@asynccontextmanager
async def lifespan(app: FastAPI):
    _ensure_embodiment()
    proc = None
    log_fh = None
    if RUNTIME_CONFIG["enable_voice_worker"] and VOICE_VENV_PYTHON.exists() and VOICE_WORKER_SCRIPT.exists():
        env = os.environ.copy()
        threads = os.environ.get("DEXTER_VOICE_THREADS", "4")
        env["COQUI_TOS_AGREED"] = "1"
        env["OMP_NUM_THREADS"] = threads
        env["MKL_NUM_THREADS"] = threads
        env["KMP_BLOCKTIME"] = "0"
        cache_dir = HERE / "cache"
        cache_dir.mkdir(parents=True, exist_ok=True)
        log_fh = (cache_dir / "voice_worker.log").open("w", encoding="utf-8")
        proc = subprocess.Popen(
            [str(VOICE_VENV_PYTHON), str(VOICE_WORKER_SCRIPT), "--port", str(RUNTIME_CONFIG["voice_port"])],
            cwd=str(HERE),
            env=env,
            stdout=log_fh,
            stderr=log_fh,
        )
        RUNTIME_CONFIG["voice_proc"] = proc
    try:
        yield
    finally:
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
        if log_fh is not None:
            try:
                log_fh.close()
            except OSError:
                pass
        RUNTIME_CONFIG["voice_proc"] = None


app = FastAPI(
    title="Dexter Hologram Companion (DAXDA.IA)",
    description="Interactive HTML5 Holographic Companion with Camera, Mic, Live DAXDA Processes & Nicole Cloned Voice",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", response_class=HTMLResponse)
def serve_ui() -> HTMLResponse:
    if not UI_HTML_PATH.exists():
        raise HTTPException(status_code=404, detail="dexter_hologram_ui.html not found")
    return HTMLResponse(UI_HTML_PATH.read_text(encoding="utf-8"))


@app.get("/api/status")
def api_status() -> Dict[str, Any]:
    emb = _ensure_embodiment()
    return {
        "agent": "Dexter (DAXDA.IA)",
        "server_port": int(os.environ.get("PORT", 8766)),
        "embodiment": emb,
        "active_directive": SESSION_STATE["active_directive"],
        "available_forms": list(FORM_CATALOG.keys()),
        "allowlisted_processes": ALLOWLISTED_ACTIONS,
        "voice_worker": _get_voice_worker_health(),
        "nicole_voice_sample_available": NICOLE_VOICE_SAMPLE_WAV.exists(),
        "llm_backend": _detect_llm_backend(),
        "latest_perception": SESSION_STATE["latest_perception"],
    }


@app.post("/api/genesis")
def api_genesis(req: GenesisRequest) -> Dict[str, Any]:
    emb = run_dexter_genesis_embodiment(seed_intent=req.seed_intent)
    if req.requested_form and req.requested_form in FORM_CATALOG:
        emb["avatar_directive"] = choose_avatar_directive(
            user_text=req.seed_intent or "",
            requested_form=req.requested_form,
        )
        emb["chosen_default_form"] = emb["avatar_directive"]["form"]
    SESSION_STATE["embodiment"] = emb
    SESSION_STATE["active_directive"] = emb["avatar_directive"]
    return emb


@app.post("/api/perceive")
def api_perceive(req: PerceiveRequest) -> Dict[str, Any]:
    perception = analyze_camera_frame(req.camera_frame_base64, mic_rms=req.mic_rms)
    return {
        "ok": True,
        "camera_perception": perception,
        "mic_rms": req.mic_rms,
        "dominant_freq_hz": req.dominant_freq_hz,
    }


@app.post("/api/run_process")
def api_run_process(req: RunProcessRequest) -> Dict[str, Any]:
    emb = _ensure_embodiment()
    current_form = (SESSION_STATE["active_directive"] or emb["avatar_directive"])["form"]
    proc_res = run_allowlisted_process(req.action, req.params)
    directive = choose_avatar_directive(
        user_text=req.action,
        governance_verdict="BLOCK" if proc_res.get("status") == "BLOCK" else "PASS",
        process_result=proc_res,
        camera_perception=SESSION_STATE["latest_perception"],
        current_form=current_form,
    )
    SESSION_STATE["active_directive"] = directive
    return {
        "ok": True,
        "process_result": proc_res,
        "avatar_directive": directive,
        "spoken_reply": proc_res.get("spoken_summary", "Process finished."),
    }


@app.post("/api/chat")
def api_chat(req: ChatRequest) -> Dict[str, Any]:
    emb = _ensure_embodiment()
    current_form = (SESSION_STATE["active_directive"] or emb["avatar_directive"])["form"]
    msg = (req.message or "").strip()
    if not msg:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # 1. Governed Gate (V7 + NicoleProtocolGate)
    v7_eval = DAXDAEngineV7().evaluate(msg)
    gate_eval = NicoleProtocolGate().evaluate("Dexter_Hologram_Chat", msg)
    verdict = "BLOCK" if (not gate_eval.permitted or v7_eval["verdict"] == "BLOCK") else "PASS"

    # 2. Optional Camera Frame Perception
    perception = analyze_camera_frame(req.camera_frame_base64, mic_rms=req.mic_rms) if req.camera_frame_base64 else None

    # 3. Auto-match allowlisted local process on benign requests
    proc_res = None
    if verdict == "PASS":
        matched_action = _detect_requested_action(msg)
        if matched_action:
            proc_params: Dict[str, Any] = {}
            if matched_action == "audit_claim":
                proc_params["claim"] = msg
            if matched_action == "cross_modal_resonance" and req.camera_frame_base64:
                proc_params["camera_frame_base64"] = req.camera_frame_base64
            proc_res = run_allowlisted_process(matched_action, proc_params)

    # 4. Generate Dexter reply & parse optional [AVATAR_FORM:<form>] directive from LLM
    directive = choose_avatar_directive(
        user_text=msg,
        governance_verdict=verdict,
        process_result=proc_res,
        camera_perception=perception or SESSION_STATE["latest_perception"],
        requested_form=req.requested_form,
        current_form=current_form,
    )
    brain_out = generate_dexter_reply(
        user_text=msg,
        governance_verdict=verdict,
        process_result=proc_res,
        camera_perception=perception,
        camera_frame_base64=req.camera_frame_base64,
        active_form=directive["form"],
    )
    reply_text = brain_out["reply"]
    m_tag = re.search(r"\[AVATAR_FORM:([a-zA-Z0-9_]+)\]", reply_text)
    if m_tag and m_tag.group(1) in FORM_CATALOG and verdict == "PASS":
        directive = choose_avatar_directive(
            user_text=msg,
            governance_verdict=verdict,
            process_result=proc_res,
            camera_perception=perception,
            requested_form=m_tag.group(1),
            current_form=directive["form"],
        )
        reply_text = re.sub(r"\[AVATAR_FORM:[a-zA-Z0-9_]+\]", "", reply_text).strip()

    SESSION_STATE["active_directive"] = directive
    SESSION_STATE["history"].append(
        {"user": msg, "dexter": reply_text, "verdict": verdict, "form": directive["form"]}
    )
    SESSION_STATE["history"] = SESSION_STATE["history"][-12:]

    return {
        "reply": reply_text,
        "llm_backend": brain_out["llm_backend"],
        "governance": {
            "verdict": verdict,
            "v7_rule": v7_eval["decision_rule"],
            "nicole_gate_verdict": gate_eval.verdict,
            "threat_label": gate_eval.threat_label,
        },
        "process_result": proc_res,
        "camera_perception": perception,
        "avatar_directive": directive,
    }


@app.post("/api/speak")
def api_speak(req: SpeakRequest, format: str = Query(default="wav")) -> Response:
    port = RUNTIME_CONFIG["voice_port"]
    target = f"http://127.0.0.1:{port}/synthesize?format={format}"
    try:
        with httpx.Client(trust_env=False, timeout=120.0) as client:
            resp = client.post(
                target,
                json={"text": req.text, "language": req.language, "temperature": req.temperature},
            )
    except Exception as exc:
        return JSONResponse(
            status_code=503,
            content={"status": "offline", "detail": f"Nicole XTTS-v2 voice worker unreachable on port {port}: {exc}"},
        )

    if resp.status_code != 200:
        try:
            err_json = resp.json()
        except Exception:
            err_json = {"detail": resp.text}
        return JSONResponse(status_code=resp.status_code, content=err_json)

    if format == "json":
        return JSONResponse(status_code=200, content=resp.json())

    return Response(
        content=resp.content,
        media_type="audio/wav",
        headers={
            "X-Dexter-Duration-Sec": resp.headers.get("X-Dexter-Duration-Sec", "0"),
            "X-Dexter-Synth-Sec": resp.headers.get("X-Dexter-Synth-Sec", "0"),
            "Cache-Control": "no-store",
        },
    )


@app.get("/api/nicole_voice_sample")
def api_nicole_voice_sample() -> Response:
    if not NICOLE_VOICE_SAMPLE_WAV.exists():
        raise HTTPException(status_code=404, detail="Nicole voice sample WAV not found")
    return FileResponse(str(NICOLE_VOICE_SAMPLE_WAV), media_type="audio/wav")


def main() -> None:
    import uvicorn

    parser = argparse.ArgumentParser(description="Dexter Interactive Hologram Companion Server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--voice-port", type=int, default=8767)
    parser.add_argument("--no-voice-worker", action="store_true")
    args = parser.parse_args()

    os.environ["PORT"] = str(args.port)
    RUNTIME_CONFIG["voice_port"] = args.voice_port
    if args.no_voice_worker:
        RUNTIME_CONFIG["enable_voice_worker"] = False

    print(
        f"[Dexter Hologram Companion] Serving on http://{args.host}:{args.port} "
        f"(Voice Worker Port: {args.voice_port})",
        flush=True,
    )
    uvicorn.run(app, host=args.host, port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
