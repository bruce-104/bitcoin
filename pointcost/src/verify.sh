#!/bin/bash
# No node, blockchain files, network or compiler required for this audit.
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum --quiet -c SHA256SUMS
bash ../followup/src/verify.sh
python3 src/check.py
python3 src/tables.py
sha256sum --quiet -c SHA256SUMS
echo "Point-cost evidence checks passed."
