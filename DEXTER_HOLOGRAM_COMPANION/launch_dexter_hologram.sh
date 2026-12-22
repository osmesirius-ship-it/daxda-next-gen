#!/usr/bin/env bash
# ==============================================================================
# Copyright 2024-2026 Nicole Bess
# Dual License: AGPL-3.0 (Open Source) / Commercial License (Enterprise)
# Launch script for DEXTER_HOLOGRAM_COMPANION (port 8766 + Nicole XTTS-v2 8767)
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
VENV_PY="${REPO_ROOT}/DAXDA-NEXTGEN/daxda-next-gen/.venv/bin/python"

if [[ ! -x "${VENV_PY}" ]]; then
  echo "Error: DAXDA virtualenv Python not found at ${VENV_PY}" >&2
  exit 1
fi

PORT="${DEXTER_HOLOGRAM_PORT:-8766}"
VOICE_PORT="${DEXTER_VOICE_PORT:-8767}"
export NO_PROXY="${NO_PROXY:+${NO_PROXY},}127.0.0.1,localhost"

echo "[DAXDA] Starting Dexter Hologram Companion on http://127.0.0.1:${PORT} (Nicole Voice Worker on :${VOICE_PORT})..."
exec "${VENV_PY}" "${SCRIPT_DIR}/dexter_hologram_server.py" --port "${PORT}" --voice-port "${VOICE_PORT}"
