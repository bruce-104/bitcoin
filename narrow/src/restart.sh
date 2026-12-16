#!/bin/bash
# Optional passive capture during the independent 288-block verification.
set -euo pipefail
for arm in nmaster npoint ntail;do
  id="${1:?order}-288-default-cold-01-$arm"
  file=data/steady/pending/"$id"/debug.log
  grep -F '[leveldb]' "$file" >"lab/narrow/results/replays/$id/restart-leveldb.log"
done
