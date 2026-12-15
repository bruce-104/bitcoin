#!/bin/bash
# Build a separate, counters-only executable while the final rkeep tree is checked out.
source lab/fifo/src/env.sh
project="$PWD/lab/positional"
cmp rkeep/bin/bitcoind pages-build/bin/bitcoind
cmp rkeep/libleveldb.a pages-build/src/libleveldb.a
test "$(git -C pages-core rev-parse HEAD)" = "$(cat rkeep/commit)"
python3 "$project/src/instrument.py" pages-core pages-build positional-meter
cp positional-meter/instrument.patch "$project/patches/counters.patch"
sha256sum positional-meter/bitcoind-meter >"$project/results/build/meter.sha256"
