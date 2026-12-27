# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Next-Gen Engine: Unified Theory of Space Navigation & Communication Core
==============================================================================
Grounded aerospace signal-processing, delay-tolerant waypoint navigation, and
risk/uncertainty-penalized decision mechanics originated by Nicole Bess:

  1. Phase Coherence & Array Lock (NCI & CPC):
     Vector order-parameter coherence R = |sum(A_k * e^(i*phi_k))| / sum(A_k) in [0, 1]
     and cross-channel phase-lock condition Delta_phi = 2*pi*k for deep-space antenna
     arrays, optical comms links, and oscillator synchronization.

  2. Inverse-Square & Doppler Frequency Alignment (FAF):
     Combines carrier frequency matching (Doppler compensation), phase alignment
     cos(Delta_phi), and inverse-square / attenuation link loss 1 / (d^2 + eps).

  3. Persistent Space Waypoint Function W(t):
     Models asynchronous navigation beacons, cached relay packets, and persistent
     mission logs left across space-time with exponential staleness decay:
       W(t) = I * P * C * exp(-decay_rate * dt)

  4. Risk- & Uncertainty-Penalized Decision Dynamics D(a, t):
     Ranks candidate autonomous maneuvers by subtracting explicit Risk (r_a) and
     Uncertainty (u_a) penalties from verified telemetry/waypoint utility.
