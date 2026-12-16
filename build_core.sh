#!/bin/bash
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "Building libdaxda_core.so..."

clang++ -std=c++17 -O3 -fPIC -shared \
    daxda_engine/csrc/governed_authority_gate.cpp \
    daxda_engine/csrc/daxda_core.cpp \
    -o libdaxda_core.so

cp libdaxda_core.so daxda_guard/libdaxda_core.so

echo "Successfully built and deployed libdaxda_core.so!"
