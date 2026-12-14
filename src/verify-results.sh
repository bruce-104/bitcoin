#!/bin/bash
# Standalone check of the distributed evidence. Needs Python 3.11+ and sha256sum.
set -euo pipefail
cd "$(dirname "$0")/.."
if test -e SHA256SUMS;then sha256sum --quiet -c SHA256SUMS;fi
python3 src/audit.py
python3 src/summarize.py
python3 src/overview.py
python3 src/io_summary.py
if test -e SHA256SUMS;then sha256sum --quiet -c SHA256SUMS;fi
echo "Offline checks complete."
