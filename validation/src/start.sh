#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
python3 "$study/src/builds.py"
python3 "$study/src/restore_source.py" > "$study/results/build/restored.log"
python3 "$study/src/check.py" --partial
test -z "$(find data/steady/pending -mindepth 1 -maxdepth 1 -print -quit)"
df -h .
bash "$study/src/series.sh"
