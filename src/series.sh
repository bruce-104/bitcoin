#!/bin/bash
# Run from parent of lab/. Use a unique tag. Fresh private clones only.
set -euo pipefail
tag=$1
shift
upstream=build/bin/bitcoind
if test -x stock/bin/bitcoind; then upstream=stock/bin/bitcoind; fi
python3 lab/src/replay.py --data data/steady --tag "$tag" --defer --upstream "$upstream" "$@"
python3 lab/src/batchcheck.py data/steady "$upstream" lab/results/trials/"$tag"-*
