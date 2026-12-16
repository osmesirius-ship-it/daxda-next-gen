#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA AI Horde Art Generator & Worker Bridge
============================================
Integrates Haidra-Org's AI Horde ecosystem (`AI-Horde-Worker` + `horde-worker-reGen`
+ live AI Horde v2 REST API) into DAXDA Next-Gen for governed artwork & curriculum
illustration generation:

  1. Governed Art Generation (`generate` / `--preset`):
     - Screens prompts through `daxda_guard.scanner.AutomatedRiskScanner`
     - Enforces SFW / Academy-safe generation (`nsfw=False`, `censor_nsfw=True`)
     - Submits async jobs to `https://aihorde.net/api/v2/generate/async` (uses
       `AI_HORDE_API_KEY` from environment/.env, or public anonymous key `0000000000`)
     - Downloads generated artwork to `assets/generated_art/` with a SHA-256 receipt.

  2. Worker Configuration (`configure-worker`):
     - Writes clean, SFW-hardened `bridgeData.yaml` files for `integrations/AI-Horde-Worker`
       (Alchemy / Scribe / SD 1.5) and `integrations/horde-worker-reGen` (modern image worker).

  3. Network & Worker Diagnostics (`status`):
     - Queries live AI Horde heartbeat & active image models and reports local worker readiness.
