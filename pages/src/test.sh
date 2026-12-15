#!/bin/bash
source lab/fifo/src/env.sh
project="$PWD/lab/pages"
test "$(git -C pages-core rev-parse HEAD)" = "$(cat pbulk/commit)"
python3 "$project/src/protocol.py"
python3 "$project/src/builds.py" >"$project/results/build/trees.log"
python3 "$project/src/probes.py"
bash "$project/src/suites.sh" pbulk
bash "$project/src/extra.sh" pbulk >"$project/results/tests/pbulk-extra.log" 2>&1
python3 "$project/src/bad_coin.py"
echo 'Tests passed'