"""

from __future__ import annotations
from dataclasses import dataclass
import math
from typing import Dict, List, Tuple


@dataclass
class NormalizedSignalState:
    """Dimensionless normalized carrier/clock state z = (omega/omega_0)^2 * (amp/amp_0) + i*(dt/tau_0)."""
    omega_signal: float
    omega_ref: float
    amplitude: float
    amplitude_ref: float
    delta_t: float
    tau_coherence: float

    def compute(self) -> complex:
        if self.omega_ref == 0 or self.amplitude_ref == 0 or self.tau_coherence == 0:
            raise ValueError("Reference scales must be non-zero.")
        real_part = ((self.omega_signal / self.omega_ref) ** 2) * (self.amplitude / self.amplitude_ref)
        imag_part = self.delta_t / self.tau_coherence
        return complex(real_part, imag_part)

    def magnitude(self) -> float:
        return abs(self.compute())

    def phase(self) -> float:
        z = self.compute()
        return math.atan2(z.imag, z.real)


class PhaseCoherenceCalculator:
    """Wave interference, phased-array coherence (NCI), and cross-oscillator phase coupling (CPC)."""

    @staticmethod
    def compute_coherence_index(amplitudes: List[float], phases_rad: List[float]) -> float:
        """
        Computes normalized vector phase coherence in [0, 1]:
          1.0 = perfect constructive phase-lock (Delta_phi = 2*pi*k)
          0.0 = complete destructive cancellation.
        """
        if not amplitudes or len(amplitudes) != len(phases_rad):
            return 0.0
        sum_amp = sum(abs(a) for a in amplitudes)
        if sum_amp == 0.0:
            return 0.0
        real_sum = sum(a * math.cos(p) for a, p in zip(amplitudes, phases_rad))
        imag_sum = sum(a * math.sin(p) for a, p in zip(amplitudes, phases_rad))
        return max(0.0, min(1.0, math.hypot(real_sum, imag_sum) / sum_amp))

    @staticmethod
    def compute_phase_coupling(phases_a_rad: List[float], phases_b_rad: List[float]) -> float:
        """Mean resultant phase-locking value (PLV / CPC) in [0, 1] between two oscillator streams."""
        if not phases_a_rad or len(phases_a_rad) != len(phases_b_rad):
            return 0.0
        n = len(phases_a_rad)
        real_mean = sum(math.cos(pa - pb) for pa, pb in zip(phases_a_rad, phases_b_rad)) / n
        imag_mean = sum(math.sin(pa - pb) for pa, pb in zip(phases_a_rad, phases_b_rad)) / n
        return max(0.0, min(1.0, math.hypot(real_mean, imag_mean)))

    @staticmethod
    def interference_amplitude(amplitude: float, delta_phi_rad: float, offset_rad: float = 0.0) -> float:
        """I = A * cos(Delta_phi + theta): constructive at 2*pi*k, destructive at (2k+1)*pi."""
        return amplitude * math.cos(delta_phi_rad + offset_rad)


class FrequencyAlignmentCalculator:
    """Deep-space link alignment combining Doppler frequency tuning, phase lock, and distance loss."""

    @staticmethod
    def inverse_square_faf(amplitude: float, delta_phi_rad: float, distance_au: float, eps: float = 1e-6) -> float:
        """FAF = (A * cos(Delta_phi)) / (d^2 + eps) from original Unified Theory link formula."""
        if eps <= 0:
            raise ValueError("Stabilization constant eps must be positive.")
        return (amplitude * math.cos(delta_phi_rad)) / (distance_au * distance_au + eps)

    @staticmethod
    def normalized_link_faf(
        coherence: float,
        phase_coupling: float,
        omega_rx: float,
        omega_tx: float,
        bandwidth_sigma: float,
        phi_rx: float,
        phi_tx: float,
        distance: float,
        attenuation_lambda: float,
    ) -> float:
        """Normalized [0, 1] Frequency Alignment Factor across carrier Doppler, phase, and range."""
        s_freq = math.exp(-((omega_rx - omega_tx) ** 2) / (2.0 * (bandwidth_sigma ** 2)))
        s_phase = 0.5 * (1.0 + math.cos(phi_rx - phi_tx))
        s_dist = math.exp(-attenuation_lambda * max(0.0, distance))
        return max(0.0, min(1.0, coherence * phase_coupling * s_freq * s_phase * s_dist))


@dataclass
class SpaceWaypoint:
    """
    Persistent informational trace / navigation beacon placed at (x, y, z) at creation_time.
    Outlives the sender across comms blackouts while decaying exponentially as telemetry ages.
    """
    waypoint_id: str
    position_km: Tuple[float, float, float]
    creation_time_s: float
    information_quality: float
    persistence_factor: float
    causal_reach: float

    def strength(self, current_time_s: float, decay_rate_per_s: float) -> float:
        dt = max(0.0, current_time_s - self.creation_time_s)
        return (
            self.information_quality
            * self.persistence_factor
            * self.causal_reach
            * math.exp(-decay_rate_per_s * dt)
        )


class UnifiedNavigationDecisionEngine:
    """Evaluates candidate spacecraft/habitat actions with explicit risk & uncertainty penalties."""

    @staticmethod
    def score_action(
        signal_coherence: float,
        environmental_margin: float,
        memory_verification: float,
        waypoint_support: float,
        risk_score: float,
        uncertainty_score: float,
        weights: Dict[str, float] | None = None,
    ) -> float:
        w = weights or {
            "w_coherence": 1.0,
            "w_env": 1.0,
            "w_mem": 1.0,
            "w_waypoint": 1.0,
            "w_risk": 2.0,
            "w_uncertainty": 2.0,
        }
        positive = (
            w.get("w_coherence", 1.0) * signal_coherence
            + w.get("w_env", 1.0) * environmental_margin
            + w.get("w_mem", 1.0) * memory_verification
            + w.get("w_waypoint", 1.0) * waypoint_support
        )
        penalties = (
            w.get("w_risk", 2.0) * risk_score
            + w.get("w_uncertainty", 2.0) * uncertainty_score
        )
        return positive - penalties

    @classmethod
    def select_safest_aligned_action(
        cls, candidates: List[Dict[str, float | str]], weights: Dict[str, float] | None = None
    ) -> Tuple[Dict[str, float | str], float]:
        if not candidates:
            raise ValueError("Candidate action list cannot be empty.")
        best = candidates[0]
        best_score = -float("inf")
        for cand in candidates:
            sc = cls.score_action(
                signal_coherence=float(cand.get("coherence", 0.0)),
                environmental_margin=float(cand.get("env_margin", 0.0)),
                memory_verification=float(cand.get("memory", 0.0)),
                waypoint_support=float(cand.get("waypoint", 0.0)),
                risk_score=float(cand.get("risk", 0.0)),
                uncertainty_score=float(cand.get("uncertainty", 0.0)),
                weights=weights,
            )
            if sc > best_score:
                best_score = sc
                best = cand
        return best, best_score


# Restored from earlier history: daxda_engine.waveforms (and so app.py) imports these.
class NeuralCoherence:
    @staticmethod
    def compute_nci(amplitudes: List[float], phases: List[float]) -> float:
        """Computes NCI in [0, 1]."""
        if not amplitudes or len(amplitudes) != len(phases):
            return 0.0
        
        sum_amp = sum(amplitudes)
        if sum_amp == 0:
            return 0.0
        
        real_sum = sum(a * math.cos(p) for a, p in zip(amplitudes, phases))
        imag_sum = sum(a * math.sin(p) for a, p in zip(amplitudes, phases))
        
        vec_len = math.sqrt(real_sum**2 + imag_sum**2)
        nci = vec_len / sum_amp
        return max(0.0, min(1.0, nci))

    @staticmethod
    def compute_cpc(phases_a: List[float], phases_b: List[float]) -> float:
        """Computes Cognitive Phase Coupling (CPC) between two phase signals."""
        if not phases_a or len(phases_a) != len(phases_b):
            return 0.0
        
        n = len(phases_a)
        diffs = [pa - pb for pa, pb in zip(phases_a, phases_b)]
        real_mean = sum(math.cos(d) for d in diffs) / n
        imag_mean = sum(math.sin(d) for d in diffs) / n
        
        cpc = math.sqrt(real_mean**2 + imag_mean**2)
        return max(0.0, min(1.0, cpc))


class AlignmentCalculator:
    @staticmethod
    def compute_faf(
        nci: float,
        cpc: float,
        omega_s: float,
        omega_t: float,
        sigma_omega: float,
        phi_s: float,
        phi_t: float,
        d_e: float,
        lambda_e: float
    ) -> float:
        """Computes Frequency Alignment Formula (FAF) in [0, 1]."""
        s_f = math.exp(-((omega_s - omega_t) ** 2) / (2 * (sigma_omega ** 2)))
        s_phi = (1.0 + math.cos(phi_s - phi_t)) / 2.0
        s_e = math.exp(-lambda_e * d_e)
        
        faf = nci * cpc * s_f * s_phi * s_e
        return max(0.0, min(1.0, faf))
