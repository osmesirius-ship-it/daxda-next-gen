#!/usr/bin/env python3
"""
Negative-Control Regression Suite Against Prose-Audited V14 Claims
==================================================================
Proves that `verification_gate.py` deterministically catches and blocks EVERY
mathematical, dimensional, group-theoretic, astrophysical, and provenance
failure identified in the prose-generated V14 Unified Space Theory report,
while passing valid positive controls.
"""

from __future__ import annotations

from fractions import Fraction
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parents[2]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from verification_gate import (
    CliffordAlgebraVerifier,
    DIM_ACTION,
    DIM_ENERGY,
    DIM_ENERGY_DENSITY_4D,
    DIM_HBAR_C,
    DIM_LENGTH,
    Dimension,
    EMPTY_SHA256,
    VerificationReport,
    check_artifact_provenance,
    check_astrophysical_photon_visibility,
    check_dimensional_equality,
    check_lattice_memory_feasibility,
    check_lie_subgroup_embedding,
)


def run_v14_ust_audit() -> VerificationReport:
    """Run all V14 Unified Space Theory claims through the executable gate."""
    # Declared units from V14 Stage 2:
    # [Psi] = [M]^(1/2) [L]^(-5/2) [T]^(-1)
    # [F]   = [M]^(1/2) [L]^(-1/2) [T]^(-1)
    dim_psi = Dimension.parse(M=Fraction(1, 2), L=Fraction(-5, 2), T=-1)
    dim_f = Dimension.parse(M=Fraction(1, 2), L=Fraction(-1, 2), T=-1)
    dim_grad = DIM_LENGTH ** (-1)
    dim_d7x = DIM_LENGTH ** 7

    # 1. Part I.1.B & Stage 3: S = int L_UST d^7x vs Action [hbar]
    dim_l_ust_term1 = (DIM_HBAR_C / (DIM_LENGTH ** 5)) * dim_psi * (DIM_HBAR_C * dim_grad) * dim_psi
    c1 = check_dimensional_equality(
        "V14-DIM-01",
        "int L_UST_term1 d^7x",
        dim_l_ust_term1 * dim_d7x,
        "Action [hbar]",
        DIM_ACTION,
    )

    # 2. Change Ledger CL-01: E = (hbar*c / l_P^5) int <Psi~ nabla Psi>_0 d^7x vs Energy [J]
    dim_cl01 = (DIM_HBAR_C / (DIM_LENGTH ** 5)) * dim_psi * dim_grad * dim_psi * dim_d7x
    c2 = check_dimensional_equality(
        "V14-DIM-02",
        "CL-01 Energy Integral",
        dim_cl01,
        "Energy [Joules]",
        DIM_ENERGY,
    )

    # 3. Change Ledger CL-04: rho_vac = (hbar*c / (8 pi l_P^7)) (<F>_0^2 + lambda) vs 4D Energy density
    dim_cl04 = (DIM_HBAR_C / (DIM_LENGTH ** 7)) * (dim_f ** 2)
    c3 = check_dimensional_equality(
        "V14-DIM-03",
        "CL-04 rho_vac",
        dim_cl04,
        "4D Energy Density [J/m^3]",
        DIM_ENERGY_DENSITY_4D,
    )

    # 4. Algebraic grade check on CL-04: <F>_0 where F is a pure bivector (grade 2)
    c4 = CliffordAlgebraVerifier.check_grade_projection_nonempty(
        "V14-ALG-04",
        field_name="F_bivector",
        allowed_grades=[2],
        projected_grade=0,
    )

    # 5. Clifford signature vs Lorentzian wave operator Box_4 on R^{3,1} x K^3
    cl70 = CliffordAlgebraVerifier(p=7, q=0)
    c5 = cl70.check_manifold_wave_signature(
        "V14-SIG-05",
        required_positive_axes=6,
        required_negative_axes=1,
    )

    # 6. Lie group embedding: SU(3) x SU(2) x U(1) subset G2
    c6 = check_lie_subgroup_embedding(
        "V14-LIE-06",
        product_factors=["SU(3)", "SU(2)", "U(1)"],
        ambient_group="G2",
    )

    # 7. Lie group embedding: SU(3) x SU(2) x U(1) subset Spin(7)
    c7 = check_lie_subgroup_embedding(
        "V14-LIE-07",
        product_factors=["SU(3)", "SU(2)", "U(1)"],
        ambient_group="Spin(7)",
    )

    # 8. Astrophysical CTA test: 100 TeV (1e14 eV) photons from z = 1.5
    c8 = check_astrophysical_photon_visibility(
        "V14-ASTRO-08",
        e_obs_ev=1.0e14,
        z_source=1.5,
        max_optical_depth=10.0,
    )

    # 9. Computational Level 1 claim: 128^4 x 32^3 lattice of 128-component multivectors
    c9 = check_lattice_memory_feasibility(
        "V14-COMP-09",
        grid_shape=(128, 128, 128, 128, 32, 32, 32),
        components_per_site=128,
        bytes_per_component=8,
    )

    # 10. Artifact SHA-256 receipt check: e3b0c44... is SHA256("")
    direct_engine = WORKSPACE_ROOT / "daxda_engine" / "engine_v13_cl70.py"
    nested_engine = WORKSPACE_ROOT / "DAXDA-NEXTGEN" / "daxda-next-gen" / "daxda_engine" / "engine_v13_cl70.py"
    engine_path = direct_engine if direct_engine.exists() else nested_engine
    c10 = check_artifact_provenance(
        "V14-PROV-10",
        artifact_path=engine_path,
        claimed_sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    )

    # 11. Source-code implementation audit on engine_v13_cl70.py (even without the empty hash)
    c11 = check_artifact_provenance(
        "V14-PROV-11",
        artifact_path=engine_path,
        claimed_sha256=None,
        required_substrings=["geometric_product", "kaluza_klein", "lattice_pde"],
    )

    return VerificationReport(
        subject="V14 Unified Space Theory Prose Reconstruction (Negative-Control Suite)",
        checks=[c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11],
    )


