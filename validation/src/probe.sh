#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
tmp=$(mktemp -d "$TMPDIR/vprobe.XXXXXX")
base=pages-core/src/leveldb
g++ -std=c++20 -O2 -fno-rtti -pthread -DLEVELDB_PLATFORM_POSIX=1 -I"$base" -I"$base/include" "$study/src/stage_test.cc" vgroup/libleveldb.a pages-build/src/libcrc32c.a -Wl,--wrap=posix_madvise -o "$tmp/test"
for pass in 1 2 3;do
    "$tmp/test" "$tmp/db-$pass" vgroup
done >"$study/results/tests/probe.log" 2>&1
cat "$study/results/tests/probe.log"
