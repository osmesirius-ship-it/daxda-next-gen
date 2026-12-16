# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Unit tests verifying DAXDA's optimized bitmask Cl(16,4) lookup, 64-bit SI unit gate,
and the head-to-head NASA vs. DAXDA calculation benchmark suite.
"""

from daxda_engine.cl16_4.combinatorics.cl_space import ClSpace
from tools.benchmark_nasa_vs_daxda_calculations import (
    benchmark_attitude_workload,
    benchmark_unit_safety_workload,
    benchmark_syndrome_isolation,
    benchmark_mars_triage_manpower,
)


def test_cl16_4_bitmask_lookup_and_fast_neighbors():
    space = ClSpace(n=16, k=4)
    cfg = space.get_by_index(0)
    assert cfg is not None
    assert space.lookup_by_bitmask(cfg.bitmask) == cfg

    # Distance-1 neighbors in C(16,4): 1 self + 4 * 12 single swaps = 49 configs
    nbs_d1 = space.get_neighbors(cfg, distance=1)
    assert len(nbs_d1) == 49
    assert all(space.hamming_distance(cfg, other) <= 1 for other in nbs_d1)


def test_nasa_vs_daxda_benchmarks_verify_advantages():
    att = benchmark_attitude_workload(steps=5_000)
    assert att["euler_89_999deg_yaw_blowup_deg"] > 500.0
    assert abs(att["rotor_89_999deg_true_step_deg"] - 0.057296) < 0.001
    assert att["rotor_norm_residual"] < 1e-14
    assert att["speedup_vs_dcm_gram_schmidt"] > 1.2

    units = benchmark_unit_safety_workload(iterations=5_000)
    assert units["bare_float_silent_burn_errors"] == units["injected_mco_unit_faults"]
    assert units["daxda_faults_caught"].startswith(f"{units['injected_mco_unit_faults']}/")
    assert units["speedup_vs_dict_unit_wrapper"] > 2.0

    syn = benchmark_syndrome_isolation(queries=1_000)
    assert syn["exact_parity_verified"] is True
    assert syn["neighbor_recovery_speedup"] > 5.0
    assert syn["direct_syndrome_speedup_vs_scan"] > 20.0

    mars = benchmark_mars_triage_manpower(total_packets=500)
    assert mars["console_triage_manpower_reduction_pct"] == 94.0
