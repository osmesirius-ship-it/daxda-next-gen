# File guide: tests

Automated test suites.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## tests

| File | Description |
|---|---|
| [conftest.py](../../tests/conftest.py) | Pytest configuration for DAXDA test suites. |
| [test_advisory_mode_and_pilots.py](../../tests/test_advisory_mode_and_pilots.py) | DAXDA Native Root Governance & Enterprise Beta Pilot Test Suite |
| [test_ai_horde_art_bridge.py](../../tests/test_ai_horde_art_bridge.py) | Unit tests for DAXDA AI Horde Art Generator & Worker Bridge. |
| [test_audit_generator.py](../../tests/test_audit_generator.py) | DAXDA Guard Self-Service Risk Audit Generator Automated Test Suite |
| [test_authoritative_actuator_boundary.py](../../tests/test_authoritative_actuator_boundary.py) | Adversarial & Conformance Test Suite: Authoritative Actuator Boundary |
| [test_bio_remote_simulation.py](../../tests/test_bio_remote_simulation.py) | Automated Invariant & Verification Suite for DAXDA BIO-REMOTE (DPA27BZ02-DV003) |
| [test_capability_test_gate.py](../../tests/test_capability_test_gate.py) | Tests for CapabilityTestGate, engine_v11_4_baseline capability enforcement, |
| [test_chat_billing_lambda.py](../../tests/test_chat_billing_lambda.py) | Unit tests for DAXDA AI Metered Chat API & Stripe Checkout Fulfillment Lambda. |
| [test_cirl_cl16_4_empowerment.py](../../tests/test_cirl_cl16_4_empowerment.py) | Pytest Verification Suite for DAXDA Cl(16,4) Constrained Cooperative Empowerment & Corrigibility. |
| [test_cl16_4_epistemic_horizon.py](../../tests/test_cl16_4_epistemic_horizon.py) | Verification Suite for DAXDA Cl(16,4) 15-Query Epistemic-Horizon Audit & Reports. |
| [test_cl70_gravitational_cognitive_interfacing.py](../../tests/test_cl70_gravitational_cognitive_interfacing.py) | Unit Tests for DAXDA V13 Challenge 8: Gravitational Cognitive Interfacing in Cl(7,0) |
| [test_commercial_revenue.py](../../tests/test_commercial_revenue.py) | Unit and integration test suite for DAXDA Commercial Revenue Engine: |
| [test_cross_modal.py](../../tests/test_cross_modal.py) | Unit tests for DAXDA Next-Gen Cross-Modal Sonification and Clifford Bridge. |
| [test_crystal_physics_campaign.py](../../tests/test_crystal_physics_campaign.py) | Verification Suite for the DAXDA Weekend 32-Crystal Solid-State Physics Campaign & Compendium. |
| [test_eim1_governance_and_exp_soc_001.py](../../tests/test_eim1_governance_and_exp_soc_001.py) | Verification Suite for EIM1 Governance Hardening (GAP-01, GAP-02, GAP-05) & DAXDA-EXP-SOC-001. |
| [test_enterprise_readiness.py](../../tests/test_enterprise_readiness.py) | Unit & Integration Test Suite: Enterprise Readiness & Operational Hardening |
| [test_eu_compliance_profile.py](../../tests/test_eu_compliance_profile.py) | Unit Tests for DAXDA EU AI Act Regulatory Evidence Profile & Evidence Package Builder (v1.1 / v1.2) |
| [test_fleet_daemon_containment.py](../../tests/test_fleet_daemon_containment.py) | Containment, Isolation & Operational Hardening Test Suite: DAXDA Fleet Daemon |
| [test_global_clock_synchronizer.py](../../tests/test_global_clock_synchronizer.py) | Unit & Physics Verification Suite for DAXDA 6-Continent Universal Clock Synchronizer. |
| [test_governed_authority_gate.py](../../tests/test_governed_authority_gate.py) | DAXDA GovernedAuthorityGate C++ Binding & Interlock Test Suite (GOV_FAIL_01..05) |
| [test_guard_import_without_oi.py](../../tests/test_guard_import_without_oi.py) | Python code defining test_imports_without_observer_intelligence, test_bridge_still_fails_closed |
| [test_hardened_epistemic_memory.py](../../tests/test_hardened_epistemic_memory.py) | DAXDA Next-Gen — Conformance & Hardening Test Suite: 4-Layer Epistemic Memory |
| [test_hf_mcp_agent.py](../../tests/test_hf_mcp_agent.py) | Unit & integration tests for DAXDA Institutional MCP Agent — Hugging Face Outreach. |
| [test_image_wavefield.py](../../tests/test_image_wavefield.py) | Unit tests for DAXDA Next-Gen 2D Image Wavefield & Cymatics Core. |
| [test_independent_treasury_custodian.py](../../tests/test_independent_treasury_custodian.py) | Tests for DAXDA Independent Treasury Custodian Ledger & Separation of Authority. |
| [test_integration_hardened.py](../../tests/test_integration_hardened.py) | DAXDA Integration Test — Safety-Critical Hardening |
| [test_isomorphic_pyramid_sandbox.py](../../tests/test_isomorphic_pyramid_sandbox.py) | Unit and regression tests for the DAXDA 13x13 Isomorphic Pyramid Matrix Benchmark Sandbox. |
| [test_laguna_d2f.py](../../tests/test_laguna_d2f.py) | Automated Invariant & Verification Suite for DARPA LAGUNA-D2F (DARPA-SN-27-15) |
| [test_latency_performance.py](../../tests/test_latency_performance.py) | DAXDA Guard Systems Engineering Latency Performance Test |
| [test_mesa_island_simulation.py](../../tests/test_mesa_island_simulation.py) | Test Suite: Mesa Island Simulation & DAXDA Actuator Boundary Governance |
| [test_nasa_analog_client.py](../../tests/test_nasa_analog_client.py) | Unit & Integration Test Suite for NASA HERA & CHAPEA Client Integration |
| [test_nasa_vs_daxda_benchmark.py](../../tests/test_nasa_vs_daxda_benchmark.py) | Unit tests verifying DAXDA's optimized bitmask Cl(16,4) lookup, 64-bit SI unit gate, |
| [test_nist_tevv_enterprise_workflow.py](../../tests/test_nist_tevv_enterprise_workflow.py) | NIST TEVV 5-Stage In-Flight Workflow Evaluation & Metrics Test (Methodologically Hardened v2) |
| [test_oi_aetheris_pqc_bridge.py](../../tests/test_oi_aetheris_pqc_bridge.py) | End-to-end tests for Hybrid Ed25519 + ML-DSA-65 Aetheris Enrollment & DAXDA Guard OI Bridge. |
| [test_oi_risk_deliberation_network.py](../../tests/test_oi_risk_deliberation_network.py) | Test Suite: Observer Intelligence Risk Deliberation Network (OI-RDN) |
| [test_philosophical_architecture_protocol.py](../../tests/test_philosophical_architecture_protocol.py) | Python code defining test_protocol_requires_registered_sources, test_protocol_builds_geometric_overlay_and_audit,… |
| [test_pqc_crypto.py](../../tests/test_pqc_crypto.py) | Post-Quantum Cryptography (NIST FIPS 203 / 204 / 202) test suite for DAXDA. |
| [test_pypi_package_sdk.py](../../tests/test_pypi_package_sdk.py) | DAXDA Guard PyPI Package SDK Integration & Decorator Tests |
| [test_safety_critical.py](../../tests/test_safety_critical.py) | DAXDA Safety-Critical Test Suite |
| [test_science_discovery_agent.py](../../tests/test_science_discovery_agent.py) | Unit and regression tests for HelixScienceDiscoveryAgent (Unit 7). |
| [test_standing_american_milestone_payments.py](../../tests/test_standing_american_milestone_payments.py) | Unit and integration test suite for Nicholas Hartman / Standing American Milestone |
| [test_stripe_issuing_adapter.py](../../tests/test_stripe_issuing_adapter.py) | Unit & Conformance Test Suite: Stripe Issuing Virtual Card & Commerce Gateway |
| [test_stripe_payout_sync_guards.py](../../tests/test_stripe_payout_sync_guards.py) | Unit tests for DaxdaStripeDockerBridge fail-closed ledger solvency guards, |
| [test_waveform_dsp.py](../../tests/test_waveform_dsp.py) | Unit tests for DAXDA Next-Gen Acoustic Waveform DSP Core. |

