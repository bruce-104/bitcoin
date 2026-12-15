#!/bin/bash
# This test runs on temporary regtest chainstates only. Run apart from the timers.
source lab/fifo/src/env.sh
project="$PWD/lab/positional"
test "$(git -C pages-core rev-parse HEAD)" = "$(cat rkeep/commit)"
cmp rkeep/bin/bitcoind pages-build/bin/bitcoind
sandbox_dir=$(mktemp -d "$TMPDIR/crash-positional.XXXXXX")
python3 pages-core/test/functional/feature_dbcrash.py --configfile="$PWD/pages-build/test/config.ini" \
    --tmpdir="$sandbox_dir/chain" --cachedir="$sandbox_dir/cache" --timeout-factor=4 --randomseed=4712510583798965244 \
    >"$project/results/tests/rkeep-crash.log" 2>&1
