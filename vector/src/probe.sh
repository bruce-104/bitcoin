#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/vector"
tmp=$(mktemp -d "$TMPDIR/vprobe.XXXXXX")
base=pages-core/src/leveldb
g++ -std=c++20 -O2 -fno-rtti -pthread -DLEVELDB_PLATFORM_POSIX=1 -I"$base" -I"$base/include" "$study/src/stage_test.cc" vfile/libleveldb.a pages-build/src/libcrc32c.a -Wl,--wrap=posix_madvise,--wrap=posix_fadvise -o "$tmp/test"
for pass in 1 2 3;do
    "$tmp/test" "$tmp/db-$pass" vfile
done >"$study/results/tests/probe.log" 2>&1
cat "$study/results/tests/probe.log"
g++ -std=c++20 -O2 -fno-rtti -pthread -DLEVELDB_PLATFORM_POSIX=1 -I"$base" -I"$base/include" "$study/src/fdtest.cc" vfile/libleveldb.a pages-build/src/libcrc32c.a -Wl,--wrap=posix_madvise,--wrap=posix_fadvise -o "$tmp/fd"
"$tmp/fd" "$tmp/fd.dat" | tee "$study/results/tests/lifetime.log"
