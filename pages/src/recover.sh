#!/bin/bash
# This test runs on temporary regtest chainstates only. Run apart from the timers.
source lab/fifo/src/env.sh
project="$PWD/lab/pages"
test "$(git -C pages-core rev-parse HEAD)" = "$(cat pbulk/commit)"
cmp pbulk/bin/bitcoind pages-build/bin/bitcoind
sandbox_dir=$(mktemp -d "$TMPDIR/crash-pages.XXXXXX")
python3 pages-core/test/functional/feature_dbcrash.py --configfile="$PWD/pages-build/test/config.ini" \
    --tmpdir="$sandbox_dir/chain" --cachedir="$sandbox_dir/cache" --timeout-factor=4 --randomseed=4712510583798965244 \
    >"$project/results/tests/pbulk-crash.log" 2>&1