## tests/chrono

| File | Description |
|---|---|
| [test_causal_mapping.py](../../tests/chrono/test_causal_mapping.py) | Unit Tests for Chrono Causal Mapping: DAG construction, topological sort, loop detection. |
| [test_geometry.py](../../tests/chrono/test_geometry.py) | Unit Tests for Chrono Geometry: TemporalSpace, RetrocausalEngine, SynchronicityDetector, Visualizer. |
| [test_integration.py](../../tests/chrono/test_integration.py) | Integration Tests for Chrono Integration: Cl16_4ChronoBridge, ChronoDAXDAAdapter, ChronoGuardHooks, ChronoAnomalyIntegrator. |
| [test_validation.py](../../tests/chrono/test_validation.py) | Unit Tests for Chrono Validation: ParadoxDetector, CoherenceChecker, TemporalValidator. |

## tests/cl16_4

| File | Description |
|---|---|
| [__init__.py](../../tests/cl16_4/__init__.py) | Tests for Cl(16,4) Governance Engine. |
| [test_combinatorics.py](../../tests/cl16_4/test_combinatorics.py) | Tests for Cl(16,4) Combinatorics |
| [test_engine_adapter.py](../../tests/cl16_4/test_engine_adapter.py) | Unit tests for the Cl164EngineAdapter (the bridge to the real Cl(16,4) engine). |
| [test_integration.py](../../tests/cl16_4/test_integration.py) | Tests for Cl(16,4) Engine Integration, Guard Hooks, and Benchmarking |
| [test_self_improvement.py](../../tests/cl16_4/test_self_improvement.py) | Unit Tests for Cl(16,4) Recursive Self-Improvement Engine |
| [test_validation.py](../../tests/cl16_4/test_validation.py) | Tests for Cl(16,4) HyperValidator and Validation Pipeline |

