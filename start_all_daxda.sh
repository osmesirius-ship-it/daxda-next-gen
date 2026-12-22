#!/usr/bin/env bash
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

# =============================================================================
# DAXDA / DAXDAIA + Meta + Bounty Plaza + Additions — Unified Launcher
# =============================================================================
# Usage:
#   ./start_all_daxda.sh              # Install/check deps & start all services
#   ./start_all_daxda.sh start        # Same as above
#   ./start_all_daxda.sh start --skip-deps  # Start without running pip/npm
#   ./start_all_daxda.sh install      # Install/verify all dependencies only
#   ./start_all_daxda.sh verify       # Run Meta/Bounty, OI, & monorepo checks
#   ./start_all_daxda.sh status       # Show status of all services
#   ./start_all_daxda.sh stop         # Stop all started services
# =============================================================================

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MONOREPO_DIR="$ROOT_DIR/DAXDA-NEXTGEN"
DAXDA_DIR="$MONOREPO_DIR/daxda-next-gen"
BOUNTY_DIR="$MONOREPO_DIR/bounty-plaza"
OI_DIR="$MONOREPO_DIR/observer-intelligence"
TRIAD_DIR="$DAXDA_DIR/apps/daxda-triad-ai-studio"

VENV_DIR="$DAXDA_DIR/.venv"
VENV_PYTHON="$VENV_DIR/bin/python"
VENV_PIP="$VENV_DIR/bin/pip3"

RUNTIME_DIR="$ROOT_DIR/.daxda_runtime"
PID_DIR="$RUNTIME_DIR/pids"
LOG_DIR="$RUNTIME_DIR/logs"

mkdir -p "$PID_DIR" "$LOG_DIR"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
NC='\033[0m'

log_info()  { echo -e "${CYAN}[DAXDA]${NC} $*"; }
log_ok()    { echo -e "${GREEN}[  OK ]${NC} $*"; }
log_warn()  { echo -e "${YELLOW}[WARN ]${NC} $*"; }
log_err()   { echo -e "${RED}[ERROR]${NC} $*"; }

# Load .env if present (without printing values)
load_env() {
  if [[ -f "$DAXDA_DIR/.env" ]]; then
    set -a
    # shellcheck disable=SC1091
    source "$DAXDA_DIR/.env"
    set +a
  fi
}

# -----------------------------------------------------------------------------
# 1. Dependency Installation
# -----------------------------------------------------------------------------
install_dependencies() {
  log_info "Checking & installing dependencies across DAXDA, Meta, Bounty, and Additions..."

  # Ensure Python venv exists
  if [[ ! -x "$VENV_PYTHON" ]]; then
    log_info "Creating Python virtual environment at $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
  fi

  # Prefer uv if available for speed, otherwise fall back to venv pip
  local pip_cmd
  if command -v uv >/dev/null 2>&1; then
    pip_cmd=(uv pip install --python "$VENV_PYTHON")
  else
    "$VENV_PYTHON" -m pip install --upgrade pip >/dev/null
    pip_cmd=("$VENV_PYTHON" -m pip install)
  fi

  log_info "1/5 Installing DAXDA Core requirements & editable package..."
  "${pip_cmd[@]}" -r "$DAXDA_DIR/requirements.txt"
  "${pip_cmd[@]}" -e "$DAXDA_DIR"

  log_info "2/5 Installing DAXDA runtime, MCP, Holodeck, & Bounty Plaza Python dependencies..."
  "${pip_cmd[@]}" \
    numpy \
    scipy \
    pillow \
    pyyaml \
    pytest \
    httpx \
    anthropic \
    python-dotenv \
    requests \
    PyGithub \
    python-dateutil \
    aiohttp \
    cryptography

  if [[ -d "$OI_DIR" ]]; then
    log_info "3/5 Installing Observer Intelligence (OI v2.2) in editable mode..."
    "${pip_cmd[@]}" -e "$OI_DIR"
  else
    log_warn "3/5 Observer Intelligence directory not found at $OI_DIR (skipping)"
  fi

  if [[ -d "$TRIAD_DIR" ]]; then
    if command -v npm >/dev/null 2>&1; then
      log_info "4/5 Installing Triad AI Studio Node.js dependencies..."
      (cd "$TRIAD_DIR" && npm install --no-audit --no-fund)
    else
      log_warn "4/5 npm not found on PATH — skipping Triad AI Studio dependencies."
    fi
  fi

  log_ok "5/5 All dependencies are installed and ready."
}

