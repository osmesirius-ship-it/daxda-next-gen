# Epistemic Drift & Executable Verification Lab

Self-contained verification instrument and causal deep-space synchronization simulation built without modifying any existing repository files.

## Contents

1. [`verification_gate.py`](./verification_gate.py) — Deterministic, zero-mock falsification gate enforcing:
   - Exact rational SI dimensional algebra over $\mathbb{Q}^5$: $[M, L, T, Q, \Theta]$
   - Clifford algebra $\mathcal{C}l(p, q)$ blade arithmetic, grade-projection non-vanishing, and pseudo-Riemannian wave-operator signature matching
   - Compact Lie group / algebra embedding checks (both generator dimension and Cartan maximal-torus rank)
   - First-principles Breit-Wheeler QED $\gamma + \gamma_{\text{EBL}} \to e^+ e^-$ cosmological optical-depth horizon $\tau_{\gamma\gamma}(E, z)$
   - Bosonic Gordon-Holevo quantum optical channel capacity and Shannon-Gibbs cross-entropy bounds
   - Real on-disk SHA-256 artifact provenance (blocking `SHA256("")` and missing constructs)

2. [`test_v14_negative_controls.py`](./test_v14_negative_controls.py) — Automated negative- and positive-control suite proving the executable gate deterministically blocks all 11 mathematical, physical, and provenance failures in the prose V14 Unified Space Theory report while passing valid physical controls.

3. [`causal_mdl_drift_experiment.py`](./causal_mdl_drift_experiment.py) — **Experiment 1A**: Replaces static `mdl_compression_factor` assumptions (`50x -> 1000x`) across Lunar ($1.3\text{ s}$) to Proxima Centauri ($4.24\text{ yr}$) light-time delays with a bit-accurate discrete-event simulation of two causally separated predictive agents under diffusive drift, Poisson regime shocks, and channel erasures.

4. [`test_causal_mdl_drift.py`](./test_causal_mdl_drift.py) — Automated verification suite validating physical bounds, analytical critical handshake delay $\tau_c$ crossover, Holevo single-channel vs. WDM saturation, and zero silent semantic corruption under `Invariant-Delta-MDL`.

## Reproducing All Checks

```bash
python3 -m pytest EPISTEMIC_DRIFT_AND_VERIFICATION_LAB -v
python3 EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/test_v14_negative_controls.py
python3 EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/causal_mdl_drift_experiment.py
```