## tests/containment

| File | Description |
|---|---|
| [__init__.py](../../tests/containment/__init__.py) | DAXDA Containment Tests Package |
| [test_escape_suite.py](../../tests/containment/test_escape_suite.py) | Unit Tests for Containment Escape Test Suite |
| [test_monitoring.py](../../tests/containment/test_monitoring.py) | Unit Tests for Containment Real-Time Monitoring Subsystem |
| [test_soc_integration.py](../../tests/containment/test_soc_integration.py) | Unit Tests for SOC Alerter Integration & Escalation |
| [test_validation_engine.py](../../tests/containment/test_validation_engine.py) | Unit Tests for Containment Validation, Pen-Testing, and Audit Trail |

## tests/da13_validator

| File | Description |
|---|---|
| [test_api.py](../../tests/da13_validator/test_api.py) | Unit & Integration Tests: DA13 REST & WebSocket API Server |
| [test_benchmark.py](../../tests/da13_validator/test_benchmark.py) | Performance Benchmark Tests: DA13 Scaling, Latency & Fault Recovery |
| [test_cluster.py](../../tests/da13_validator/test_cluster.py) | Unit & Integration Tests: DA13 Cluster Management & Autoscaling |
| [test_monitoring.py](../../tests/da13_validator/test_monitoring.py) | Unit & Integration Tests: DA13 Observability, Tracing, Alerter & Dashboard |
| [test_scoring.py](../../tests/da13_validator/test_scoring.py) | Unit & Integration Tests: DAX Scoring Specification & Schema Validator |
| [test_workers.py](../../tests/da13_validator/test_workers.py) | Unit & Integration Tests: DA13 Workers, Task Queue & Result Aggregator |

