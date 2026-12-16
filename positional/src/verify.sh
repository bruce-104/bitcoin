#!/bin/bash
# No external service or node required. Run in an extracted copy.
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum --quiet -c SHA256SUMS
bash ../scans/src/verify.sh
python3 - <<'PY_PILOT'
from pathlib import Path
tests=Path('results/tests')
pilot=(tests.parent/'pilot/tests/pkeep-leveldb.log').read_text()
assert 'Expected exactly one newly opened file descriptor' in pilot
assert '1 tests failed out of 5' in pilot
print('Preserved the initial descriptor test failure.')
PY_PILOT
for name in test_records check check_meter check_layout check_capacity summary tables phases findings check_text viewer; do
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
echo 'Positional reader evidence checks passed.'
