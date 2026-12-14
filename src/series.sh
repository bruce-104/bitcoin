#!/bin/bash
# Run from parent of lab/. Use a unique tag. Fresh private clones only.
set -euo pipefail
tag=$1
shift
python3 lab/src/replay.py --data data/steady --tag "$tag" --defer "$@"
python3 lab/src/batchcheck.py data/steady build/bin/bitcoind lab/results/trials/"$tag"-*