# -----------------------------------------------------------------------------
# 2. Service Process Helpers
# -----------------------------------------------------------------------------
is_running() {
  local name="$1"
  local pid_file="$PID_DIR/${name}.pid"
  if [[ -f "$pid_file" ]]; then
    local pid
    pid="$(cat "$pid_file")"
    if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
      return 0
    fi
  fi
  return 1
}

start_service() {
  local name="$1"
  local workdir="$2"
  shift 2
  local pid_file="$PID_DIR/${name}.pid"
  local log_file="$LOG_DIR/${name}.log"

  if is_running "$name"; then
    log_warn "$name is already running (PID $(cat "$pid_file"))."
    return 0
  fi

  (
    cd "$workdir"
    nohup "$@" >"$log_file" 2>&1 &
    echo $! >"$pid_file"
  )

  sleep 0.5
  if is_running "$name"; then
    log_ok "Started $name (PID $(cat "$pid_file")) -> log: $log_file"
  else
    log_err "Failed to start $name — check log: $log_file"
  fi
}

stop_service() {
  local name="$1"
  local pid_file="$PID_DIR/${name}.pid"
  if is_running "$name"; then
    local pid
    pid="$(cat "$pid_file")"
    kill "$pid" 2>/dev/null || true
    sleep 0.3
    if kill -0 "$pid" 2>/dev/null; then
      kill -9 "$pid" 2>/dev/null || true
    fi
    rm -f "$pid_file"
    log_ok "Stopped $name (PID $pid)"
  else
    rm -f "$pid_file"
    log_info "$name is not running."
  fi
}

# -----------------------------------------------------------------------------
# 3. Start All Services
# -----------------------------------------------------------------------------
start_all() {
  local skip_deps="${1:-false}"
  if [[ "$skip_deps" != "true" ]]; then
    install_dependencies
  fi

  load_env
  log_info "Starting DAXDA, Bounty Plaza, and all companion services..."

  # 1. DAXDA Core Cl(16,4) FastAPI Engine (Port 8000 to avoid conflict with Bounty Plaza on 8080)
  start_service "daxda-core" "$DAXDA_DIR" \
    env PORT=8000 "$VENV_PYTHON" app.py

  # 2. Bounty Plaza Web & Redemption API (Port 8080)
  if [[ -f "$BOUNTY_DIR/web/app.py" ]]; then
    start_service "bounty-plaza" "$BOUNTY_DIR/web" \
      "$VENV_PYTHON" app.py
  fi

  # 3. DAXDA Governed Claude API Proxy (Port 8083)
  start_service "daxda-claude-proxy" "$DAXDA_DIR" \
    "$VENV_PYTHON" proxy_claude.py

  # 4. DAXDA Autonomous 6-Agent Fleet Daemon (Port 8088)
  start_service "daxda-fleet-daemon" "$DAXDA_DIR" \
    "$VENV_PYTHON" tools/daxda_fleet_daemon.py

  # 5. DAXDA Unified Holodeck / Hologram Server (Port 8765)
  start_service "daxda-holodeck" "$DAXDA_DIR" \
    "$VENV_PYTHON" tools/daxda_hologram_live_server.py

  # 6. DAXDA MCP Server — SSE mode (Port 3010)
  start_service "daxda-mcp" "$DAXDA_DIR" \
    "$VENV_PYTHON" mcp_server.py --port 3010

  # 7. DAXDA Triad AI Studio (Vite Dev Server on Port 5173)
  if [[ -d "$TRIAD_DIR" ]] && command -v npm >/dev/null 2>&1; then
    start_service "triad-ai-studio" "$TRIAD_DIR" \
      npm run dev -- --host 127.0.0.1 --port 5173
  else
    log_warn "Skipping triad-ai-studio (directory or npm missing)."
  fi

  echo ""
  print_status
  echo ""
  log_info "Tip: Run './start_all_daxda.sh verify' to execute Meta-Bounty, OI, & monorepo verification suites."
  log_info "Tip: Run './start_all_daxda.sh stop' to cleanly shut down all services."
  log_info "Logs are stored in: $LOG_DIR"
}

