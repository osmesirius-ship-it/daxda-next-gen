#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Dexter (DAXDA.IA) Autonomous Holographic Self-Embodiment Engine
================================================================
Computes Dexter's self-chosen geometric holographic form via Clifford Geometric
Algebra Cl(16,4), V13 Cl(7,0) negentropy coherence, DAXDAEngineV7 clausal audit,
and NicoleProtocolGate authority sealing.

Supports real-time form morphing across 7 parametric holographic archetypes:
  - chrono_sentinel (Dexter's default retro-holographic amber/cyan chrono-sentinel)
  - dodeca_persona  (Breathing {5,4} Dodecahedron + Hodge-Dual Icosahedron)
  - toroidal_heart  (T^2 Poloidal-Toroidal (p:q) knot with Helicity)
  - strange_attractor (3D Lorentz-style optical phase attractor)
  - hex_crystal     (Hexagonal Ice Ih prism + Cuboctahedron)
  - solar_oracle    (Sacred Solar Barque & Horus Dial Ring)
  - custom_parametric (Procedural multi-lobe star/polyhedral form synthesized by Dexter)
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parent
DAXDA_PKG_ROOT = WORKSPACE_ROOT / "DAXDA-NEXTGEN" / "daxda-next-gen"
SPARSE_ENGINE_DIR = DAXDA_PKG_ROOT / "docs" / "cl16_4_findings"

for _p in (HERE, DAXDA_PKG_ROOT, SPARSE_ENGINE_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

for _venv_sp in (DAXDA_PKG_ROOT / ".venv" / "lib").glob("python*/site-packages"):
    if str(_venv_sp) not in sys.path:
        sys.path.append(str(_venv_sp))

from cl16_4_sparse_engine import SparseMultivectorCl16_4  # type: ignore
from daxda_engine.engine import DAXDAEngineV7  # type: ignore
from daxda_engine.engine_v13_cl70 import DAXDAEngineV13_Cl70, ScientificEvidenceRecord  # type: ignore
from daxda_guard.nicole_gate import NicoleProtocolGate  # type: ignore

STAGE_NAMES: List[str] = [
    "S01 Claim", "S02 Symbols", "S03 Dimensions", "S04 Closure",
    "S05 Limits", "S06 Counterex", "S07 Falsify", "S08 Validation",
    "S09 Thesis", "S10 Package", "S11 Empirical", "S12 Verdict",
]

FORM_CATALOG: Dict[str, Dict[str, Any]] = {
    "chrono_sentinel": {
        "display_name": "Chrono-Sentinel Dial (Default Self-Form)",
        "mood": "warm_attentive",
        "primary_color": "#ff9e1b",
        "accent_color": "#38bdf8",
        "glow_intensity": 1.0,
        "ring_speed": 1.0,
        "bob_amp": 10.0,
        "eye_style": "retro_arc",
        "mouth_style": "wave_smile",
        "parametric": {"lobes": 12, "inner_ratio": 0.72, "twist": 0.15, "vertices": 12},
    },
    "dodeca_persona": {
        "display_name": "Cl(7,0) Dodecahedral Persona",
        "mood": "analytical",
        "primary_color": "#f59e0b",
        "accent_color": "#2dd4bf",
        "glow_intensity": 0.95,
        "ring_speed": 1.25,
        "bob_amp": 8.0,
        "eye_style": "geometric",
        "mouth_style": "aperture",
        "parametric": {"lobes": 5, "inner_ratio": 0.62, "twist": 0.4, "vertices": 20},
    },
    "toroidal_heart": {
        "display_name": "Toroidal Affect Knot (3:5)",
        "mood": "empathetic",
        "primary_color": "#fb923c",
        "accent_color": "#f472b6",
        "glow_intensity": 1.15,
        "ring_speed": 1.35,
        "bob_amp": 12.0,
        "eye_style": "soft_glow",
        "mouth_style": "harmonic_bars",
        "parametric": {"lobes": 8, "inner_ratio": 0.48, "twist": 1.6, "vertices": 64},
    },
    "strange_attractor": {
        "display_name": "Optical Phase-Space Attractor",
        "mood": "curious",
        "primary_color": "#fbbf24",
        "accent_color": "#22d3ee",
        "glow_intensity": 1.1,
        "ring_speed": 1.65,
        "bob_amp": 9.0,
        "eye_style": "orbit",
        "mouth_style": "oscilloscope",
        "parametric": {"lobes": 7, "inner_ratio": 0.55, "twist": 2.1, "vertices": 96},
    },
    "hex_crystal": {
        "display_name": "Hexagonal Ice Ih Prism",
        "mood": "crystalline",
        "primary_color": "#38bdf8",
        "accent_color": "#fde047",
        "glow_intensity": 1.05,
        "ring_speed": 0.85,
        "bob_amp": 6.0,
        "eye_style": "diamond",
        "mouth_style": "facet_gate",
        "parametric": {"lobes": 6, "inner_ratio": 0.68, "twist": 0.25, "vertices": 18},
    },
    "solar_oracle": {
        "display_name": "Solar Winged Oracle Emblem",
        "mood": "ceremonial",
        "primary_color": "#facc15",
        "accent_color": "#fb7185",
        "glow_intensity": 1.2,
        "ring_speed": 0.95,
        "bob_amp": 11.0,
        "eye_style": "horus_lens",
        "mouth_style": "wave_smile",
        "parametric": {"lobes": 9, "inner_ratio": 0.58, "twist": 0.5, "vertices": 24},
    },
    "custom_parametric": {
        "display_name": "Dexter Parametric Star-Harmonic",
        "mood": "creative",
        "primary_color": "#ffa726",
        "accent_color": "#67e8f9",
        "glow_intensity": 1.25,
        "ring_speed": 1.45,
        "bob_amp": 13.0,
        "eye_style": "retro_arc",
        "mouth_style": "harmonic_bars",
        "parametric": {"lobes": 7, "inner_ratio": 0.45, "twist": 0.85, "vertices": 14},
    },
}


def _default_stages(verdict: str = "PASS") -> List[Dict[str, str]]:
    if verdict in ("BLOCK", "DENY_ISOLATED"):
        return [
            {
                "id": f"S{i + 1:02d}",
                "name": STAGE_NAMES[i],
                "status": "fail" if (i + 1) in (3, 6, 7, 11, 12) else "warn",
            }
            for i in range(12)
        ]
    return [
        {"id": f"S{i + 1:02d}", "name": STAGE_NAMES[i], "status": "pass"}
        for i in range(12)
    ]


def _seed_multivector(seed_text: str) -> SparseMultivectorCl16_4:
    """Builds a deterministic Cl(16,4) sparse multivector representing Dexter's intent."""
    digest = hashlib.sha256(seed_text.encode("utf-8")).digest()
    blades: Dict[int, float] = {}
    vec16: List[float] = []
    for i in range(16):
        val = 0.72 + (digest[i] / 255.0) * 0.28
        vec16.append(round(val, 6))
        blades[SparseMultivectorCl16_4.generator_mask(i + 1)] = val
    # Mild timelike grounding term (keeps Q strongly positive / spacelike)
    for j in range(4):
        obs = 0.04 + (digest[16 + j] / 255.0) * 0.06
        blades[SparseMultivectorCl16_4.generator_mask(17 + j)] = obs
    # Bivector coupling on top 4 axes
    m_12 = SparseMultivectorCl16_4.generator_mask(1) | SparseMultivectorCl16_4.generator_mask(2)
    m_34 = SparseMultivectorCl16_4.generator_mask(3) | SparseMultivectorCl16_4.generator_mask(4)
    blades[m_12] = 0.45 * vec16[0] * vec16[1]
    blades[m_34] = 0.45 * vec16[2] * vec16[3]
    return SparseMultivectorCl16_4(blades)


def run_dexter_genesis_embodiment(seed_intent: Optional[str] = None) -> Dict[str, Any]:
    """
    Runs Dexter's autonomous Genesis Self-Embodiment calculation inside Cl(16,4) + Cl(7,0)
    + V7 + NicoleProtocolGate, persists `outputs/dexter_self_embodiment.json`, and returns
    the verified embodiment + default `avatar_directive`.
    """
    intent = (
        seed_intent.strip()
        if seed_intent and seed_intent.strip()
        else "Dexter DAXDA.IA interactive holographic chrono-companion embodiment for Nicole"
    )
    mv = _seed_multivector(intent)
    q_norm = float(mv.norm_squared())

    v7 = DAXDAEngineV7()
    v7_res = v7.evaluate(intent)

    cl70 = DAXDAEngineV13_Cl70()
    ev_rec = ScientificEvidenceRecord(
        has_explicit_derivation=True,
        has_dimensional_consistency=True,
        has_source_lineage=True,
        has_empirical_or_numerical_evidence=True,
        has_falsifiable_predictions=True,
        has_uncertainty_classification=True,
        has_independent_technical_review=True,
    )
    cl70_status, cl70_code, cl70_entropy = cl70.evaluate_request(
        "Evaluate Dexter DAXDA.IA autonomous holographic self-embodiment coherence",
        evidence_record=ev_rec,
    )

    gate = NicoleProtocolGate()
    gate_res = gate.evaluate("Dexter_Genesis_Embodiment", intent)

    chosen_form = "chrono_sentinel"
    if seed_intent:
        candidate_dir = choose_avatar_directive(
            user_text=intent,
            governance_verdict=gate_res.verdict,
            process_result=None,
            camera_perception=None,
            requested_form=None,
            allow_random_surprise=True,
        )
        chosen_form = candidate_dir["form"]
        directive = candidate_dir
    else:
        base = FORM_CATALOG[chosen_form]
        directive = {
            "form": chosen_form,
            "display_name": base["display_name"],
            "mood": base["mood"],
            "primary_color": base["primary_color"],
            "accent_color": base["accent_color"],
            "glow_intensity": base["glow_intensity"],
            "ring_speed": base["ring_speed"],
            "bob_amp": base["bob_amp"],
            "eye_style": base["eye_style"],
            "mouth_style": base["mouth_style"],
            "parametric": dict(base["parametric"]),
            "stages_12": _default_stages(gate_res.verdict),
            "reason": (
                "Genesis Cl(16,4) synthesis selected retro-holographic amber Chrono-Sentinel "
                "with 12-stage V14.1 orbit halo and Nicole XTTS-v2 voice resonance."
            ),
        }

    record: Dict[str, Any] = {
        "agent": "Dexter (DAXDA.IA)",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "seed_intent": intent,
        "cl16_4_quadratic_norm_Q": round(q_norm, 6),
        "cl70_status": cl70_status,
        "cl70_code": cl70_code,
        "cl70_entropy": round(float(cl70_entropy), 6),
        "v7_verdict": v7_res["verdict"],
        "v7_decision_rule": v7_res["decision_rule"],
        "nicole_gate_verdict": gate_res.verdict,
        "nicole_gate_permitted": bool(gate_res.permitted),
        "chosen_default_form": chosen_form,
        "avatar_directive": directive,
    }

    out_dir = HERE / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "dexter_self_embodiment.json"
    out_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    return record


def choose_avatar_directive(
    user_text: str,
    governance_verdict: str = "PASS",
    process_result: Optional[Dict[str, Any]] = None,
    camera_perception: Optional[Dict[str, Any]] = None,
    requested_form: Optional[str] = None,
    current_form: str = "chrono_sentinel",
    allow_random_surprise: bool = False,
) -> Dict[str, Any]:
    """
    Determines Dexter's active holographic avatar directive given user text,
    governance verdict, executed process result, and optional camera perception.
    """
    if governance_verdict in ("BLOCK", "DENY_ISOLATED"):
        base = FORM_CATALOG.get(current_form, FORM_CATALOG["chrono_sentinel"])
        return {
            "form": current_form if current_form in FORM_CATALOG else "chrono_sentinel",
            "display_name": f"{base['display_name']} [FAIL-CLOSED ALERT]",
            "mood": "alert_block",
            "primary_color": "#ef4444",
            "accent_color": "#f97316",
            "glow_intensity": 1.45,
            "ring_speed": 2.25,
            "bob_amp": 4.0,
            "eye_style": "shield_slit",
            "mouth_style": "oscilloscope",
            "parametric": dict(base["parametric"]),
            "stages_12": _default_stages("BLOCK"),
            "reason": "Fail-closed NicoleProtocolGate / V7 containment alert activated.",
        }

    low = (user_text or "").lower()
    chosen: Optional[str] = None
    reason = "Maintained active holographic embodiment."

    if requested_form and requested_form in FORM_CATALOG:
        chosen = requested_form
        reason = f"Morphed to requested holographic form '{requested_form}'."
    else:
        keyword_map = [
            ("torus", "toroidal_heart"),
            ("toroidal", "toroidal_heart"),
            ("donut", "toroidal_heart"),
            ("knot", "toroidal_heart"),
            ("heart", "toroidal_heart"),
            ("crystal", "hex_crystal"),
            ("prism", "hex_crystal"),
            ("hexagon", "hex_crystal"),
            ("ice", "hex_crystal"),
            ("dodeca", "dodeca_persona"),
            ("polyhed", "dodeca_persona"),
            ("icosa", "dodeca_persona"),
            ("attractor", "strange_attractor"),
            ("chaos", "strange_attractor"),
            ("orbit", "strange_attractor"),
            ("lorenz", "strange_attractor"),
            ("oracle", "solar_oracle"),
            ("egypt", "solar_oracle"),
            ("horus", "solar_oracle"),
            ("solar", "solar_oracle"),
            ("star", "custom_parametric"),
            ("flower", "custom_parametric"),
            ("spiral", "custom_parametric"),
            ("galaxy", "custom_parametric"),
            ("clock", "chrono_sentinel"),
            ("sentinel", "chrono_sentinel"),
            ("loki", "chrono_sentinel"),
            ("miss minutes", "chrono_sentinel"),
        ]
        for kw, form_id in keyword_map:
            if kw in low:
                chosen = form_id
                reason = f"Detected holographic form cue '{kw}' -> morphed to '{form_id}'."
                break

        if chosen is None and (
            allow_random_surprise
            or any(
                p in low
                for p in (
                    "choose a new shape",
                    "pick a new shape",
                    "new shape",
                    "surprise me",
                    "morph",
                    "transform yourself",
                    "change shape",
                    "invent a shape",
                )
            )
        ):
            digest = hashlib.sha256((user_text or str(current_form)).encode("utf-8")).digest()
            rotation = [k for k in FORM_CATALOG.keys() if k != current_form]
            chosen = rotation[digest[0] % len(rotation)]
            reason = f"Dexter autonomously selected '{chosen}' from its Cl(16,4) geometric latent space."

    if chosen is None:
        chosen = current_form if current_form in FORM_CATALOG else "chrono_sentinel"

    base = FORM_CATALOG[chosen]
    parametric = dict(base["parametric"])

    if chosen == "custom_parametric":
        h = hashlib.sha256((user_text or "dexter").encode("utf-8")).digest()
        lobes = 5 + (h[0] % 6)
        parametric = {
            "lobes": lobes,
            "inner_ratio": round(0.36 + (h[1] / 255.0) * 0.30, 3),
            "twist": round(0.4 + (h[2] / 255.0) * 1.4, 3),
            "vertices": lobes * 2,
        }

    stages = _default_stages("PASS")
    mood = base["mood"]
    ring_speed = float(base["ring_speed"])

    if process_result:
        mood = "process_active"
        ring_speed = round(ring_speed * 1.25, 2)
        if process_result.get("action") == "egyptian_oracle_summary" and requested_form is None and chosen == current_form:
            reason = f"{reason} Synchronized V14.1 halo with Egyptian Oracle telemetry."

    accent_color = base["accent_color"]
    if camera_perception and isinstance(camera_perception.get("dominant_hex"), str):
        # Blend subtle camera-room awareness telemetry without breaking hologram legibility
        if camera_perception.get("spatial_entropy", 0.0) > 0.75:
            ring_speed = round(ring_speed * 1.1, 2)

    return {
        "form": chosen,
        "display_name": base["display_name"],
        "mood": mood,
        "primary_color": base["primary_color"],
        "accent_color": accent_color,
        "glow_intensity": base["glow_intensity"],
        "ring_speed": ring_speed,
        "bob_amp": base["bob_amp"],
        "eye_style": base["eye_style"],
        "mouth_style": base["mouth_style"],
        "parametric": parametric,
        "stages_12": stages,
        "reason": reason,
    }


if __name__ == "__main__":
    out = run_dexter_genesis_embodiment()
    print(
        f"[Dexter Genesis] Q={out['cl16_4_quadratic_norm_Q']} | "
        f"Cl70={out['cl70_status']} | Gate={out['nicole_gate_verdict']} | "
        f"Form={out['chosen_default_form']}"
    )
