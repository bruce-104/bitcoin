#!/bin/bash
# Follow-up correctness and ordering checks, after the timed grid. Do not run concurrently with replay.
set -euo pipefail
tag=${1:?choose a fresh run tag for the reverse scans}
python3 lab/src/readonly.py --tag "$tag" --mode scan --variants prefetch stock
python3 lab/src/audit.py
python3 lab/src/summarize.py
python3 lab/src/overview.py
python3 lab/src/manifest.py data/steady | tee lab/results/rehash.log
cmp data/steady/fixture.json lab/results/steady-fixture.json