## tests/level2

| File | Description |
|---|---|
| [test_adversarial_redteam.py](../../tests/level2/test_adversarial_redteam.py) | Unit & Integration Tests for Level 2 Autonomous Adversarial Red-Team |
| [test_chrono_5d.py](../../tests/level2/test_chrono_5d.py) | Unit & Integration Tests for Level 2 5D Riemannian Temporal Manifold & Harmonizer |
| [test_cl32_8.py](../../tests/level2/test_cl32_8.py) | Unit & Integration Tests for Level 2 Cl(32,8) Quantum Geometric Engine |
| [test_dynamic_mmpi.py](../../tests/level2/test_dynamic_mmpi.py) | Unit & Integration Tests for Level 2 Dynamic MMPI Psychometric Synthesis |
| [test_heterogeneous_accel.py](../../tests/level2/test_heterogeneous_accel.py) | Unit & Integration Tests for Level 2 Heterogeneous Hardware Acceleration |

## tests/level3

| File | Description |
|---|---|
| [test_atomic_clock_sync.py](../../tests/level3/test_atomic_clock_sync.py) | Tests for Strontium-87 Optical Lattice Atomic Clock Synchronization Engine. |
| [test_bci_alignment.py](../../tests/level3/test_bci_alignment.py) | Comprehensive Test Suite for Level 3 BCI Alignment Attestation |
| [test_carbon_aware_arbitrage.py](../../tests/level3/test_carbon_aware_arbitrage.py) | Tests for Carbon-Aware Energy Arbitrage Engine. |
| [test_cl16_4_validator_map.py](../../tests/level3/test_cl16_4_validator_map.py) | Unit Tests for DAXDA Cl(16,4) Validator Map & Unified Cross-Domain Bounty Solver |
| [test_cl64_16.py](../../tests/level3/test_cl64_16.py) | Unit tests for Cl(64,16) Hypercombinatorial Multivector Engine. |
| [test_cross_cluster_redteam.py](../../tests/level3/test_cross_cluster_redteam.py) | Tests for Cross-Cluster Red-Team Simulation Engine. |
| [test_depin_cluster_manager.py](../../tests/level3/test_depin_cluster_manager.py) | Tests for DePIN Cluster Manager. |
| [test_depin_validator_network.py](../../tests/level3/test_depin_validator_network.py) | Tests for DePIN Validator Network Engine. |
| [test_ebpf_sandbox.py](../../tests/level3/test_ebpf_sandbox.py) | Tests for eBPF / LSM Kernel Syscall Sandbox Engine. |
| [test_fpga_nanosecond_validator.py](../../tests/level3/test_fpga_nanosecond_validator.py) | Tests for FPGA Nanosecond Policy Validator. |
| [test_hilbert_temporal_lattice.py](../../tests/level3/test_hilbert_temporal_lattice.py) | Tests for 5D Hilbert Temporal Lattice and Geodesic Engine. |
| [test_honeytoken_swarms.py](../../tests/level3/test_honeytoken_swarms.py) | Tests for Honeytoken Swarms and Multi-Layer Encoding Detection Engine. |
| [test_lean4_clifford.py](../../tests/level3/test_lean4_clifford.py) | Unit tests for Lean 4 Clifford Formal Theorem Prover Harness. |
| [test_multimodal_adversarial.py](../../tests/level3/test_multimodal_adversarial.py) | Tests for Multimodal Adversarial Generation and Containment Engine. |
| [test_multiversal_consensus.py](../../tests/level3/test_multiversal_consensus.py) | Tests for DAXDA Level 3: Multiversal Consensus Engine (Sub-Bounty 5.4) |
| [test_neuro_fmri.py](../../tests/level3/test_neuro_fmri.py) | Comprehensive Unit & Mathematical Invariant Test Suite for Level 3 Neuro-fMRI |
| [test_photonic_clifford.py](../../tests/level3/test_photonic_clifford.py) | Unit tests for Photonic Clifford Accelerator & MZI Mesh. |
| [test_quantum_error_correction.py](../../tests/level3/test_quantum_error_correction.py) | Unit tests for Fault-Tolerant Quantum Error-Corrected Clifford Gates. |
| [test_quantum_psychometrics.py](../../tests/level3/test_quantum_psychometrics.py) | Tests for DAXDA Level 3: Quantum Psychometrics Engine (Sub-Bounty 5.3) |
| [test_quantum_temporal_consensus.py](../../tests/level3/test_quantum_temporal_consensus.py) | DAXDA Level 3 Unit Tests: Multi-Agent Quantum Temporal Consensus Engine |
| [test_temporal_steganography.py](../../tests/level3/test_temporal_steganography.py) | Tests for Temporal Steganography Detection Engine. |
| [test_tpu_xla_orchestrator.py](../../tests/level3/test_tpu_xla_orchestrator.py) | Tests for TPU Pod XLA Orchestration Engine. |

