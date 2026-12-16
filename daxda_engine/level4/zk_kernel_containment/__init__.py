# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 4 — Domain 4: Zero-Knowledge Autonomous Kernel Attestation & Enclave
================================================================================

Zero-knowledge Groth16 proof verifier, R1CS null-horizon arithmetic circuit compiler,
hardware SEV-SNP/TDX enclave attestation gate, and recursive zk-rollup sequencer.
"""

from .r1cs_circuit import (
    BN254_SCALAR_FIELD,
    LinearCombination,
    R1CSConstraint,
    R1CSCircuit,
    compile_null_horizon_circuit,
)
from .groth16_verifier import (
    G1Point,
    G2Point,
    Groth16Proof,
    Groth16VerifyingKey,
    Groth16Verifier,
    ZKRollupGovernanceSequencer,
)
from .enclave_attestation import (
    EnclaveAttestationReport,
    EnclaveAttestationGate,
)

__all__ = [
    "BN254_SCALAR_FIELD",
    "LinearCombination",
    "R1CSConstraint",
    "R1CSCircuit",
    "compile_null_horizon_circuit",
    "G1Point",
    "G2Point",
    "Groth16Proof",
    "Groth16VerifyingKey",
    "Groth16Verifier",
    "ZKRollupGovernanceSequencer",
    "EnclaveAttestationReport",
    "EnclaveAttestationGate",
]
