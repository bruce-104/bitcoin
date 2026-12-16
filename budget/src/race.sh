#!/bin/bash
source lab/fifo/src/env.sh
base=pages-core/src/leveldb
dest="$PWD/lab/budget"
run=$(mktemp -d "$TMPDIR/bcap.XXXXXX")
g++ -std=c++20 -O2 -Wall -Wextra -fno-rtti -pthread -DLEVELDB_PLATFORM_POSIX=1 -I"$base" -I"$base/include" "$dest/src/race.cc" bcap/libleveldb.a pages-build/src/libcrc32c.a -Wl,--wrap=posix_madvise,--wrap=posix_fadvise -o "$run/race"
printf '%4096s' ' ' > "$run/tiny"
printf '%8192s' ' ' | tr ' ' 'q' > "$run/large"
for n in 64 256 16384;do
    prlimit --nofile="$n:$n" -- "$run/race" "$run/tiny" "$run/large"
done | tee "$dest/results/tests/race.log"
