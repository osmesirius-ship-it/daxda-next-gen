# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 4 — Domain 3: Neuromorphic Spiking Fabric
=====================================================

Hardware-accelerated spiking neural fabric with sub-microsecond event resolution,
STDP plasticity adaptation, and Address-Event Representation (AER) NoC mesh routing.
"""

from .spiking_neuron import NeuromorphicSpikingCore, SpikingNeuronState
from .stdp_synapse import STDPSynapseMatrix, STDPSynapticEvent
from .aer_mesh import AERPacketRouter, AERSpikePacket

__all__ = [
    "NeuromorphicSpikingCore",
    "SpikingNeuronState",
    "STDPSynapseMatrix",
    "STDPSynapticEvent",
    "AERPacketRouter",
    "AERSpikePacket",
]
