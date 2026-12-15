#!/bin/bash
# No external service or node required. Run in an extracted copy.
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum --quiet -c SHA256SUMS
bash ../pages/src/verify.sh
python3 src/check_fragment.py
python3 src/check_seeks.py
python3 src/test_records.py
python3 src/check.py
python3 src/check_meter.py
python3 src/boundaries.py
python3 src/summary.py
python3 src/tables.py
python3 src/check_text.py
python3 src/viewer.py
python3 - <<'PY'
from pathlib import Path
import re
count=0
for doc in [Path('README.md'),*sorted(Path('docs').glob('*.md'))]:
    for name in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if name.startswith(('http','#')):continue
        path=doc.parent/name.split('#')[0]
        if not path.exists():raise FileNotFoundError(path)
        count+=1
print(count,'local links checked in this study.')
PY
sha256sum --quiet -c SHA256SUMS
echo 'Forward scan evidence checks passed.'