# -----------------------------------------------------------------------------
# 4. Verify Meta-Bounty, Observer Intelligence, & Monorepo Suites
# -----------------------------------------------------------------------------
verify_all() {
  load_env
  log_info "Running DAXDA Navigator, Meta-Bounty, Observer Intelligence, and Monorepo verification..."

  echo ""
  log_info "--- 1. DAXDA Global Status ---"
  (cd "$ROOT_DIR" && "$VENV_PYTHON" daxda_nav.py status) || true

  echo ""
  log_info "--- 2. Meta-Bounty Spec Validation (Level 3 & Level 4) ---"
  (cd "$DAXDA_DIR" && "$VENV_PYTHON" daxda-meta-bounty-submission/validation/validate_bounties.py daxda-meta-bounty-submission/bounties/level3/)
  (cd "$DAXDA_DIR" && "$VENV_PYTHON" daxda-meta-bounty-submission/validation/validate_bounties.py daxda-meta-bounty-submission/bounties/level4/)

  echo ""
  log_info "--- 3. Level 4 Master Validator Map ---"
  (cd "$DAXDA_DIR" && "$VENV_PYTHON" tools/level4/run_cl32_8_validator_map.py)

  echo ""
  log_info "--- 4. Observer Intelligence (OI v2.2) Tests ---"
  (cd "$OI_DIR" && "$VENV_PYTHON" -m pytest tests -q)

  echo ""
  log_info "--- 5. DCAP-16, 4D Manifold, & Manifold-RAID Suites ---"
  (cd "$MONOREPO_DIR" && "$VENV_PYTHON" -m unittest protocols/dcap16/test_dcap16_rigorous.py -v)
  (cd "$MONOREPO_DIR" && "$VENV_PYTHON" -m unittest discover -s 08_4D_MANIFOLD/tests -v)
  (cd "$MONOREPO_DIR" && "$VENV_PYTHON" -m pytest manifold-RAID/tests -q)

  log_ok "Verification suites completed."
}

# -----------------------------------------------------------------------------
# 5. Status & Stop
# -----------------------------------------------------------------------------
print_status() {
  printf "%-22s %-10s %-10s %s\n" "SERVICE" "STATUS" "PID" "ENDPOINT"
  printf "%-22s %-10s %-10s %s\n" "-------" "------" "---" "--------"

  local services=(
    "daxda-core|http://localhost:8000"
    "bounty-plaza|http://localhost:8080/docs"
    "daxda-claude-proxy|http://localhost:8083"
    "daxda-fleet-daemon|http://localhost:8088"
    "daxda-holodeck|http://127.0.0.1:8765"
    "daxda-mcp|http://localhost:3010 (SSE)"
    "triad-ai-studio|http://127.0.0.1:5173"
  )

  for entry in "${services[@]}"; do
    local name="${entry%%|*}"
    local url="${entry#*|}"
    if is_running "$name"; then
      printf "%-22s ${GREEN}%-10s${NC} %-10s %s\n" "$name" "RUNNING" "$(cat "$PID_DIR/${name}.pid")" "$url"
    else
      printf "%-22s ${RED}%-10s${NC} %-10s %s\n" "$name" "STOPPED" "-" "$url"
    fi
  done
}

stop_all() {
  log_info "Stopping all DAXDA services..."
  for name in daxda-core bounty-plaza daxda-claude-proxy daxda-fleet-daemon daxda-holodeck daxda-mcp triad-ai-studio; do
    stop_service "$name"
  done
  log_ok "All services stopped."
}

# -----------------------------------------------------------------------------
# Main Dispatch
# -----------------------------------------------------------------------------
CMD="${1:-start}"
shift || true

case "$CMD" in
  start)
    if [[ "${1:-}" == "--skip-deps" ]]; then
      start_all "true"
    else
      start_all "false"
    fi
    ;;
  install)
    install_dependencies
    ;;
  verify)
    verify_all
    ;;
  status)
    print_status
    ;;
  stop)
    stop_all
    ;;
  *)
    echo "Usage: $0 {start [--skip-deps]|install|verify|status|stop}"
    exit 1
    ;;
esac
