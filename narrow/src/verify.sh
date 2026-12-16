#!/bin/bash
# No external service or node required. Run in an extracted copy.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/.."
sha256sum --quiet -c SHA256SUMS
bash ../positional/src/verify.sh
for name in test_records guest_check check summary tables restart model residency guest_tables viewer; do
    python3 "src/$name.py"
done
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
echo 'Narrow read-ahead evidence checks passed.'
