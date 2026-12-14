#!/bin/bash
# Built with metadata-experiment.py after native-pr70.sh. Keep builds and results separate.
set -euo pipefail
tag=$1
round=$2
shift 2
all=( --data data/steady --upstream stock/bin/bitcoind --defer --tag "$tag" --first "$round" "$@" )
if (( round%2 ));then
  python3 lab/src/replay.py "${all[@]}" --variants stock prefetch --native prefetch/bin/bitcoind
  python3 lab/src/replay.py "${all[@]}" --variants metadata --native metadata/bin/bitcoind
else
  python3 lab/src/replay.py "${all[@]}" --variants metadata --native metadata/bin/bitcoind
  python3 lab/src/replay.py "${all[@]}" --variants stock prefetch --native prefetch/bin/bitcoind
fi
python3 lab/src/batchcheck.py data/steady stock/bin/bitcoind lab/results/trials/"$tag"-*
