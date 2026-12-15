#!/bin/bash
# Build a separate, counters-only executable while the final sgrow tree is checked out.
source lab/fifo/src/env.sh
project="$PWD/lab/scans"
cmp sgrow/bin/bitcoind pages-build/bin/bitcoind
cmp sgrow/libleveldb.a pages-build/src/libleveldb.a
test "$(git -C pages-core rev-parse HEAD)" = "$(cat sgrow/commit)"
python3 "$project/src/instrument.py" pages-core pages-build scans-meter
cp scans-meter/instrument.patch "$project/patches/counters.patch"
sha256sum scans-meter/bitcoind-meter >"$project/results/build/meter.sha256"
