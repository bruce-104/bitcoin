#!/bin/bash
source lab/fifo/src/env.sh
out=lab/positional
test -n "$(grep 'ReadPoint' pages-core/src/leveldb/include/leveldb/env.h)"
work=$(mktemp -d "$TMPDIR"/positional-unit.XXXXXX)
for name in rcopy rkeep; do
    g++ -std=c++20 -O2 -pthread -DLEVELDB_PLATFORM_POSIX=1 -DHAVE_O_CLOEXEC=1 \
        -Ipages-core/src/leveldb -Ipages-core/src/leveldb/include "$out/src/faults.cc" \
        "$name/libleveldb.a" pages-build/src/libcrc32c.a \
        -Wl,--wrap=pread -Wl,--wrap=posix_madvise -Wl,--wrap=posix_fadvise -o "$work/$name"
    for run in {1..5}; do
        for maps in 0 1; do
            "$work/$name" "$work/check.ldb" "$name" "$maps"
        done
    done
    unlink "$work/$name"
done
rmdir "$work"
