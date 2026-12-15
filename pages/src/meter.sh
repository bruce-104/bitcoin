#!/bin/bash
# Build a separate, counters-only executable while the final pbulk tree is checked out.
source lab/fifo/src/env.sh
project="$PWD/lab/pages"
cmp pbulk/bin/bitcoind pages-build/bin/bitcoind
cmp pbulk/libleveldb.a pages-build/src/libleveldb.a
test "$(git -C pages-core rev-parse HEAD)" = "$(cat pbulk/commit)"
python3 "$project/src/instrument.py" pages-core pages-build pages-meter
cp pages-meter/instrument.patch "$project/patches/counters.patch"
sha256sum pages-meter/bitcoind-meter >"$project/results/build/meter.sha256"