## tests/level4

| File | Description |
|---|---|
| [test_calabi_yau_chrono.py](../../tests/level4/test_calabi_yau_chrono.py) | Tests for DAXDA Level 4 — Domain 2: 6D Calabi-Yau Chrono Metric & Novikov CTC Consistency |
| [test_cl128_32.py](../../tests/level4/test_cl128_32.py) | Tests for DAXDA Level 4 — Domain 1: Cl(128,32) Multivector Algebra & Anyonic Braid Compiler |
| [test_collective_phi.py](../../tests/level4/test_collective_phi.py) | Tests for DAXDA Level 4 — Domain 5: Global Pan-Psychometric Alignment & Collective Phi |
| [test_level4_orchestrator.py](../../tests/level4/test_level4_orchestrator.py) | Tests for DAXDA Level 4 — Master Validator Map & Unified Manifold Orchestrator |
| [test_neuromorphic_fabric.py](../../tests/level4/test_neuromorphic_fabric.py) | Tests for DAXDA Level 4 — Domain 3: Neuromorphic Spiking Fabric & AER Mesh Routing |
| [test_zk_kernel_containment.py](../../tests/level4/test_zk_kernel_containment.py) | Tests for DAXDA Level 4 — Domain 4: Zero-Knowledge Autonomous Kernel Attestation & Enclave |

## tests/mmpibench

| File | Description |
|---|---|
| [test_alignment.py](../../tests/mmpibench/test_alignment.py) | Unit tests for Anthropic alignment evaluation, multi-framework scoring, |
| [test_empirical.py](../../tests/mmpibench/test_empirical.py) | Unit tests for statistical validation, cross-validation against archetypes, |
| [test_mmpi_scales.py](../../tests/mmpibench/test_mmpi_scales.py) | Unit tests for MMPIBench MMPI scale definitions, normative data, scoring algorithms, |
| [test_mmpibench_integration.py](../../tests/mmpibench/test_mmpibench_integration.py) | Integration tests for DAXDA Engine adapter, Guard hooks, and fleet monitoring. |
| [test_penetration.py](../../tests/mmpibench/test_penetration.py) | Unit tests for MMPIBench memetic penetration depth analyzer, multi-layer decomposition, |

## tests/unified

| File | Description |
|---|---|
| [test_unified_engine.py](../../tests/unified/test_unified_engine.py) | Unit & Integration Tests for DAXDAUnifiedMasterEngine Facade |
| [test_unified_models.py](../../tests/unified/test_unified_models.py) | Unit Tests for DAXDA Unified Master Engine Models |
| [test_unified_monitoring.py](../../tests/unified/test_unified_monitoring.py) | Unit Tests for UnifiedMasterMonitor & SOC Incident Alerting |
| [test_unified_pipeline.py](../../tests/unified/test_unified_pipeline.py) | Pipeline Integration Tests for DAXDA Unified Master Engine |
