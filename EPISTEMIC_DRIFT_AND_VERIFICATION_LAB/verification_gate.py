#!/usr/bin/env python3
"""
Executable Scientific Verification Gate
=======================================
Deterministic, zero-mock mathematical and physical falsification engine.

Enforces five machine-checked gates before any model or simulation result can
be marked VERIFIED:
  1. Exact rational SI dimensional algebra over Q^5: [M, L, T, Q, Theta].
  2. Clifford algebra Cl(p, q) blade arithmetic, grade-projection non-vanishing,
     and manifold/operator metric signature compatibility.
  3. Lie group / algebra embedding constraints (dimension AND Cartan rank).
  4. Physical & computational bounds:
       - First-principles Breit-Wheeler gamma-gamma EBL optical depth tau(E, z)
       - Lattice memory feasibility
       - Relativistic light-cone causality (t_rx - t_tx >= d / c)
       - Bosonic Holevo quantum channel capacity bound
       - Shannon-Gibbs KL divergence / code-length lower bound
  5. Cryptographic provenance (rejects SHA256("") and verifies real on-disk files).
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass, field
from fractions import Fraction
import hashlib
import math
import pathlib
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

import numpy as np


EMPTY_SHA256 = hashlib.sha256(b"").hexdigest()

# Exact / CODATA SI constants
C_LIGHT_M_S = 299_792_458.0
H_PLANCK_J_S = 6.62607015e-34
HBAR_J_S = H_PLANCK_J_S / (2.0 * math.pi)
EV_TO_J = 1.602176634e-19
M_ELECTRON_EV = 0.51099895000e6
SIGMA_THOMSON_M2 = 6.6524587321e-29
MPC_TO_M = 3.0856775814913673e22


@dataclass(frozen=True)
class GateCheckResult:
    gate_id: str
    passed: bool
    summary: str
    details: Dict[str, object] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# 1. Exact Rational SI Dimensional Algebra
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Dimension:
    """Exact physical dimension vector in [M, L, T, Q, Theta] over Q."""

    M: Fraction = Fraction(0)
    L: Fraction = Fraction(0)
    T: Fraction = Fraction(0)
    Q: Fraction = Fraction(0)
    Theta: Fraction = Fraction(0)

    @classmethod
    def parse(
        cls,
        M: int | Fraction = 0,
        L: int | Fraction = 0,
        T: int | Fraction = 0,
        Q: int | Fraction = 0,
        Theta: int | Fraction = 0,
    ) -> "Dimension":
        return cls(
            Fraction(M),
            Fraction(L),
            Fraction(T),
            Fraction(Q),
            Fraction(Theta),
        )

    def __mul__(self, other: "Dimension") -> "Dimension":
        return Dimension(
            self.M + other.M,
            self.L + other.L,
            self.T + other.T,
            self.Q + other.Q,
            self.Theta + other.Theta,
        )

    def __truediv__(self, other: "Dimension") -> "Dimension":
        return Dimension(
            self.M - other.M,
            self.L - other.L,
            self.T - other.T,
            self.Q - other.Q,
            self.Theta - other.Theta,
        )

    def __pow__(self, power: int | Fraction) -> "Dimension":
        p = Fraction(power)
        return Dimension(
            self.M * p,
            self.L * p,
            self.T * p,
            self.Q * p,
            self.Theta * p,
        )

    def is_dimensionless(self) -> bool:
        return (
            self.M == 0
            and self.L == 0
            and self.T == 0
            and self.Q == 0
            and self.Theta == 0
        )

    def format_si(self) -> str:
        axes = [
            ("M", self.M),
            ("L", self.L),
            ("T", self.T),
            ("Q", self.Q),
            ("Theta", self.Theta),
        ]
        parts = [f"[{name}]^{val}" for name, val in axes if val != 0]
        return " ".join(parts) if parts else "1 (dimensionless)"


DIM_ONE = Dimension.parse()
DIM_MASS = Dimension.parse(M=1)
DIM_LENGTH = Dimension.parse(L=1)
DIM_TIME = Dimension.parse(T=1)
DIM_CHARGE = Dimension.parse(Q=1)
DIM_TEMP = Dimension.parse(Theta=1)

DIM_VELOCITY = DIM_LENGTH / DIM_TIME
DIM_ACTION = DIM_MASS * (DIM_LENGTH ** 2) / DIM_TIME       # [hbar]
DIM_ENERGY = DIM_MASS * (DIM_LENGTH ** 2) / (DIM_TIME ** 2)  # [J]
DIM_ENERGY_DENSITY_4D = DIM_ENERGY / (DIM_LENGTH ** 3)     # [J/m^3] = [M][L]^-1[T]^-2
DIM_HBAR_C = DIM_ACTION * DIM_VELOCITY                     # [M][L]^3[T]^-2


def check_dimensional_equality(
    gate_id: str,
    lhs_name: str,
    lhs_dim: Dimension,
    rhs_name: str,
    rhs_dim: Dimension,
) -> GateCheckResult:
    passed = lhs_dim == rhs_dim
    residual = lhs_dim / rhs_dim
    return GateCheckResult(
        gate_id=gate_id,
        passed=passed,
        summary=(
            f"PASS: {lhs_name} == {rhs_name} ({lhs_dim.format_si()})"
            if passed
            else f"FAIL: {lhs_name} has {lhs_dim.format_si()}, expected {rhs_name} = {rhs_dim.format_si()} (mismatch factor: {residual.format_si()})"
        ),
        details={
            "lhs_name": lhs_name,
            "lhs_dim": lhs_dim.format_si(),
            "rhs_name": rhs_name,
            "rhs_dim": rhs_dim.format_si(),
            "residual_ratio": residual.format_si(),
        },
    )


# ---------------------------------------------------------------------------
# 2. Clifford Algebra Cl(p, q) & Differential Signature Verifier
# ---------------------------------------------------------------------------

class CliffordAlgebraVerifier:
    """Exact basis-blade arithmetic and signature verification for Cl(p, q)."""

    def __init__(self, p: int, q: int) -> None:
        if p < 0 or q < 0 or (p + q) == 0:
            raise ValueError("Cl(p, q) requires p >= 0, q >= 0, p + q >= 1.")
        self.p = p
        self.q = q
        self.n = p + q

    def generator_square(self, index_1based: int) -> int:
        if not (1 <= index_1based <= self.n):
            raise IndexError(f"Generator index {index_1based} out of 1..{self.n}")
        return 1 if index_1based <= self.p else -1

    def blade_product(self, mask_a: int, mask_b: int) -> Tuple[int, int]:
        """
        Multiply basis blade A and basis blade B represented as bitmasks.
        Returns (sign in {+1, -1}, result_bitmask).
        """
        sign = 1
        # Count anticommuting swaps to move bits of mask_b past higher bits of mask_a
        a_higher = mask_a >> 1
        b_scan = mask_b
        while b_scan:
            if b_scan & 1:
                swaps = a_higher.bit_count()
                if swaps & 1:
                    sign = -sign
            b_scan >>= 1
            a_higher >>= 1

        # Generator contractions where both masks share a bit
        overlap = mask_a & mask_b
        bit_idx = 1
        while overlap:
            if overlap & 1:
                if self.generator_square(bit_idx) < 0:
                    sign = -sign
            overlap >>= 1
            bit_idx += 1

        return sign, (mask_a ^ mask_b)

    def pseudoscalar_square(self) -> int:
        full_mask = (1 << self.n) - 1
        sign, res_mask = self.blade_product(full_mask, full_mask)
        assert res_mask == 0, "Pseudoscalar squared must be grade-0 scalar."
        return sign

    @staticmethod
    def check_grade_projection_nonempty(
        gate_id: str,
        field_name: str,
        allowed_grades: Iterable[int],
        projected_grade: int,
    ) -> GateCheckResult:
        grade_set: Set[int] = set(allowed_grades)
        passed = projected_grade in grade_set
        return GateCheckResult(
            gate_id=gate_id,
            passed=passed,
            summary=(
                f"PASS: <{field_name}>_{projected_grade} can be non-zero (field has grades {sorted(grade_set)})."
                if passed
                else f"FAIL: <{field_name}>_{projected_grade} is identically ZERO because {field_name} only contains grades {sorted(grade_set)}."
            ),
            details={
                "field_name": field_name,
                "allowed_grades": sorted(grade_set),
                "projected_grade": projected_grade,
            },
        )

    def check_manifold_wave_signature(
        self,
        gate_id: str,
        required_positive_axes: int,
        required_negative_axes: int,
    ) -> GateCheckResult:
        """
        Verify whether Cl(p, q) supports a real pseudo-Riemannian metric with
        `required_positive_axes` (+1) and `required_negative_axes` (-1)
        (up to overall (-,+,+,+) vs (+,-,-,-) sign convention).
        """
        direct_match = (self.p >= required_positive_axes and self.q >= required_negative_axes)
        flipped_match = (self.q >= required_positive_axes and self.p >= required_negative_axes)
        passed = direct_match or flipped_match
        return GateCheckResult(
            gate_id=gate_id,
            passed=passed,
            summary=(
                f"PASS: Cl({self.p},{self.q}) accommodates metric signature ({required_positive_axes}, {required_negative_axes})."
                if passed
                else (
                    f"FAIL: Cl({self.p},{self.q}) has signature ({self.p}+, {self.q}-) and CANNOT represent "
                    f"hyperbolic Lorentzian spacetime requiring ({required_positive_axes}, {required_negative_axes}) without complexification."
                )
            ),
            details={
                "cl_p": self.p,
                "cl_q": self.q,
                "required_positive": required_positive_axes,
                "required_negative": required_negative_axes,
            },
        )


# ---------------------------------------------------------------------------
# 3. Lie Group / Algebra Embedding Verifier
# ---------------------------------------------------------------------------

# Registry of compact Lie groups -> (dimension, Cartan rank)
LIE_GROUP_INVARIANTS: Dict[str, Tuple[int, int]] = {
    "U(1)": (1, 1),
    "SU(2)": (3, 1),
    "SU(3)": (8, 2),
    "SU(4)": (15, 3),
    "SU(5)": (24, 4),
    "SO(7)": (21, 3),
    "Spin(7)": (21, 3),
    "SO(8)": (28, 4),
    "Spin(8)": (28, 4),
    "SO(10)": (45, 5),
    "Spin(10)": (45, 5),
    "G2": (14, 2),
    "F4": (52, 4),
    "E6": (78, 6),
    "E7": (133, 7),
    "E8": (248, 8),
}


def check_lie_subgroup_embedding(
    gate_id: str,
    product_factors: Sequence[str],
    ambient_group: str,
) -> GateCheckResult:
    if ambient_group not in LIE_GROUP_INVARIANTS:
        raise KeyError(f"Unknown ambient Lie group: {ambient_group}")
    for g in product_factors:
        if g not in LIE_GROUP_INVARIANTS:
            raise KeyError(f"Unknown factor Lie group: {g}")

    sub_dim = sum(LIE_GROUP_INVARIANTS[g][0] for g in product_factors)
    sub_rank = sum(LIE_GROUP_INVARIANTS[g][1] for g in product_factors)
    amb_dim, amb_rank = LIE_GROUP_INVARIANTS[ambient_group]

    dim_ok = sub_dim <= amb_dim
    rank_ok = sub_rank <= amb_rank
    passed = dim_ok and rank_ok
    sub_label = " x ".join(product_factors)

    reasons = []
    if not dim_ok:
        reasons.append(f"dim({sub_label})={sub_dim} > dim({ambient_group})={amb_dim}")
    if not rank_ok:
        reasons.append(f"rank({sub_label})={sub_rank} > rank({ambient_group})={amb_rank}")

    return GateCheckResult(
        gate_id=gate_id,
        passed=passed,
        summary=(
            f"PASS: Necessary invariants satisfied for {sub_label} subset {ambient_group} (dim {sub_dim}<={amb_dim}, rank {sub_rank}<={amb_rank})."
            if passed
            else f"FAIL: Impossible Lie subgroup embedding {sub_label} subset {ambient_group}: {'; '.join(reasons)}."
        ),
        details={
            "subgroup": sub_label,
            "ambient_group": ambient_group,
            "subgroup_dim": sub_dim,
            "ambient_dim": amb_dim,
            "subgroup_rank": sub_rank,
            "ambient_rank": amb_rank,
        },
    )


# ---------------------------------------------------------------------------
# 4. Physical, Astrophysical, Computational & Information-Theoretic Bounds
# ---------------------------------------------------------------------------

def breit_wheeler_cross_section_m2(s_over_4me2: np.ndarray) -> np.ndarray:
    """
    Exact QED Breit-Wheeler pair-production cross section sigma(gamma + gamma -> e+ e-)
    as a function of x = E_gamma * epsilon * (1 - cos theta) / (2 m_e^2 c^4) >= 1.
    """
    out = np.zeros_like(s_over_4me2, dtype=float)
    mask = s_over_4me2 > 1.0
    if not np.any(mask):
        return out
    beta = np.sqrt(1.0 - 1.0 / s_over_4me2[mask])
    term1 = (1.0 - beta ** 2)
    term2 = (3.0 - beta ** 4) * np.log((1.0 + beta) / (1.0 - beta)) - 2.0 * beta * (2.0 - beta ** 2)
    out[mask] = (3.0 / 16.0) * SIGMA_THOMSON_M2 * term1 * term2
    return out


def compute_ebl_gamma_optical_depth(e_obs_ev: float, z_source: float) -> float:
    """
    First-principles cosmological pair-production optical depth tau_gg(E_obs, z)
    integrating the Breit-Wheeler QED cross section against a standard bimodal
    Extragalactic Background Light (COB optical/NIR + dust far-IR) + CMB photon field.

    Standard flat LambdaCDM parameters: H0 = 70 km/s/Mpc, Omega_m = 0.3, Omega_L = 0.7.
    """
    if z_source <= 0.0 or e_obs_ev <= 0.0:
        return 0.0

    h0_s_inv = (70.0 * 1000.0) / MPC_TO_M
    omega_m = 0.3
    omega_l = 0.7

    # Log-spaced background photon energies in comoving frame at z=0: 1e-4 eV (CMB) to 15 eV (UV)
    eps0 = np.geomspace(1.0e-4, 15.0, 240)  # eV
    d_ln_eps = float(np.log(eps0[1] / eps0[0]))

    # Standard local (z=0) EBL spectral intensity nu * I_nu [W / m^2 / sr]
    # converted via exact radiative relation: dn/d(ln eps) = (4 * pi / c) * (nu * I_nu) / (eps * EV_TO_J)
    # 1) Cosmic Optical/NIR Background (COB): peak ~12 nW/m^2/sr at 1.0 eV, width ~0.60 in ln(eps), Lyman cutoff >13.6 eV
    # 2) Cosmic Far-IR Dust Background (CIB): peak ~13 nW/m^2/sr at 0.012 eV (100 um), width ~0.65 in ln(eps)
    # 3) CMB Planck blackbody at T = 2.7255 K
    k_t_cmb_ev = 8.617333262e-5 * 2.7255
    hbar_c_ev_m = (HBAR_J_S * C_LIGHT_M_S) / EV_TO_J
    cmb_x = np.clip(eps0 / k_t_cmb_ev, 1e-6, 500.0)
    dn_dln_cmb = (1.0 / (math.pi ** 2 * (hbar_c_ev_m ** 3))) * (eps0 ** 3) / np.expm1(cmb_x)

    nu_inu_cob = 12.0e-9 * np.exp(-0.5 * (np.log(eps0 / 1.0) / 0.60) ** 2) * np.where(eps0 < 13.6, 1.0, 0.05)
    nu_inu_cib = 13.0e-9 * np.exp(-0.5 * (np.log(eps0 / 0.012) / 0.65) ** 2)
    dn_dln_ebl0 = ((4.0 * math.pi) / C_LIGHT_M_S) * (nu_inu_cob + nu_inu_cib) / (eps0 * EV_TO_J)

    z_grid = np.linspace(0.0, z_source, 80)
    dz = float(z_grid[1] - z_grid[0]) if len(z_grid) > 1 else 0.0

    # Angle average over mu = cos(theta) in [-1, 1); factor (1 - mu)/2
    mu_grid = np.linspace(-1.0, 0.98, 40)
    dmu = float(mu_grid[1] - mu_grid[0])
    one_minus_mu = 1.0 - mu_grid  # shape (M,)

    tau = 0.0
    me2 = M_ELECTRON_EV ** 2

    for z in z_grid:
        ez = math.sqrt(omega_m * ((1.0 + z) ** 3) + omega_l)
        dl_dz = C_LIGHT_M_S / (h0_s_inv * (1.0 + z) * ez)

        e_gamma_z = e_obs_ev * (1.0 + z)
        # CMB scales adiabatically in energy as (1+z) and density as (1+z)^3;
        # EBL proper density approximated with conservative comoving evolution (1+z)^1.8
        eps_cmb_z = eps0 * (1.0 + z)
        dn_cmb_z = dn_dln_cmb * ((1.0 + z) ** 3)
        dn_ebl_z = dn_dln_ebl0 * ((1.0 + z) ** 1.8)

        # Evaluate EBL interaction rate
        # x_ebl shape: (N_eps, N_mu)
        x_ebl = (e_gamma_z * eps0[:, None] * one_minus_mu[None, :]) / (2.0 * me2)
        sig_ebl = breit_wheeler_cross_section_m2(x_ebl)
        angle_avg_sig_ebl = 0.5 * np.sum(sig_ebl * one_minus_mu[None, :], axis=1) * dmu

        x_cmb = (e_gamma_z * eps_cmb_z[:, None] * one_minus_mu[None, :]) / (2.0 * me2)
        sig_cmb = breit_wheeler_cross_section_m2(x_cmb)
        angle_avg_sig_cmb = 0.5 * np.sum(sig_cmb * one_minus_mu[None, :], axis=1) * dmu

        inv_mfp_m = float(
            np.sum((dn_ebl_z * angle_avg_sig_ebl + dn_cmb_z * angle_avg_sig_cmb)) * d_ln_eps
        )
        tau += inv_mfp_m * dl_dz * dz

    return float(tau)


def check_astrophysical_photon_visibility(
    gate_id: str,
    e_obs_ev: float,
    z_source: float,
    max_optical_depth: float = 10.0,
) -> GateCheckResult:
    tau = compute_ebl_gamma_optical_depth(e_obs_ev, z_source)
    transmittance = math.exp(-tau) if tau < 700.0 else 0.0
    passed = tau <= max_optical_depth
    return GateCheckResult(
        gate_id=gate_id,
        passed=passed,
        summary=(
            f"PASS: Astrophysical gamma visibility feasible (tau_gg={tau:.2f} <= {max_optical_depth}, survival={transmittance:.3e})."
            if passed
            else (
                f"FAIL: Universe is OPAQUE to E={e_obs_ev:.2e} eV photons from z={z_source}: "
                f"QED pair-production optical depth tau_gg={tau:.1f} >> {max_optical_depth} (survival exp(-tau)={transmittance:.2e})."
            )
        ),
        details={
            "photon_energy_ev": e_obs_ev,
            "redshift_z": z_source,
            "tau_gamma_gamma": round(tau, 3),
            "survival_fraction": transmittance,
        },
    )


def check_lattice_memory_feasibility(
    gate_id: str,
    grid_shape: Sequence[int],
    components_per_site: int,
    bytes_per_component: int = 8,
    max_ram_bytes: int = int(64 * (1024 ** 3)),  # 64 GiB single-node default ceiling
) -> GateCheckResult:
    sites = 1
    for dim_n in grid_shape:
        sites *= int(dim_n)
    total_bytes = sites * int(components_per_site) * int(bytes_per_component)
    passed = total_bytes <= max_ram_bytes
    tib = total_bytes / float(1024 ** 4)
    pib = total_bytes / float(1024 ** 5)
    size_str = f"{pib:.2f} PiB" if pib >= 1.0 else (f"{tib:.2f} TiB" if tib >= 0.01 else f"{total_bytes / (1024**2):.2f} MiB")
    return GateCheckResult(
        gate_id=gate_id,
        passed=passed,
        summary=(
            f"PASS: Lattice {tuple(grid_shape)} x {components_per_site} fits memory budget ({size_str})."
            if passed
            else f"FAIL: Unverified lattice simulation claim {tuple(grid_shape)} x {components_per_site} requires {size_str} RAM for ONE state snapshot (budget {max_ram_bytes / (1024**3):.1f} GiB)."
        ),
        details={
            "grid_shape": list(grid_shape),
            "total_sites": sites,
            "total_bytes": total_bytes,
            "formatted_size": size_str,
        },
    )


def bosonic_holevo_capacity_bps(received_photons_per_s: float, optical_modes_per_s: float) -> float:
    """
    Exact single-polarization bosonic quantum channel capacity (Gordon-Holevo limit):
      C = M * [ (n_bar + 1) log2(n_bar + 1) - n_bar log2(n_bar) ]
    where n_bar = R_photons / M is mean photon occupation per temporal/spectral mode.
    """
    if received_photons_per_s <= 0.0 or optical_modes_per_s <= 0.0:
        return 0.0
    n_bar = received_photons_per_s / optical_modes_per_s
    if n_bar < 1e-12:
        # Asymptotic expansion for n_bar << 1: M * n_bar * log2(e / n_bar)
        return received_photons_per_s * math.log2(math.e / n_bar)
    g_n = (n_bar + 1.0) * math.log2(n_bar + 1.0) - n_bar * math.log2(n_bar)
    return optical_modes_per_s * g_n


def check_causal_and_channel_bounds(
    gate_id: str,
    distance_m: float,
    tx_to_rx_delay_s: float,
    claimed_physical_bps: float,
    received_photons_per_s: float,
    optical_modes_per_s: float,
) -> GateCheckResult:
    min_light_time_s = distance_m / C_LIGHT_M_S
    # Allow tiny float rounding tolerance (1e-9 relative)
    causal_ok = tx_to_rx_delay_s + 1e-9 * max(1.0, min_light_time_s) >= min_light_time_s
    holevo_max_bps = bosonic_holevo_capacity_bps(received_photons_per_s, optical_modes_per_s)
    capacity_ok = claimed_physical_bps <= holevo_max_bps * (1.0 + 1e-9)
    passed = causal_ok and capacity_ok

    reasons = []
    if not causal_ok:
        reasons.append(f"FTL violation: delay {tx_to_rx_delay_s:.4f}s < d/c={min_light_time_s:.4f}s")
    if not capacity_ok:
        reasons.append(f"Holevo violation: physical rate {claimed_physical_bps:.3e} bps > C_Holevo {holevo_max_bps:.3e} bps")

    return GateCheckResult(
        gate_id=gate_id,
        passed=passed,
        summary=(
            f"PASS: Link obeys relativistic causality (delay >= {min_light_time_s:.2f}s) and Holevo capacity ({claimed_physical_bps:.2e} <= {holevo_max_bps:.2e} bps)."
            if passed
            else f"FAIL: Physical communication bound violated: {'; '.join(reasons)}."
        ),
        details={
            "distance_m": distance_m,
            "min_light_time_s": min_light_time_s,
            "tx_to_rx_delay_s": tx_to_rx_delay_s,
            "claimed_physical_bps": claimed_physical_bps,
            "holevo_capacity_bps": holevo_max_bps,
        },
    )


def check_mdl_kl_lower_bound(
    gate_id: str,
    empirical_bits_per_sample: float,
    true_entropy_bits: float,
    kl_divergence_bits: float,
    tolerance_bits: float = 0.08,
) -> GateCheckResult:
    """
    Verify Shannon-Gibbs cross-entropy identity on simulated MDL code lengths:
      E_P[-log2 Q(X)] >= H(P) + D_KL(P || Q) >= H(P)
    (up to finite-sample Monte Carlo tolerance).
    """
    theoretical_cross_entropy = true_entropy_bits + kl_divergence_bits
    passed = (
        kl_divergence_bits >= -1e-9
        and empirical_bits_per_sample + tolerance_bits >= theoretical_cross_entropy
    )
    return GateCheckResult(
        gate_id=gate_id,
        passed=passed,
        summary=(
            f"PASS: MDL code length ({empirical_bits_per_sample:.3f} b) respects Shannon-Gibbs cross-entropy bound (H+KL = {theoretical_cross_entropy:.3f} b)."
            if passed
            else f"FAIL: Sub-Shannon code-length bug: {empirical_bits_per_sample:.3f} b < H+KL = {theoretical_cross_entropy:.3f} b."
        ),
        details={
            "empirical_bits_per_sample": empirical_bits_per_sample,
            "true_entropy_bits": true_entropy_bits,
            "kl_divergence_bits": kl_divergence_bits,
            "theoretical_cross_entropy_bits": theoretical_cross_entropy,
        },
    )


# ---------------------------------------------------------------------------
# 5. Cryptographic Provenance & Non-Empty Receipt Verifier
# ---------------------------------------------------------------------------

def compute_file_sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_artifact_provenance(
    gate_id: str,
    artifact_path: pathlib.Path,
    claimed_sha256: Optional[str] = None,
    required_substrings: Optional[Sequence[str]] = None,
) -> GateCheckResult:
    if claimed_sha256 is not None and claimed_sha256.lower() == EMPTY_SHA256:
        return GateCheckResult(
            gate_id=gate_id,
            passed=False,
            summary="FAIL: Claimed SHA-256 receipt equals SHA256('') (empty-string placeholder hash).",
            details={"claimed_sha256": claimed_sha256, "empty_sha256": EMPTY_SHA256},
        )

    if not artifact_path.is_file():
        return GateCheckResult(
            gate_id=gate_id,
            passed=False,
            summary=f"FAIL: Referenced artifact does not exist on disk: {artifact_path}",
            details={"artifact_path": str(artifact_path)},
        )

    actual_sha = compute_file_sha256(artifact_path)
    if actual_sha == EMPTY_SHA256:
        return GateCheckResult(
            gate_id=gate_id,
            passed=False,
            summary=f"FAIL: Artifact {artifact_path.name} is empty (0 bytes).",
            details={"artifact_path": str(artifact_path), "actual_sha256": actual_sha},
        )

    if claimed_sha256 is not None and actual_sha != claimed_sha256.lower():
        return GateCheckResult(
            gate_id=gate_id,
            passed=False,
            summary=f"FAIL: SHA-256 mismatch for {artifact_path.name}: claimed {claimed_sha256[:16]}..., actual {actual_sha[:16]}...",
            details={"claimed_sha256": claimed_sha256, "actual_sha256": actual_sha},
        )

    if required_substrings:
        text = artifact_path.read_text(encoding="utf-8", errors="replace")
        missing = [s for s in required_substrings if s not in text]
        if missing:
            return GateCheckResult(
                gate_id=gate_id,
                passed=False,
                summary=f"FAIL: Referenced source {artifact_path.name} lacks required implementation constructs: {missing}",
                details={"artifact_path": str(artifact_path), "missing_constructs": missing},
            )

    return GateCheckResult(
        gate_id=gate_id,
        passed=True,
        summary=f"PASS: Artifact {artifact_path.name} verified on disk (SHA-256={actual_sha[:16]}...).",
        details={"artifact_path": str(artifact_path), "actual_sha256": actual_sha},
    )


@dataclass
class VerificationReport:
    subject: str
    checks: List[GateCheckResult]

    @property
    def all_passed(self) -> bool:
        return len(self.checks) > 0 and all(c.passed for c in self.checks)

    @property
    def verdict(self) -> str:
        return "MACHINE_VERIFIED_CONSISTENT" if self.all_passed else "BLOCKED_FALSIFICATION_GATE_FAILED"

    def failed_checks(self) -> List[GateCheckResult]:
        return [c for c in self.checks if not c.passed]

    def to_dict(self) -> Dict[str, object]:
        return {
            "subject": self.subject,
            "verdict": self.verdict,
            "all_passed": self.all_passed,
            "passed_count": sum(1 for c in self.checks if c.passed),
            "total_count": len(self.checks),
            "checks": [dataclasses.asdict(c) for c in self.checks],
        }
