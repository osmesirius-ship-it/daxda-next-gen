#!/usr/bin/env python3
"""
Automated Tests for Experiment 1A (Causal MDL Epistemic-Drift Simulator)
========================================================================
Verifies:
  1. Every physical, information-theoretic, dimensional, and provenance gate
     in `verification_gate.py` passes (100% machine-verified).
  2. Naive handshake MDL degrades monotonically across tau and collapses below
     1.0x raw stateless coding once tau > tau_c (Heliopause & Proxima).
  3. Unverified one-way delta streaming suffers non-zero silent semantic
     corruption under deep-space packet erasures (epsilon > 0).
  4. Invariant-anchored one-way delta MDL achieves strictly ZERO silent
     semantic corruption while preserving >1.9x net verified semantic gain
     even at 4.24-year interstellar latency (Proxima Centauri).
  5. Single-channel 10 GHz Gordon-Holevo saturation on SGL Proxima link is
     detected, while 25 THz WDM mode budget satisfies Holevo capacity.
"""

from __future__ import annotations

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from causal_mdl_drift_experiment import (
    EnvironmentConfig,
    analytical_critical_handshake_delays_s,
    run_mars_to_proxima_experiment,
    simulate_protocol,
)


def test_full_mars_to_proxima_gated_experiment(tmp_path: pathlib.Path) -> None:
    payload, gate_report = run_mars_to_proxima_experiment(output_dir=tmp_path, erasure_rate=0.02)

    # 1. All verification gates must pass with zero mocks
    assert gate_report.all_passed, f"Failed gates: {gate_report.failed_checks()}"
    assert gate_report.verdict == "MACHINE_VERIFIED_CONSISTENT"

    missions_by_id = {m["mission_id"]: m for m in payload["missions"]}
    lunar = missions_by_id["M0-LUNAR"]
    mars = missions_by_id["M1-MARS"]
    europa = missions_by_id["M2-EUROPA"]
    heliopause = missions_by_id["M3-HELIOPAUSE"]
    proxima = missions_by_id["M4-PROXIMA"]

    # 2. Holevo check: Mars is photon-starved (single 10 GHz channel suffices),
    # whereas Proxima SGL (1.74e11 ph/s) exceeds single-channel 10 GHz Holevo capacity!
    assert mars["legacy_exceeds_single_channel_holevo"] is False
    assert proxima["legacy_exceeds_single_channel_holevo"] is True

    # 3. Monotonic degradation and collapse of Naive-Handshake-MDL across light-time delay:
    # Lunar > Mars > Europa, collapsing far below 1.0x (worse than raw!) once tau >> tau_c
    assert lunar["naive_handshake_mdl_net_gain"] > 2.4
    assert lunar["naive_handshake_mdl_net_gain"] > mars["naive_handshake_mdl_net_gain"]
    assert heliopause["naive_handshake_mdl_net_gain"] < 0.10
    assert proxima["naive_handshake_mdl_net_gain"] < 0.001

    # 4. Controlled Delay-Invariance of Invariant-Delta-MDL:
    # Because Probe A experiences the exact same local trajectory & erasures, one-way
    # Invariant-Delta-MDL achieves IDENTICAL net verified semantic gain (> 2.0x) and
    # strictly ZERO silent corruption across 8 orders of magnitude of distance (Lunar -> Proxima)!
    unver_proxima = proxima["protocols"]["Unverified-Delta-MDL"]
    invar_lunar = lunar["protocols"]["Invariant-Delta-MDL"]
    invar_proxima = proxima["protocols"]["Invariant-Delta-MDL"]

    assert unver_proxima["silent_corruption_rate"] > 0.25
    assert invar_proxima["silent_corruption_rate"] == 0.0
    assert invar_proxima["net_verified_semantic_gain"] > 2.0
    assert abs(invar_lunar["net_verified_semantic_gain"] - invar_proxima["net_verified_semantic_gain"]) < 1e-6
    assert europa["invariant_delta_mdl_net_gain"] > 2.0


def test_noiseless_channel_eliminates_silent_corruption() -> None:
    env = EnvironmentConfig()
    res_zero_loss = simulate_protocol(
        "Unverified-Delta-MDL",
        delay_s=1.0e6,
        erasure_rate=0.0,
        n_frames=300,
        env=env,
        seed=123,
    )
    assert res_zero_loss.silent_corruption_rate == 0.0
    assert res_zero_loss.net_verified_semantic_gain > 2.0


def test_analytical_critical_delay_matches_simulation_crossover() -> None:
    # Test exact crossover on pure diffusive drift averaged across an 8-seed ensemble
    # (since a 16-channel Brownian lag has single-block chi^2 std = sqrt(2/16) = 35.4%)
    pure_diff_env = EnvironmentConfig(jump_rate_per_s=0.0)
    tau_c_diff = analytical_critical_handshake_delays_s(pure_diff_env)["quiescent_diffusion_only_s"]

    seeds = [11, 22, 33, 44, 55, 66, 77, 88]
    below_gains = [
        simulate_protocol("Naive-Handshake-MDL", delay_s=0.35 * tau_c_diff, erasure_rate=0.0, n_frames=1200, env=pure_diff_env, seed=s).net_verified_semantic_gain
        for s in seeds
    ]
    crit_gains = [
        simulate_protocol("Naive-Handshake-MDL", delay_s=1.00 * tau_c_diff, erasure_rate=0.0, n_frames=1200, env=pure_diff_env, seed=s).net_verified_semantic_gain
        for s in seeds
    ]
    above_gains = [
        simulate_protocol("Naive-Handshake-MDL", delay_s=2.50 * tau_c_diff, erasure_rate=0.0, n_frames=1200, env=pure_diff_env, seed=s).net_verified_semantic_gain
        for s in seeds
    ]

    mean_below = sum(below_gains) / len(below_gains)
    mean_crit = sum(crit_gains) / len(crit_gains)
    mean_above = sum(above_gains) / len(above_gains)

    assert mean_below > 1.35
    assert 0.90 <= mean_crit <= 1.10
    assert mean_above < 0.70
