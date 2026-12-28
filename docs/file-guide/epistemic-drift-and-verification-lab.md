# File guide: EPISTEMIC_DRIFT_AND_VERIFICATION_LAB

Lab on epistemic drift and executable verification.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## EPISTEMIC_DRIFT_AND_VERIFICATION_LAB

| File | Description |
|---|---|
| [README.md](../../EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/README.md) | Epistemic Drift & Executable Verification Lab |
| [causal_mdl_drift_experiment.py](../../EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/causal_mdl_drift_experiment.py) | Experiment 1A: Epistemic Drift and Minimum-Bit Synchronization Across Deep-Space Delays |
| [test_causal_mdl_drift.py](../../EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/test_causal_mdl_drift.py) | Automated Tests for Experiment 1A (Causal MDL Epistemic-Drift Simulator) |
| [test_v14_negative_controls.py](../../EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/test_v14_negative_controls.py) | Negative-Control Regression Suite Against Prose-Audited V14 Claims |
| [verification_gate.py](../../EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/verification_gate.py) | Executable Scientific Verification Gate |

## EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/outputs

| File | Description |
|---|---|
| [exp1a_causal_mdl_results.json](../../EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/outputs/exp1a_causal_mdl_results.json) | JSON data with keys: experiment_id, environment, erasure_rate, ideal_zero_delay_ceiling_gain, analytical_critical_handshake_delay_ergodic_s,… |
| [exp1a_verification_receipt.json](../../EPISTEMIC_DRIFT_AND_VERIFICATION_LAB/outputs/exp1a_verification_receipt.json) | JSON data with keys: subject, verdict, all_passed, passed_count, total_count, checks… |
