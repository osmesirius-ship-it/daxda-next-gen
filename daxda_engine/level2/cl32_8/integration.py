# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

"""DAXDA engine integration for the Level 2 Cl(32,8) validator."""

from __future__ import annotations

import hashlib
import json
from typing import Any, Dict, Iterable, List, Optional

from .space import Cl32_8Space
from .validator import Cl32_8ValidationReceipt, Cl32_8Validator


class Cl32_8EngineIntegration:
    """Maps agent decisions to a 40-dimensional Cl(32,8) validation vector."""

    def __init__(
        self,
        validator: Optional[Cl32_8Validator] = None,
        space: Optional[Cl32_8Space] = None,
    ):
        self.space = space or Cl32_8Space(32, 8)
        self.validator = validator or Cl32_8Validator(space=self.space)

    def extract_decision_vector(self, decision: Any) -> List[float]:
        if isinstance(decision, (list, tuple)):
            values = list(decision)
        elif isinstance(decision, dict):
            values = list(decision.values())
        else:
            values = []

        vector: List[float] = []
        for value in values:
            if isinstance(value, (dict, list, tuple)):
                vector.extend(self._flatten(value))
            else:
                try:
                    vector.append(float(value))
                except (TypeError, ValueError):
                    vector.append(0.0)

        if len(vector) < 40:
            vector.extend([0.0] * (40 - len(vector)))
        return vector[:40]

    def _flatten(self, value: Any) -> Iterable[float]:
        if isinstance(value, dict):
            for nested in value.values():
                yield from self._flatten(nested)
        elif isinstance(value, (list, tuple)):
            for nested in value:
                yield from self._flatten(nested)
        else:
            try:
                yield float(value)
            except (TypeError, ValueError):
                yield 0.0

    def validate_decision(
        self,
        agent_id: str,
        decision: Any,
    ) -> Dict[str, Any]:
        vector = self.extract_decision_vector(decision)
        receipt = self.validator.validate_vector(vector)
        return {
            "agent_id": agent_id,
            "decision_hash": self._hash_decision(decision),
            "cl32_8_validation": receipt.to_dict(),
        }

    def validate_batch(
        self,
        agent_decisions: List[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        results = []
        for item in agent_decisions:
            agent_id = str(item.get("agent_id", "unknown"))
            decision = item.get("decision", {})
            results.append(self.validate_decision(agent_id, decision))
        return results

    @staticmethod
    def _hash_decision(decision: Any) -> str:
        try:
            payload = json.dumps(decision, sort_keys=True, default=str)
        except (TypeError, ValueError):
            payload = str(decision)
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()


CL32_8_ENGINE_INTEGRATION = Cl32_8EngineIntegration()
