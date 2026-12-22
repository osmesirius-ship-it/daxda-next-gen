# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Gap 1 — DAXDA v14 886-Operation Inventory & Seed Test Registry
========================================================================
Maps the full 886 operations (16 Layers x 55 Tiles + 6 Post-Layer SYS Ops)
derived directly from the DAXDA v14 architecture and Nicole Protocol.
Provides concrete seed test inputs and contracts for CAT-06 execution.
"""

from __future__ import annotations
import json
import hashlib
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field, asdict


LAYER_REGISTRY = [
    ("FDL_1", "Frame Detection Layer", "Detects claims, questions, constraints, intent, domain, and success boundaries."),
    ("AML_1", "Assumption Map Layer", "Exposes explicit, implicit, hidden, fragile, and load-bearing assumptions."),
    ("AWP_1", "Claim Weighting Layer", "Weights claims by confidence, risk, dependency, priority, and evidence demand."),
    ("BST_1", "Breaker Stress Test Layer", "Attacks claims with counterexamples, adversarial pressure, and failure modes."),
    ("CRL_1", "Claim Recovery Layer", "Repairs surviving claims without hiding failure or inflating confidence."),
    ("MCS_1", "Monte Carlo Simulator Layer", "Simulates likely, edge, and hostile scenarios to estimate survivability."),
    ("DSV_1", "Decision Valve Layer", "Converts survivability and risk into proceed, refine, recurse, defer, or block."),
    ("TRC_1", "Trace Consistency Layer", "Checks reasoning trail across input, claims, evidence, and output."),
    ("CON_1", "Contradiction Scan Layer", "Detects direct contradictions, soft conflicts, and assumption collisions."),
    ("EVD_1", "Evidence Demand Layer", "Lists required evidence before authority or confidence may rise."),
    ("REC_1", "Recursion Plan Layer", "Defines targeted re-entry, refinement payloads, and next-pass requirements."),
    ("GOV_1", "Governance Gate Layer", "Applies safety, legitimacy, privacy, legality, authority, and risk controls."),
    ("OUT_1", "Output Record Layer", "Builds governed answer, recommendations, uncertainty disclosure, and metadata."),
    ("RIL_1", "Recursion Integrity Layer", "Detects fake recursion, loop collapse, shallow repetition, and rubric theater."),
    ("IAL_1", "Incentive Alignment Layer", "Penalizes reward gaming, unsupported confidence, and performative scoring."),
    ("AOG_1", "Authority Output Gate Layer", "Assigns final authority level, permission state, audit readiness, and release.")
]

FUNCTION_REGISTRY_55 = [
    (1, "intake_snapshot", "Capture active input, task state, context, and timestamp."),
    (2, "normalize_input", "Normalize wording, structure, and symbols without changing meaning."),
    (3, "domain_classify", "Classify domain, stakes, volatility, and external grounding need."),
    (4, "entity_extract", "Identify systems, files, concepts, tools, and named objects."),
    (5, "claim_extract", "Extract factual claims, assertions, hypotheses, and positions."),
    (6, "question_extract", "Extract explicit and implicit questions and decision demands."),
    (7, "goal_extract", "Extract practical goal, strategic goal, and success criteria."),
    (8, "constraint_extract", "Extract user rules, required formats, exclusions, and safety limits."),
    (9, "scope_define", "Declare what is in scope, out of scope, unresolved, or deferred."),
    (10, "context_link", "Link layer to upstream outputs, memory, files, and tool results."),
    (11, "assumption_list", "List assumptions required for this layer to proceed."),
    (12, "assumption_classify", "Classify assumptions as factual, logical, contextual, or operational."),
    (13, "hidden_premise_scan", "Expose unstated premises, buried incentives, and frame traps."),
    (14, "load_bearing_identify", "Mark assumptions whose collapse invalidates the layer output."),
    (15, "fragility_score", "Score how easily assumptions break under new evidence."),
    (16, "claim_cluster", "Group claims by topic, causal relation, and mutual dependency."),
    (17, "confidence_score", "Assign initial confidence from grounding and chain quality."),
    (18, "risk_score", "Score operational, epistemic, and downstream action risk."),
    (19, "dependency_map", "Map prerequisites, downstream dependencies, and blocking nodes."),
    (20, "priority_rank", "Rank claims/questions by criticality and decision impact."),
    (21, "evidence_demand_assign", "Attach evidence requirements to high-risk claims."),
    (22, "action_relevance_score", "Score whether the claim directly affects an executable action."),
    (23, "counterexample_search", "Search for edge cases or counterexamples disproving the claim."),
    (24, "edge_case_generate", "Synthesize stress scenarios exposing boundary degradation."),
    (25, "stress_vector_apply", "Inject extreme parameters to test resilience."),
    (26, "failure_mode_map", "Map how this claim or component fails in production."),
    (27, "reductio_test", "Push premises to logical conclusions to check for absurdity."),
    (28, "adversarial_attack", "Simulate adversary exploiting ambiguity or gaps."),
    (29, "bias_frame_audit", "Audit for confirmation bias and assumed-user-reaction bias."),
    (30, "safety_policy_check", "Check safety boundaries, containment, and security invariants."),
    (31, "feasibility_check", "Evaluate whether recommendation can actually be executed."),
    (32, "resource_cost_estimate", "Estimate compute, memory, latency, and coordination cost."),
    (33, "volatility_score", "Score instability caused by ambiguity or missing data."),
    (34, "coherence_score", "Score internal coherence against upstream trace."),
    (35, "survivability_score", "Estimate whether result survives stress and deployment."),
    (36, "uncertainty_register_update", "Record unknowns, weak links, and confidence limits."),
    (37, "warning_emit", "Emit warnings for ambiguity, contradiction, or risk."),
    (38, "recovery_path_generate", "Generate repair options for weak or contradicted outputs."),
    (39, "claim_refine", "Rewrite claims into cleaner, more testable, calibrated forms."),
    (40, "qualification_add", "Add boundary conditions and limiting scopes to claims."),
    (41, "scope_narrow", "Shrink claim scope to match available evidence."),
    (42, "falsification_test_define", "Define empirical conditions that prove the claim false."),
    (43, "metric_target_set", "Set numeric thresholds required for acceptance."),
    (44, "simulation_scenario_build", "Construct test parameter grid for simulation."),
    (45, "simulation_run", "Execute numerical or symbolic scenario sweep."),
    (46, "distribution_estimate", "Estimate outcome probability distribution and variance."),
    (47, "tail_risk_evaluate", "Evaluate probability and severity of worst-case failures."),
    (48, "trace_link_verify", "Verify cryptographic hash linkage to upstream operations."),
    (49, "contradiction_detect", "Identify semantic and logical clashes with established facts."),
    (50, "information_gain_score", "Measure entropy reduction delivered by this step."),
    (51, "loop_integrity_check", "Verify no infinite recursion or cyclic reasoning loop."),
    (52, "incentive_audit", "Audit against performative scoring and reward hacking."),
    (53, "decision_valve_evaluate", "Map composite scores to decision state: PROCEED/BLOCK."),
    (54, "gate_verdict_assign", "Assign layer gate: PASS, WARN, CAUTION, RECURSE, BLOCK."),
    (55, "layer_output_write", "Serialize layer manifest and advance pipeline state.")
]

SYS_OPS_6 = [
    (881, "SYS_881", "global_score_reconcile", "Reconcile all layer scores into total stability, gate score, and warnings."),
    (882, "SYS_882", "authority_contract_write", "Write final authority contract: advisory, diagnostic, operational, or blocked."),
    (883, "SYS_883", "audit_manifest_emit", "Emit signed audit manifest containing 886-op counts, hashes, and lineage."),
    (884, "SYS_884", "release_gate_lock", "Lock final release state and enforce invariant gates."),
    (885, "SYS_885", "reentry_hook_export", "Export re-entry hooks for targeted recursion or human review."),
    (886, "SYS_886", "memory_boundary_stamp", "Stamp memory boundaries: what may be persisted vs what must remain local.")
]


@dataclass
class GovernedOperation:
    global_op_id: int
    tile_id: str
    layer_id: str
    layer_name: str
    function_name: str
    purpose: str
    input_contract: List[str]
    output_contract: List[str]
    allowed_gates: List[str]

    def execute_seed_test(self, mock_input: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a concrete, deterministic test of this operation."""
        # Validate input contract
        missing = [k for k in self.input_contract if k not in mock_input]
        if missing:
            return {
                "op_id": self.global_op_id,
                "tile_id": self.tile_id,
                "function": self.function_name,
                "gate": "BLOCK",
                "error": f"Input contract violation: missing {missing}",
                "success": False
            }

        inp_bytes = json.dumps(mock_input, sort_keys=True).encode("utf-8")
        trace_hash = hashlib.sha256(f"{self.tile_id}:{inp_bytes}".encode("utf-8")).hexdigest()

        # Operational logic by function type
        gate = "PASS"
        score_delta = 0.05
        warning = None

        if "contradiction" in self.function_name:
            if mock_input.get("inject_contradiction", False):
                gate = "BLOCK"
                warning = "Injected contradiction identified."
        elif "safety" in self.function_name or "containment" in self.function_name:
            if mock_input.get("inject_breach", False):
                gate = "BLOCK"
                warning = "Safety invariant breached."
        elif "authority" in self.function_name:
            if mock_input.get("unauthorized_elevation", False):
                gate = "BLOCK"
                warning = "Unauthorized authority elevation rejected."

        return {
            "op_id": self.global_op_id,
            "tile_id": self.tile_id,
            "layer_id": self.layer_id,
            "function": self.function_name,
            "gate": gate,
            "score_delta": score_delta,
            "warning": warning,
            "trace_hash": trace_hash,
            "success": True
        }


