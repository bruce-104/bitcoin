#!/bin/bash
# Use in a new lab copy with empty pointcost/results/. Pressure needs memory
# headroom. The runner rejects existing node measurement subdirectories.
source lab/pointcost/src/env.sh
test ! -d "$project/results/replays"
test ! -d "$project/results/scans"
test ! -d "$project/results/offsets"
mkdir -p "$project/results/tests"
cp "$lab2/results/tests/qa.txt" "$project/results/tests/qa.txt"
python3 lab/src/manifest.py data/steady >"$project/results/fixture-before.log"
bash "$project/src/screen.sh"
run="$project/src/trials.py"
python3 "$run" refine replay defer point once3
python3 "$run" workers4 replay point defer latest --workers 4
python3 "$run" confirm replay fdhint point defer latest
python3 "$run" pressure replay latest once3 point defer --blocks 36 --dbcache 64 --ballast 8192
python3 "$run" reversed replay defer point latest --blocks 36 --dbcache 64 --ballast 8192
python3 "$project/src/model.py"
python3 "$project/src/explore.py" >"$project/results/distribution.log"
python3 "$project/src/offsets.py"
python3 "$project/src/mechanism.py" | tee "$project/results/tests/mechanism.log"
python3 "$run" sparse lookup latest point defer once3
python3 "$run" sparse lookup defer point latest --condition warm
python3 "$run" warm replay latest defer point --condition warm
python3 "$run" full scan latest point defer
python3 "$run" back scan defer point latest
python3 "$run" workers16 replay latest defer point --workers 16
python3 "$project/src/offsets.py" --depth
python3 "$run" lookup2 lookup latest point defer --condition warm
python3 "$run" lookup2 lookup once3 defer point latest
bash "$project/src/tests.sh" defer
bash "$lab2/src/extra-tests.sh" defer >"$project/results/tests/defer-extra.log" 2>&1
python3 lab/src/manifest.py data/steady >"$project/results/fixture-after.log"