"""

from __future__ import annotations
import argparse
import base64
import hashlib
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from daxda_guard.core import DAXDAGuardCore

HORDE_API_BASE = "https://aihorde.net/api/v2"
CLIENT_AGENT = "DAXDA-NextGen-ArtBridge:1.0:https://github.com/osmesirius-ship-it/daxda-next-gen"
ANONYMOUS_HORDE_KEY = "0000000000"

INTEGRATIONS_DIR = BASE_DIR / "integrations"
AI_HORDE_WORKER_DIR = INTEGRATIONS_DIR / "AI-Horde-Worker"
HORDE_REGEN_WORKER_DIR = INTEGRATIONS_DIR / "horde-worker-reGen"
GENERATED_ART_DIR = BASE_DIR / "assets" / "generated_art"

ART_PRESETS: Dict[str, Dict[str, str]] = {
    "ussa_cover": {
        "title": "U.S. Space Academy Field Manual Cover Concept",
        "prompt": (
            "clean technical aerospace illustration, orbital station above Earth curvature, "
            "deep space communication laser beam, crisp blueprint vector linework accents, "
            "matte navy and cyan palette, NASA mission patch aesthetic, high detail, sharp focus"
        ),
        "negative_prompt": "blurry, text watermark, low quality, distorted, cluttered",
    },
    "mars_chapea_habitat": {
        "title": "Mars Dune Alpha Habitat & Waypoint Beacons",
        "prompt": (
            "architectural aerospace concept art of 3D printed Mars surface habitat at dusk, "
            "glowing cyan navigation waypoint beacons along rover trail, solar array microgrid, "
            "realistic NASA planetary engineering illustration, crisp lighting"
        ),
        "negative_prompt": "blurry, watermark, cartoon, deformed, text overlay",
    },
    "lunar_gateway_relay": {
        "title": "Lunar South Pole Optical Relay & Rover",
        "prompt": (
            "scientific aerospace illustration of lunar south pole crater rim with solar tower, "
            "autonomous lunar rover and orbital relay satellite overhead, crisp Earthrise in black sky, "
            "high contrast technical concept art"
        ),
        "negative_prompt": "blurry, watermark, low resolution, text",
    },
    "phased_array_dsn": {
        "title": "Deep Space Network Phased-Array Wave Lock",
        "prompt": (
            "sleek scientific illustration of synchronized deep space radio dish array under starry night sky, "
            "subtle geometric wave interference arcs converging toward Mars, clean modern aerospace art"
        ),
        "negative_prompt": "blurry, watermark, messy, text",
    },
}


def load_api_key() -> str:
    """Loads AI_HORDE_API_KEY from environment or .env, falling back to anonymous '0000000000'."""
    env_val = os.environ.get("AI_HORDE_API_KEY", "").strip()
    if env_val:
        return env_val

    env_path = BASE_DIR / ".env"
    if env_path.exists():
        for line in env_path.read_text(errors="ignore").splitlines():
            line = line.strip()
            if line.startswith("AI_HORDE_API_KEY="):
                val = line.split("=", 1)[1].strip().strip('"').strip("'")
                if val:
                    return val
    return ANONYMOUS_HORDE_KEY


def screen_art_prompt(prompt: str) -> Dict[str, Any]:
    """Runs DAXDA Guard C++ core governance check on the art prompt prior to network dispatch."""
    guard = DAXDAGuardCore()
    receipt = guard.evaluate("art_generation", prompt)
    return {
        "allowed": bool(receipt.publication_permitted),
        "risk_score": 0.0 if receipt.publication_permitted else 1.0,
        "verdict": receipt.verdict,
        "decision_rule": receipt.decision_rule,
        "authority_sha256": receipt.authority_sha256,
    }


def _http_json(url: str, method: str = "GET", payload: Optional[Dict[str, Any]] = None, api_key: str = ANONYMOUS_HORDE_KEY, timeout: int = 20) -> Any:
    headers = {
        "Accept": "application/json",
        "Client-Agent": CLIENT_AGENT,
        "User-Agent": CLIENT_AGENT,
        "apikey": api_key,
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_horde_status() -> Dict[str, Any]:
    """Fetches live AI Horde heartbeat, top active art models, and local worker repo status."""
    api_key = load_api_key()
    heartbeat: Dict[str, Any] = {}
    top_models: List[Dict[str, Any]] = []
    online = False
    err_msg = None

    try:
        heartbeat = _http_json(f"{HORDE_API_BASE}/status/heartbeat", api_key=api_key, timeout=10)
        models = _http_json(f"{HORDE_API_BASE}/status/models?type=image&min_count=1", api_key=api_key, timeout=10)
        if isinstance(models, list):
            models_sorted = sorted(models, key=lambda m: int(m.get("count", 0)), reverse=True)
            top_models = [
                {
                    "name": m.get("name"),
                    "workers": m.get("count"),
                    "queued": m.get("queued"),
                    "eta_s": m.get("eta"),
                }
                for m in models_sorted[:8]
            ]
        online = True
    except Exception as exc:
        err_msg = str(exc)

    return {
        "horde_api_online": online,
        "heartbeat": heartbeat,
        "auth_mode": "REGISTERED_API_KEY" if api_key != ANONYMOUS_HORDE_KEY else "ANONYMOUS_PUBLIC_KEY (0000000000)",
        "top_online_image_models": top_models,
        "local_workers": {
            "ai_horde_worker_repo": {
                "path": str(AI_HORDE_WORKER_DIR),
                "installed": AI_HORDE_WORKER_DIR.exists(),
                "config_ready": (AI_HORDE_WORKER_DIR / "bridgeData.yaml").exists(),
                "role": "Alchemy / Interrogation / Scribe & Legacy SD 1.5 Worker",
            },
            "horde_worker_regen_repo": {
                "path": str(HORDE_REGEN_WORKER_DIR),
                "installed": HORDE_REGEN_WORKER_DIR.exists(),
                "config_ready": (HORDE_REGEN_WORKER_DIR / "bridgeData.yaml").exists(),
                "role": "Modern SDXL / Flux / Stable Diffusion Image Worker",
            },
        },
        "error": err_msg,
    }


def write_worker_configs(worker_name: str = "DAXDA-Academy-Art-Worker") -> Dict[str, str]:
    """Generates SFW-hardened `bridgeData.yaml` files for installed AI Horde worker repos."""
    api_key = load_api_key()
    written: Dict[str, str] = {}

    if AI_HORDE_WORKER_DIR.exists():
        cfg_1 = AI_HORDE_WORKER_DIR / "bridgeData.yaml"
        cfg_1.write_text(
            f'# Auto-generated by DAXDA AI Horde Art Bridge (SFW-Hardened)\n'
            f'horde_url: "https://aihorde.net"\n'
            f'worker_name: "{worker_name}-Alchemy"\n'
            f'dreamer_name: "{worker_name}-SD"\n'
            f'alchemist_name: "{worker_name}-Alchemist"\n'
            f'scribe_name: "{worker_name}-Scribe"\n'
            f'api_key: "{api_key}"\n'
            f'max_threads: 1\n'
            f'queue_size: 0\n'
            f'require_upfront_kudos: false\n'
            f'max_power: 16\n'
            f'nsfw: false\n'
            f'censor_nsfw: true\n'
            f'allow_img2img: true\n'
            f'allow_painting: false\n'
            f'allow_unsafe_ip: false\n'
            f'allow_post_processing: true\n'
            f'allow_controlnet: false\n'
            f'allow_lora: false\n'
            f'dynamic_models: false\n'
            f'models_to_load:\n'
            f'  - "stable_diffusion"\n'
            f'forms:\n'
            f'  - "caption"\n'
            f'  - "nsfw"\n'
        )
        written["AI-Horde-Worker"] = str(cfg_1)

    if HORDE_REGEN_WORKER_DIR.exists():
        cfg_2 = HORDE_REGEN_WORKER_DIR / "bridgeData.yaml"
        cfg_2.write_text(
            f'# Auto-generated by DAXDA AI Horde Art Bridge (SFW-Hardened reGen Image Worker)\n'
            f'horde_url: "https://aihorde.net"\n'
            f'worker_name: "{worker_name}-reGen"\n'
            f'api_key: "{api_key}"\n'
            f'max_threads: 1\n'
            f'queue_size: 0\n'
            f'max_power: 32\n'
            f'nsfw: false\n'
            f'censor_nsfw: true\n'
            f'allow_img2img: true\n'
            f'allow_painting: true\n'
            f'allow_unsafe_ip: false\n'
            f'allow_post_processing: true\n'
            f'allow_lora: false\n'
            f'models_to_load:\n'
            f'  - "AlbedoBase XL (SDXL)"\n'
        )
        written["horde-worker-reGen"] = str(cfg_2)

    return written


def build_generation_payload(
    prompt: str,
    negative_prompt: str = "",
    width: int = 512,
    height: int = 512,
    steps: int = 20,
    models: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Constructs an Academy-safe AI Horde v2 async image generation payload."""
    # AI Horde requires dimensions to be multiples of 64
    w64 = max(64, (width // 64) * 64)
    h64 = max(64, (height // 64) * 64)
    full_prompt = f"{prompt} ### {negative_prompt}".strip() if negative_prompt else prompt.strip()

    payload: Dict[str, Any] = {
        "prompt": full_prompt,
        "params": {
            "sampler_name": "k_euler_a",
            "cfg_scale": 7.0,
            "width": w64,
            "height": h64,
            "steps": steps,
            "karras": True,
            "n": 1,
        },
        "nsfw": False,
        "censor_nsfw": True,
        "trusted_workers": False,
        "slow_workers": True,
        "r2": True,
    }
    if models:
        payload["models"] = models
    return payload


def generate_art(
    prompt: str,
    negative_prompt: str = "",
    output_name: str = "daxda_horde_art",
    width: int = 512,
    height: int = 512,
    steps: int = 20,
    models: Optional[List[str]] = None,
    max_wait_s: int = 90,
) -> Dict[str, Any]:
    """Submits a governed art job to AI Horde, polls completion, and saves image + SHA-256 receipt."""
    gate = screen_art_prompt(prompt)
    if not gate["allowed"]:
        raise PermissionError(f"DAXDA Guard blocked unsafe art prompt (risk={gate['risk_score']}).")

    GENERATED_ART_DIR.mkdir(parents=True, exist_ok=True)
    api_key = load_api_key()
    payload = build_generation_payload(
        prompt=prompt,
        negative_prompt=negative_prompt,
        width=width,
        height=height,
        steps=steps,
        models=models,
    )

    submit_res = _http_json(f"{HORDE_API_BASE}/generate/async", method="POST", payload=payload, api_key=api_key, timeout=20)
    job_id = submit_res.get("id")
    if not job_id:
        raise RuntimeError(f"AI Horde did not return a job ID: {submit_res}")

    t_start = time.monotonic()
    last_check: Dict[str, Any] = {}
    while (time.monotonic() - t_start) < max_wait_s:
        time.sleep(3.0)
        last_check = _http_json(f"{HORDE_API_BASE}/generate/check/{job_id}", api_key=api_key, timeout=15)
        if last_check.get("faulted"):
            raise RuntimeError(f"AI Horde generation faulted: {last_check}")
        if not last_check.get("is_possible", True):
            raise RuntimeError(f"Requested model/parameters currently have no available workers: {last_check}")
        if last_check.get("done"):
            break
    else:
        return {
            "status": "QUEUED_TIMEOUT",
            "job_id": job_id,
            "last_queue_state": last_check,
            "note": "Job is still queued on public Horde; set AI_HORDE_API_KEY in .env or increase --max-wait for priority.",
        }

    status_res = _http_json(f"{HORDE_API_BASE}/generate/status/{job_id}", api_key=api_key, timeout=25)
    generations = status_res.get("generations", [])
    if not generations:
        raise RuntimeError(f"AI Horde marked done but returned 0 generations: {status_res}")

    gen0 = generations[0]
    img_field = gen0.get("img", "")
    if img_field.startswith("http://") or img_field.startswith("https://"):
        req = urllib.request.Request(img_field, headers={"User-Agent": CLIENT_AGENT})
        with urllib.request.urlopen(req, timeout=30) as r:
            img_bytes = r.read()
    else:
        img_bytes = base64.b64decode(img_field)

    # Detect WebP vs PNG header
    ext = ".webp" if img_bytes[:4] == b"RIFF" and img_bytes[8:12] == b"WEBP" else ".png"
    img_path = GENERATED_ART_DIR / f"{output_name}{ext}"
    img_path.write_bytes(img_bytes)
    img_sha256 = hashlib.sha256(img_bytes).hexdigest()

    receipt = {
        "status": "COMPLETED",
        "job_id": job_id,
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "model_used": gen0.get("model"),
        "worker_name": gen0.get("worker_name"),
        "seed": gen0.get("seed"),
        "censored": bool(gen0.get("censored", False)),
        "kudos_cost": status_res.get("kudos"),
        "elapsed_seconds": round(time.monotonic() - t_start, 2),
        "image_path": str(img_path),
        "image_bytes": len(img_bytes),
        "image_sha256": img_sha256,
        "daxda_guard_risk_score": gate["risk_score"],
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    receipt_path = GENERATED_ART_DIR / f"{output_name}_receipt.json"
    receipt_path.write_text(json.dumps(receipt, indent=2))
    receipt["receipt_path"] = str(receipt_path)
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser(description="DAXDA AI Horde Art Generator & Worker Bridge")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Check live AI Horde network status, online models, and local worker repos")
    sub.add_parser("presets", help="List built-in Space Academy & DAXDA art generation presets")

    cfg_p = sub.add_parser("configure-worker", help="Generate SFW-hardened bridgeData.yaml for local AI Horde worker repos")
    cfg_p.add_argument("--name", default="DAXDA-Academy-Art-Worker", help="Unique AI Horde worker base name")

    gen_p = sub.add_parser("generate", help="Generate governed artwork via the AI Horde distributed GPU network")
    gen_p.add_argument("--preset", choices=sorted(ART_PRESETS.keys()), help="Use a curated Space Academy / DAXDA preset")
    gen_p.add_argument("--prompt", help="Custom art prompt (required if --preset not used)")
    gen_p.add_argument("--negative", default="blurry, watermark, low quality, text overlay", help="Negative prompt")
    gen_p.add_argument("--out", default="daxda_horde_art", help="Output filename stem under assets/generated_art/")
    gen_p.add_argument("--width", type=int, default=512, help="Width (multiple of 64)")
    gen_p.add_argument("--height", type=int, default=512, help="Height (multiple of 64)")
    gen_p.add_argument("--steps", type=int, default=20, help="Sampling steps")
    gen_p.add_argument("--model", action="append", help="Optional specific AI Horde model name(s)")
    gen_p.add_argument("--max-wait", type=int, default=90, help="Max seconds to wait for queue completion")

    args = parser.parse_args()

    if args.cmd == "status":
        print(json.dumps(get_horde_status(), indent=2))
    elif args.cmd == "presets":
        print(json.dumps(ART_PRESETS, indent=2))
    elif args.cmd == "configure-worker":
        written = write_worker_configs(worker_name=args.name)
        print(json.dumps({"status": "CONFIGURED", "files_written": written}, indent=2))
    elif args.cmd == "generate":
        if args.preset:
            p_info = ART_PRESETS[args.preset]
            prompt = args.prompt or p_info["prompt"]
            neg = p_info["negative_prompt"]
            out_stem = args.out if args.out != "daxda_horde_art" else args.preset
        else:
            if not args.prompt:
                parser.error("Provide either --preset or --prompt.")
            prompt = args.prompt
            neg = args.negative
            out_stem = args.out
        res = generate_art(
            prompt=prompt,
            negative_prompt=neg,
            output_name=out_stem,
            width=args.width,
            height=args.height,
            steps=args.steps,
            models=args.model,
            max_wait_s=args.max_wait,
        )
        print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
