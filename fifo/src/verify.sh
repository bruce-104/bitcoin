#!/bin/bash
# Offline, no bitcoin checkout or mainnet data required.
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum --quiet -c SHA256SUMS
bash ../pipeline/src/verify.sh
python3 src/check.py
python3 src/tables.py
python3 src/ledger.py
python3 src/explorer.py
python3 - <<'PYLINK'
from pathlib import Path
import re
links=0
for doc in [Path('README.md'),*sorted(Path('docs').glob('*.md'))]:
    for name in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if name.startswith(('http','#')):continue
        path=doc.parent/name.split('#')[0]
        if not path.exists():raise FileNotFoundError(path)
        links+=1
print(links,'local documentation links checked.')
PYLINK
sha256sum --quiet -c SHA256SUMS
echo "Staged prevout evidence checks passed."
