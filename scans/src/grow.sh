#!/bin/bash
# Generate the follow-up experiment in a worktree with a verified Lead build.
source lab/fifo/src/env.sh
work="$PWD/lab/scans"
test "$(git -C pages-core rev-parse HEAD)" = "$(cat slead/commit)"
test -z "$(git -C pages-core status --porcelain)"
cmp slead/bin/bitcoind pages-build/bin/bitcoind
git -C pages-core switch -c research/sgrow
python3 "$work/src/prepare.py" sgrow
git -C pages-core diff --check
git -C pages-core diff >"$work/patches/sgrow.patch"
git -C pages-core add src/leveldb/table/{table.cc,two_level_iterator.cc}
git -C pages-core -c user.name='Read-ahead lab' -c user.email=lab@localhost commit -m "research: double the scan window only after issuing each full range"
git -C pages-core diff "$(cat ppoint/commit)" HEAD >"$work/patches/sgrow-precise.patch"
bash "$work/src/build.sh" sgrow >"$work/results/build/sgrow.log" 2>&1
if grep -E 'warning:|error:' "$work/results/build/sgrow.log";then exit 1;fi
git -C pages-core bundle create "$work/patches/scans.bundle" research/ppoint research/sroll research/slead research/sgrow "^$(cat pmaster/commit)"
git -C pages-core bundle verify "$work/patches/scans.bundle"
bash "$work/src/regression.sh" sgrow
