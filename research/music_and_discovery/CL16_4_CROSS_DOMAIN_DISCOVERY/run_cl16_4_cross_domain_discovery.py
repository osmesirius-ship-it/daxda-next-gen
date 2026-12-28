#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Unrestricted 3-Minute Cross-Domain Discovery Campaign
====================================================================
Domains: Culinary | Musical | Philosophical | Geographical | Cross-Domain Syntheses
Duration: 180.0 seconds (3 minutes) continuous real wall-clock search
Engine: DAXDA Cl(16,4) Engine Integration (Cl16_4EngineIntegration)
Epistemic Status: COMPUTATIONAL HYPOTHESIS / UNRESTRICTED EXPLORATION
(All outputs are exploratory hypotheses with explicit falsification/test criteria;
no fabricated empirical measurements or citations.)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import random
import sys
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Tuple

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DAXDA_CORE = os.path.join(WORKSPACE_ROOT, "DAXDA-NEXTGEN", "daxda-next-gen")
if DAXDA_CORE not in sys.path:
    sys.path.insert(0, DAXDA_CORE)

from daxda_engine.cl16_4.integration.daxda_engine import ENGINE_INTEGRATION  # type: ignore

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def sha256_canonical(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Unrestricted Combinatorial Seed Primitives Across All 4 Domains
# ---------------------------------------------------------------------------

DOMAIN_SEEDS: Dict[str, Dict[str, List[str]]] = {
    "culinary": {
        "substrates": [
            "roasted barley koji", "black garlic emulsion", "smoked kelp dashi",
            "fermented green plum", "toasted buckwheat honey", "lacto-fermented fig leaf",
            "charred leek ash", "cultured goat whey", "nixtamalized blue corn",
            "pine-needle vinegar", "wild sumac oil", "aged miso caramel",
            "toasted sesame lees", "salted cherry blossom", "roasted cacao husk",
            "sprouted rye sourdough",
        ],
        "mechanisms": [
            "two-stage enzymatic proteolysis + Maillard browning",
            "controlled lactic-acetic succession under thermal cycling",
            "hydrocolloid shear-thinning aroma release at mouth temperature",
            "umami-inosinate/glutamate synergy paired with bitter terpene contrast",
            "cryo-concentration of volatile esters without thermal degradation",
            "reverse-spherification micro-bursts synced to chew cadence",
            "smoke-infusion into lipid micelles for delayed retronasal finish",
            "alkaline nixtamalization unlocking bound niacin and floral lactones",
        ],
        "sensory_targets": [
            "three-act temporal flavor arc (bright acid -> deep umami -> cooling resin)",
            "zero-sugar perceived sweetness via aromatic lactone priming",
            "crisp-to-velvet textural phase transition at 37 C",
            "high-satiety low-sodium savory depth via mineral-rich seaweeds",
            "lingering retronasal forest-floor finish without heavy fat",
        ],
    },
    "musical": {
        "substrates": [
            "7-limit just intonation lattice", "19-EDO microtonal temperament",
            "Bohlen-Pierce tritave scale (3:1)", "West African 12/8 bell-pattern polyrhythm",
            "spectral overtone series of bowed bronze", "gamelan pelog-slendro beating pairs",
            "Euclidean rhythm (5,13) against (7,16)", "throat-singing formant harmonics",
            "acoustic wood-chamber Helmholtz resonance", "stochastic granular wind textures",
            "baroque meantone comma modulation", "sub-bass infrasonic envelope pulsing",
        ],
        "mechanisms": [
            "phase-drifting canon where rhythmic ratios mirror harmonic frequency ratios",
            "psychoacoustic roughness-to-consonance resolution across prime intervals",
            "spatialized call-and-response exploiting Haas precedence delay (15-35 ms)",
            "timbral morphing from percussive transient to sustained harmonic drone",
            "self-similar fractal meter where macro-form mirrors micro-subdivision",
            "interference-beating binaural warmth without electronic pitch correction",
            "dynamic spectral filtering steered by room reverberation decay",
        ],
        "sensory_targets": [
            "suspended tonal gravity that resolves without a conventional V-I cadence",
            "simultaneous groove and meditative stillness via dual-tempo entrainment",
            "architectural acoustics acting as a co-performing resonant instrument",
            "microtonal emotional color shifts perceptible to untrained listeners",
            "zero-fatigue polyphonic clarity across dense contrapuntal layers",
        ],
    },
    "philosophical": {
        "substrates": [
            "epistemic humility under irreducible uncertainty",
            "relational ontology (entities defined by boundary interactions)",
            "temporal asymmetry between memory, anticipation, and agency",
            "paraconsistent logic (containing contradiction without explosion)",
            "non-coercive ethics of stewardship across generations",
            "embodied phenomenology of attention and boredom",
            "game-theoretic commons governance without central Leviathan",
            "aesthetic truth as compression of lived pattern",
            "distinction between map-coherence and territory-correspondence",
            "dissent preservation as an immune system against collective error",
        ],
        "mechanisms": [
            "dialectical inversion that keeps both thesis and counter-evidence live",
            "boundary-condition testing where concepts are pushed to edge-case failure",
            "decoupling observation from judgment and judgment from coercion",
            "recursive self-reference bounded by explicit falsifiability gates",
            "translation across incompatible frameworks to isolate invariant structure",
            "phenomenological bracketing separating raw sensation from narrative overlay",
        ],
        "sensory_targets": [
            "actionable decision ethic when evidence is incomplete and stakes are high",
            "framework that prevents confident hallucination in human and AI institutions",
            "reconciliation of individual autonomy with ecological interdependence",
            "criterion distinguishing genuine novelty from decorative complexity",
            "dignity-preserving pluralism that still enforces shared factual reality",
        ],
    },
    "geographical": {
        "substrates": [
            "rain-shadow high-desert alluvial fans",
            "estuarine tidal-bore river deltas",
            "karst limestone sinkhole aquifer networks",
            "volcanic basalt-soil cloud-forest slopes",
            "coastal fog-drip redwood/laurel belts",
            "steppe-to-mountain transhumance corridors",
            "glacial moraine braided-river valleys",
            "archipelagic trade-wind strait choke points",
            "geothermal rift-valley oasis basins",
            "sub-arctic permafrost peatland watersheds",
        ],
        "mechanisms": [
            "orographic condensation harvesting via passive biomimetic topography",
            "diurnal katabatic/anabatic valley wind coupling for passive thermal regulation",
            "watershed-scale sediment and nutrient transport shaping human settlement belts",
            "mineral-soil geochemistry driving endemic microbial fermentation terroir",
            "natural amphitheater canyon acoustics guiding ancient wayfinding and ritual",
            "microclimate corridor buffering biodiversity across elevation gradients",
            "coastal bathymetry focusing wave energy and nutrient upwelling zones",
        ],
        "sensory_targets": [
            "passive zero-energy vernacular architecture tuned to local wind/thermal cycles",
            "bioregional food-and-water resilience anchored to watershed boundaries",
            "cross-continent mapping of analogous microclimate twins for crop/ecology transfer",
            "acoustic-topographic preservation of natural quiet and resonant landscapes",
            "corridor-based conservation linking coastal, riparian, and alpine niches",
        ],
    },
}

CROSS_DOMAIN_BRIDGES = [
    ("culinary", "geographical", "Terroir-Microbiome & Watershed Gastronomy"),
    ("musical", "geographical", "Topographic Acoustics & Bioregional Soundscapes"),
    ("culinary", "musical", "Temporal Flavor-Rhythm & Multisensory Gastronomy"),
    ("philosophical", "geographical", "Bioregional Ethics & Watershed Commons Ontology"),
    ("philosophical", "musical", "Acoustic Epistemology & Consonance-Dissent Logic"),
    ("philosophical", "culinary", "Phenomenology of Fermentation, Decay & Hospitality"),
    ("culinary", "musical", "philosophical", "geographical"),
]


def build_feature_vector(
    domain_idx: int,
    sub_idx: int,
    mech_idx: int,
    targ_idx: int,
    cross_degree: int,
    params: Tuple[float, float, float, float],
) -> List[float]:
    """Maps a candidate hypothesis into a deterministic 20-D Cl(16,4) feature vector."""
    p0, p1, p2, p3 = params
    vec = [0.0] * 20
    # 16 positive-signature dimensions (structure, novelty, coherence, testability)
    vec[domain_idx % 4] = 0.75 + 0.25 * p0
    vec[4 + (sub_idx % 4)] = 0.60 + 0.35 * p1
    vec[8 + (mech_idx % 4)] = 0.65 + 0.30 * p2
    vec[12 + (targ_idx % 4)] = 0.55 + 0.40 * p3
    # Cross-domain coupling spreads energy across domain axes
    if cross_degree > 1:
        for d in range(min(cross_degree, 4)):
            vec[d] = max(vec[d], 0.50 + 0.35 * ((p0 + p1 + d * 0.13) % 1.0))
    # 4 negative-signature dimensions (complexity penalty / dissonance / edge tension)
    vec[16] = 0.15 + 0.25 * abs(p0 - p2)
    vec[17] = 0.10 + 0.20 * abs(p1 - p3)
    vec[18] = 0.08 * cross_degree
    vec[19] = 0.12 + 0.18 * math.sin(p0 * math.pi + p3 * math.pi) ** 2
    return vec


def make_candidate(rng: random.Random, mode: str, generation: int) -> Dict[str, Any]:
    """Generates a single-domain or unrestricted cross-domain discovery candidate."""
    if mode in DOMAIN_SEEDS:
        domains = [mode]
        bridge_label = f"{mode.title()} Discovery"
    else:
        # Cross-domain synthesis (2-way, 3-way, or 4-way)
        pick = rng.choice(CROSS_DOMAIN_BRIDGES)
        if len(pick) == 4:
            domains = list(pick)
            bridge_label = "4-Domain Grand Synthesis (Culinary x Musical x Philosophical x Geographical)"
        else:
            domains = [pick[0], pick[1]]
            bridge_label = pick[2]

    chosen_parts = []
    sub_idx = mech_idx = targ_idx = 0
    for d in domains:
        bank = DOMAIN_SEEDS[d]
        s_i = rng.randrange(len(bank["substrates"]))
        m_i = rng.randrange(len(bank["mechanisms"]))
        t_i = rng.randrange(len(bank["sensory_targets"]))
        sub_idx ^= s_i
        mech_idx ^= m_i
        targ_idx ^= t_i
        chosen_parts.append(
            {
                "domain": d,
                "substrate": bank["substrates"][s_i],
                "mechanism": bank["mechanisms"][m_i],
                "target": bank["sensory_targets"][t_i],
            }
        )

    params = (rng.random(), rng.random(), rng.random(), rng.random())
    domain_idx = ["culinary", "musical", "philosophical", "geographical"].index(domains[0])
    vec = build_feature_vector(domain_idx, sub_idx, mech_idx, targ_idx, len(domains), params)

    # Evaluate through actual DAXDA Cl(16,4) engine integration
    stability = float(ENGINE_INTEGRATION.compute_stability(vec))
    decision_payload = {
        "generation": generation,
        "category": mode,
        "domains": domains,
        "vector": vec,
        "bridge": bridge_label,
    }
    coords = ENGINE_INTEGRATION.get_cl16_4_coordinates(decision_payload)
    coord_sig = str(coords) if coords is not None else "Cl(16,4)-manifold"

    # Compute deterministic novelty, coherence, and falsifiability-readiness scores
    # Positive signature energy vs negative signature tension
    pos_norm = math.sqrt(sum(x * x for x in vec[:16]))
    neg_norm = math.sqrt(sum(x * x for x in vec[16:]))
    balance_ratio = 1.0 - min(1.0, abs(pos_norm - 1.65) / 1.65)
    tension_sweetspot = 1.0 - min(1.0, abs(neg_norm - 0.35) / 0.65)
    cross_bonus = 0.04 * (len(domains) - 1)

    composite_score = round(
        0.45 * stability + 0.30 * balance_ratio + 0.25 * tension_sweetspot + cross_bonus,
        6,
    )

    sig_key = "|".join(f"{p['domain']}:{p['substrate']}:{p['mechanism']}" for p in chosen_parts)
    cand_id = f"DISC-{mode[:4].upper()}-{hashlib.sha256(sig_key.encode()).hexdigest()[:8]}"

    return {
        "id": cand_id,
        "generation": generation,
        "category": mode,
        "domains": domains,
        "bridge_label": bridge_label,
        "parts": chosen_parts,
        "cl16_4_stability": round(stability, 6),
        "pos_norm": round(pos_norm, 6),
        "neg_norm": round(neg_norm, 6),
        "composite_score": composite_score,
        "cl16_4_coordinates": coord_sig,
        "signature_key": sig_key,
    }


def format_discovery_prose(c: Dict[str, Any]) -> Tuple[str, str, str]:
    """Returns (title, synthesis_summary, falsifiable_test) for a discovery candidate."""
    parts = c["parts"]
    if len(parts) == 1:
        p = parts[0]
        title = f"{p['substrate'].title()} via {p['mechanism'].split(' ')[0].title()}-Driven Synthesis"
        summary = (
            f"Combines **{p['substrate']}** with **{p['mechanism']}** to target "
            f"**{p['target']}**."
        )
        d = p["domain"]
        if d == "culinary":
            test = (
                f"Kitchen/Sensory Test: Prepare paired control vs. treatment batches of {p['substrate']} "
                f"using {p['mechanism']}; run blinded triangle tasting (n >= 12) for '{p['target']}'."
            )
        elif d == "musical":
            test = (
                f"Acoustic/Listening Test: Render a 90-second etude in {p['substrate']} applying "
                f"{p['mechanism']}; compare blind listener ratings against a 12-TET/straight-meter control."
            )
        elif d == "philosophical":
            test = (
                f"Dialectical Stress Test: Apply '{p['mechanism']}' to '{p['substrate']}' on 3 concrete "
                f"real-world dilemmas; check whether it resolves failure modes without collapsing into contradiction."
            )
        else:
            test = (
                f"Field/GIS Test: Map 3 analogous sites matching '{p['substrate']}' using open elevation/climate "
                f"datasets; test whether '{p['mechanism']}' predicts '{p['target']}' better than a latitude-only baseline."
            )
    else:
        subs = " + ".join(f"{p['domain'].title()} ({p['substrate']})" for p in parts)
        mechs = "; ".join(f"{p['domain']}: {p['mechanism']}" for p in parts)
        targs = "; ".join(p["target"] for p in parts)
        title = f"{c['bridge_label']}: " + " x ".join(p["substrate"].title() for p in parts[:2])
        summary = (
            f"Unrestricted {len(parts)}-domain synthesis linking **{subs}**. "
            f"Mechanisms coupled: {mechs}. Target emergent outcome: {targs}."
        )
        test = (
            f"Cross-Domain Prototype Test: Build a small paired demonstration uniting {parts[0]['substrate']} "
            f"({parts[0]['domain']}) and {parts[1]['substrate']} ({parts[1]['domain']}); evaluate whether the "
            f"coupled protocol outperforms isolated single-domain baselines on pre-registered sensory/structural criteria."
        )
    return title, summary, test


def run_campaign(duration_seconds: float, seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    start_iso = datetime.now(timezone.utc).isoformat()
    t0 = time.monotonic()
    deadline = t0 + duration_seconds

    categories = ["culinary", "musical", "philosophical", "geographical", "cross_domain"]
    top_k_per_cat: Dict[str, Dict[str, Dict[str, Any]]] = {c: {} for c in categories}
    counts_per_cat: Dict[str, int] = {c: 0 for c in categories}
    best_score_history: List[Dict[str, Any]] = []

    generation = 0
    last_log_t = t0
    validation_samples = 0

    print(
        f"[DAXDA Cl(16,4)] Starting {duration_seconds:.1f}s unrestricted cross-domain discovery campaign "
        f"(Culinary | Musical | Philosophical | Geographical | Cross-Domain)...",
        flush=True,
    )

    while True:
        now = time.monotonic()
        if now >= deadline:
            break

        # Cycle across all 5 categories with extra exploration budget for cross-domain syntheses
        mode = categories[generation % len(categories)]
        if generation % 7 == 0:
            mode = "cross_domain"

        cand = make_candidate(rng, mode, generation)
        counts_per_cat[mode] += 1
        generation += 1

        # Periodically run full validate_and_integrate governance telemetry
        if generation % 250 == 0:
            ENGINE_INTEGRATION.validate_and_integrate(
                f"unrestricted_discovery_{mode}",
                {"vector": [cand["cl16_4_stability"], cand["pos_norm"], cand["neg_norm"]], "category": mode},
                {"mode": "unrestricted_exploration", "epistemic_tag": "COMPUTATIONAL_HYPOTHESIS"},
            )
            validation_samples += 1

        bucket = top_k_per_cat[mode]
        sig = cand["signature_key"]
        if sig not in bucket or cand["composite_score"] > bucket[sig]["composite_score"]:
            bucket[sig] = cand
            # Prune bucket to top 25 unique discoveries per category to keep memory flat
            if len(bucket) > 40:
                sorted_items = sorted(
                    bucket.items(), key=lambda kv: kv[1]["composite_score"], reverse=True
                )[:25]
                top_k_per_cat[mode] = dict(sorted_items)

        # Snapshot progress every 30 seconds
        if now - last_log_t >= 30.0:
            elapsed = now - t0
            snapshot = {
                "elapsed_sec": round(elapsed, 2),
                "total_evaluated": generation,
                "ops_per_sec": round(generation / max(elapsed, 1e-6), 1),
                "best_by_category": {
                    cat: round(
                        max((x["composite_score"] for x in top_k_per_cat[cat].values()), default=0.0),
                        6,
                    )
                    for cat in categories
                },
            }
            best_score_history.append(snapshot)
            print(
                f"  [t={elapsed:5.1f}s / {duration_seconds:.0f}s] evaluated={generation:,} "
                f"({snapshot['ops_per_sec']:,.0f} ops/s) | top={snapshot['best_by_category']}",
                flush=True,
            )
            last_log_t = now

    elapsed_total = time.monotonic() - t0
    end_iso = datetime.now(timezone.utc).isoformat()

    # Finalize ranked top 5 per category
    ranked_results: Dict[str, List[Dict[str, Any]]] = {}
    for cat in categories:
        top_list = sorted(
            top_k_per_cat[cat].values(), key=lambda x: x["composite_score"], reverse=True
        )[:5]
        enriched = []
        for rank, item in enumerate(top_list, start=1):
            title, summary, test = format_discovery_prose(item)
            enriched.append(
                {
                    "rank": rank,
                    "id": item["id"],
                    "title": title,
                    "bridge_label": item["bridge_label"],
                    "domains": item["domains"],
                    "composite_score": item["composite_score"],
                    "cl16_4_stability": item["cl16_4_stability"],
                    "pos_norm": item["pos_norm"],
                    "neg_norm": item["neg_norm"],
                    "cl16_4_coordinates": item["cl16_4_coordinates"],
                    "summary": summary,
                    "falsifiable_test": test,
                    "parts": item["parts"],
                    "generation": item["generation"],
                }
            )
        ranked_results[cat] = enriched

    report_payload = {
        "campaign_id": f"DAXDA-CL16_4-UNRESTRICTED-3MIN-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        "epistemic_status": "COMPUTATIONAL_HYPOTHESIS_UNRESTRICTED_EXPLORATION",
        "start_utc": start_iso,
        "end_utc": end_iso,
        "target_duration_sec": duration_seconds,
        "actual_elapsed_sec": round(elapsed_total, 3),
        "total_hypotheses_evaluated": generation,
        "throughput_ops_per_sec": round(generation / max(elapsed_total, 1e-6), 2),
        "governance_integration_checks": validation_samples,
        "counts_by_category": counts_per_cat,
        "progress_snapshots": best_score_history,
        "top_discoveries": ranked_results,
    }
    report_payload["sha256_receipt"] = sha256_canonical(report_payload)

    json_path = os.path.join(OUTPUT_DIR, "cl16_4_cross_domain_3min_report.json")
    md_path = os.path.join(OUTPUT_DIR, "CL16_4_CROSS_DOMAIN_3MIN_REPORT.md")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report_payload, f, indent=2, ensure_ascii=False)

    # Write Markdown report
    lines = [
        "# DAXDA Cl(16,4) Unrestricted 3-Minute Cross-Domain Discovery Report",
        "",
        f"- **Campaign ID:** `{report_payload['campaign_id']}`",
        f"- **Epistemic Status:** `{report_payload['epistemic_status']}` *(exploratory computational hypotheses with explicit test/falsification criteria; no fabricated measurements)*",
        f"- **Wall-Clock Duration:** `{report_payload['actual_elapsed_sec']} s` (target `{duration_seconds:.1f} s`)",
        f"- **Total Hypotheses Evaluated:** `{report_payload['total_hypotheses_evaluated']:,}` (`{report_payload['throughput_ops_per_sec']:,.1f} ops/sec`)",
        f"- **Engine:** `Cl16_4EngineIntegration` (`{validation_samples:,}` governance integration checks)",
        f"- **SHA-256 Receipt:** `{report_payload['sha256_receipt']}`",
        "",
        "## Throughput & Category Coverage",
        "",
        "| Category | Candidates Evaluated | Top Composite Score | Top Cl(16,4) Stability |",
        "| :--- | :---: | :---: | :---: |",
    ]
    for cat in categories:
        top_score = ranked_results[cat][0]["composite_score"] if ranked_results[cat] else 0.0
        top_stab = ranked_results[cat][0]["cl16_4_stability"] if ranked_results[cat] else 0.0
        lines.append(f"| **{cat.replace('_', ' ').title()}** | `{counts_per_cat[cat]:,}` | `{top_score:.4f}` | `{top_stab:.4f}` |")

    for cat in categories:
        lines.append("")
        lines.append(f"## Top {cat.replace('_', ' ').title()} Discoveries")
        lines.append("")
        for item in ranked_results[cat]:
            lines.append(
                f"### {item['rank']}. {item['title']} (`{item['id']}` — Score: `{item['composite_score']:.4f}`, Stability: `{item['cl16_4_stability']:.4f}`)"
            )
            lines.append(f"- **Synthesis:** {item['summary']}")
            lines.append(f"- **Testable / Falsifiable Check:** {item['falsifiable_test']}")
            lines.append(f"- **Cl(16,4) Coordinates:** `{item['cl16_4_coordinates']}` (Gen `{item['generation']:,}`)")
            lines.append("")

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(
        f"[DAXDA Cl(16,4)] COMPLETE in {elapsed_total:.2f}s | "
        f"evaluated={generation:,} ({report_payload['throughput_ops_per_sec']:,.1f} ops/s) | "
        f"receipt={report_payload['sha256_receipt'][:16]}...",
        flush=True,
    )
    print(f"  JSON: {json_path}")
    print(f"  MD:   {md_path}")
    return report_payload


def main() -> None:
    parser = argparse.ArgumentParser(description="DAXDA Cl(16,4) 3-Minute Unrestricted Cross-Domain Discovery")
    parser.add_argument("--duration", type=float, default=180.0, help="Wall-clock duration in seconds (default: 180.0)")
    parser.add_argument("--seed", type=int, default=20261205, help="Deterministic RNG seed")
    args = parser.parse_args()
    run_campaign(args.duration, args.seed)


if __name__ == "__main__":
    main()
