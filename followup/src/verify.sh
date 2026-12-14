#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum -c --quiet SHA256SUMS
bash ../src/verify-results.sh
python3 src/report.py
python3 src/tables.py
python3 src/check-cohort.py
sha256sum -c --quiet SHA256SUMS
echo "All follow-up checks passed."
