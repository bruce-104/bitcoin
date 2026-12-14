#!/bin/bash
# Follow-up to the measured branch. Do not relabel or overwrite an old binary.
source lab/fifo/src/env.sh
test "$(git -C bitcoin rev-parse HEAD)" = "$(cat fifo12defer/commit)"
test -z "$(git -C bitcoin status --porcelain)"
git -C bitcoin switch -c research/fifo12tidy
git -C bitcoin apply "$project/patches/tidy.patch"
git -C bitcoin diff --check
git -C bitcoin diff >"$project/patches/fifo12tidy.patch"
git -C bitcoin add src/txdb.cpp
git -C bitcoin -c user.name='Read-ahead lab' -c user.email=lab@localhost commit -m 'research: reset the coin only on a miss and let emplace replace the value on a hit'
git -C bitcoin diff "$(cat latest/commit)" HEAD >"$project/patches/fifo12tidy-master.patch"
bash "$project/src/save.sh" fifo12tidy >"$project/results/tests/build-fifo12tidy.log" 2>&1
if grep -E 'warning:|error:' "$project/results/tests/build-fifo12tidy.log";then exit 1;fi
cmp fifo12defer/libleveldb.a fifo12tidy/libleveldb.a
git -C bitcoin bundle create "$project/patches/fifo.bundle" research/leveldb-point research/point-defer \
    research/pipeline12 research/pipeline12defer research/fifo12 research/fifoserial research/fifo48 \
    research/fifo12defer research/fifo12tidy "^$(cat latest/commit)"
python3 "$project/src/probe.py" fifo12tidy
bash "$project/src/suites.sh" fifo12tidy