# ---------------------------------------------------------------------------
# Pytest assertions
# ---------------------------------------------------------------------------

def test_v14_negative_controls_are_deterministically_blocked() -> None:
    report = run_v14_ust_audit()
    assert not report.all_passed
    assert report.verdict == "BLOCKED_FALSIFICATION_GATE_FAILED"
    # Every single one of the 11 V14 negative-control gates must fail!
    failed_ids = {c.gate_id for c in report.failed_checks()}
    expected_failed = {
        "V14-DIM-01",
        "V14-DIM-02",
        "V14-DIM-03",
        "V14-ALG-04",
        "V14-SIG-05",
        "V14-LIE-06",
        "V14-LIE-07",
        "V14-ASTRO-08",
        "V14-COMP-09",
        "V14-PROV-10",
        "V14-PROV-11",
    }
    assert failed_ids == expected_failed


def test_positive_controls_pass_cleanly() -> None:
    # 1. Canonical 7D Dirac action S = int (1/c) Psi_bar (hbar*c d_A - m0*c^2) Psi d^7x
    # With x^0 = c*t ([d^7x] = [L]^7) and [Psi] = [L]^-3:
    dim_psi_canonical = DIM_LENGTH ** (-3)
    dim_c = DIM_LENGTH / Dimension.parse(T=1)
    dim_l_7d_dirac = (Dimension.parse() / dim_c) * dim_psi_canonical * (DIM_HBAR_C * (DIM_LENGTH ** -1)) * dim_psi_canonical
    res_dim = check_dimensional_equality(
        "POS-DIM-01",
        "int L_7D_Dirac d^7x",
        dim_l_7d_dirac * (DIM_LENGTH ** 7),
        "Action [hbar]",
        DIM_ACTION,
    )
    assert res_dim.passed

    # 2. Valid Cl(7,0) pseudoscalar identity I_7^2 == -1 AND Lorentzian Cl(6,1) signature check
    cl70 = CliffordAlgebraVerifier(7, 0)
    assert cl70.pseudoscalar_square() == -1
    cl61 = CliffordAlgebraVerifier(6, 1)
    assert cl61.check_manifold_wave_signature("POS-SIG-02", 6, 1).passed

    # 3. Valid Lie embeddings: SU(3) subset G2 (rank 2 <= 2, dim 8 <= 14) and SM subset SU(5) / Spin(10)
    assert check_lie_subgroup_embedding("POS-LIE-03A", ["SU(3)"], "G2").passed
    assert check_lie_subgroup_embedding("POS-LIE-03B", ["SU(3)", "SU(2)", "U(1)"], "SU(5)").passed
    assert check_lie_subgroup_embedding("POS-LIE-03C", ["SU(3)", "SU(2)", "U(1)"], "Spin(10)").passed

    # 4. Valid CTA astrophysical visibility: 50 GeV (5e10 eV) at z = 0.5 is transparent (tau_gg < 1)
    astro_ok = check_astrophysical_photon_visibility("POS-ASTRO-04", e_obs_ev=5.0e10, z_source=0.5)
    assert astro_ok.passed
    assert astro_ok.details["tau_gamma_gamma"] < 1.0

    # 5. Valid provenance on verification_gate.py itself
    gate_file = HERE / "verification_gate.py"
    prov_ok = check_artifact_provenance(
        "POS-PROV-05",
        artifact_path=gate_file,
        required_substrings=["CliffordAlgebraVerifier", "compute_ebl_gamma_optical_depth"],
    )
    assert prov_ok.passed
    assert prov_ok.details["actual_sha256"] != EMPTY_SHA256


if __name__ == "__main__":
    rep = run_v14_ust_audit()
    print(f"Subject: {rep.subject}")
    print(f"Verdict: {rep.verdict} ({sum(c.passed for c in rep.checks)}/{len(rep.checks)} passed)\n")
    for chk in rep.checks:
        print(f"  [{chk.gate_id}] {chk.summary}")
