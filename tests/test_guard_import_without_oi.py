import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("module", ["daxda_guard", "daxda_guard.metered_billing", "daxda_guard.stripe_bank_connect"])
def test_imports_without_observer_intelligence(module):
    subprocess.run([sys.executable, "-c", f"import {module}"], cwd=ROOT, check=True)


@pytest.mark.skipif((ROOT.parent / "observer-intelligence" / "src").exists(), reason="package present")
def test_bridge_still_fails_closed():
    code = "from daxda_guard import OIGovernedActuatorBridge"
    result = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode != 0 and "ModuleNotFoundError" in result.stderr