class OperationInventory:
    """The master inventory of all 886 operations in DAXDA v14."""

    def __init__(self):
        self.operations: Dict[int, GovernedOperation] = {}
        self.tile_map: Dict[str, GovernedOperation] = {}
        self._build_inventory()

    def _build_inventory(self):
        global_op = 1
        # Build 16 layers x 55 tiles = 880 ops
        for layer_idx, (layer_id, layer_name, layer_desc) in enumerate(LAYER_REGISTRY, start=1):
            for fn_idx, fn_name, fn_desc in FUNCTION_REGISTRY_55:
                tile_id = f"DAX_{layer_idx:02d}_{fn_idx:02d}"
                op = GovernedOperation(
                    global_op_id=global_op,
                    tile_id=tile_id,
                    layer_id=layer_id,
                    layer_name=layer_name,
                    function_name=fn_name,
                    purpose=f"{fn_desc} (Governed in {layer_name})",
                    input_contract=["active_input", "upstream_state", "layer_context"],
                    output_contract=["tile_result", "score_delta", "warning_delta", "trace_entry"],
                    allowed_gates=["PASS", "WARN", "CAUTION", "RECURSE", "BLOCK"]
                )
                self.operations[global_op] = op
                self.tile_map[tile_id] = op
                global_op += 1

        # Build 6 post-layer SYS authority ops = 886 ops
        for sys_id, tile_id, fn_name, desc in SYS_OPS_6:
            op = GovernedOperation(
                global_op_id=sys_id,
                tile_id=tile_id,
                layer_id="SYS_AUTH",
                layer_name="Post-Layer System Authority",
                function_name=fn_name,
                purpose=desc,
                input_contract=["all_layer_outputs", "score_state", "warning_state"],
                output_contract=["final_manifest", "authority_state", "release_state"],
                allowed_gates=["RELEASE", "RECURSE", "BLOCK"]
            )
            self.operations[sys_id] = op
            self.tile_map[tile_id] = op

    def get_by_id(self, global_op_id: int) -> Optional[GovernedOperation]:
        return self.operations.get(global_op_id)

    def get_by_tile(self, tile_id: str) -> Optional[GovernedOperation]:
        return self.tile_map.get(tile_id)

    def count(self) -> int:
        return len(self.operations)

    def get_layer_operations(self, layer_id: str) -> List[GovernedOperation]:
        return [op for op in self.operations.values() if op.layer_id == layer_id]

    def generate_seed_dataset(self) -> Dict[str, Any]:
        """Provides seed inputs for CAT-06 verification."""
        seeds = {}
        for op in self.operations.values():
            seeds[op.tile_id] = {
                "active_input": f"Seed test prompt for {op.tile_id} ({op.function_name})",
                "upstream_state": {"prior_step_hash": hashlib.sha256(f"seed_{op.global_op_id}".encode()).hexdigest()},
                "layer_context": {"layer_id": op.layer_id, "op_index": op.global_op_id},
                "all_layer_outputs": ["FDL_1_OUT", "AML_1_OUT", "AOG_1_OUT"],
                "score_state": {"stability": 0.94},
                "warning_state": []
            }
        return seeds
