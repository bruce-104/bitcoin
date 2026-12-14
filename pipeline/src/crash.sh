#!/bin/bash
# Regtest crash/reorg regression. Always use a new private test directory.
source lab/pipeline/src/env.sh
name=pipeline12defer
cmp "$name/bin/bitcoind" build/bin/bitcoind
test "$(git -C bitcoin rev-parse HEAD)" = "$(cat "$name/commit")"
parent=$(mktemp -d "$TMPDIR/crash-window.XXXXXX")
python3 bitcoin/test/functional/feature_dbcrash.py --configfile="$PWD/build/test/config.ini" \
    --tmpdir="$parent/chain" --cachedir="$parent/cache" --timeout-factor=4 --randomseed=4712510583798965244 \
    >"$project/results/tests/$name-crash.log" 2>&1
