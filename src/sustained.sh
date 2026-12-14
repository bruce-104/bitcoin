#!/bin/bash
# One matched pair in each cell, followed immediately by stock restart and full hashes.
# Arguments permit extra rounds with a new prefix and reverse order.
set -euo pipefail
prefix=${1:-grid}
round=${2:-1}
n=${3:-288}
candidate=${4:-prefetch}
test -x "stock/bin/bitcoind"
test -x "$candidate/bin/bitcoind"
test -s "data/steady/blocks-$n.json"
i=$round
for cell in 64:warm default:cold 256:cold 512:warm 1024:cold 2048:warm 256:warm 512:cold 1024:warm 2048:cold default:warm 64:cold; do
  cache=${cell%:*}
  temp=${cell#*:}
  trial=$(( (i-1)%2+1 ))
  i=$(( i+1 ))
  tag="$prefix${cache}${temp}"
  base=$(printf 'lab/results/trials/%s-%s-%s-%s-%02d' "$tag" "$n" "$cache" "$temp" "$trial")
  if test -s "$base-stock/result.json" && test -s "$base-$candidate/result.json";then
    echo "Already checked $tag"
    continue
  fi
  if test -e "$base-stock" || test -e "$base-$candidate";then
    echo "Incomplete $tag, inspect state before continuing." >&2
    exit 1
  fi
  echo "Cell $tag $(date -u)"
  bash lab/src/series.sh "$tag" --blocks "$n" --dbs "$cache" --conditions "$temp" --first "$trial" --variants stock "$candidate" --native "$candidate/bin/bitcoind"
  if ! test -f "lab/results/result-$n.json";then cp "data/steady/result-$n.json" lab/results/; fi
  python3 lab/src/audit.py
  python3 lab/src/summarize.py
  python3 lab/src/overview.py
done
