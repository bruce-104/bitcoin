#!/bin/bash
# Offline, no bitcoin checkout or mainnet data required.
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum --quiet -c SHA256SUMS
bash ../pointcost/src/verify.sh
python3 src/check.py
python3 src/tables.py
python3 src/explorer.py
sha256sum --quiet -c SHA256SUMS
echo "Window and table-open evidence checks passed."
