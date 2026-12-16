#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
scratch=$(mktemp -d "$TMPDIR/check.XXXXXX")
flags="-O1 -g1 -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize=vptr -fno-sanitize-recover=all"
cmake -S pages-core/src/leveldb -B "$scratch/build" -G Ninja -DCMAKE_CXX_STANDARD=20 -DLEVELDB_BUILD_TESTS=OFF -DLEVELDB_BUILD_BENCHMARKS=OFF -DCMAKE_CXX_FLAGS="$flags"
ninja -C "$scratch/build" -j2 leveldb
g++ -std=c++20 $flags -fno-rtti -no-pie -pthread -DLEVELDB_PLATFORM_POSIX=1 -Ipages-core/src/leveldb -Ipages-core/src/leveldb/include "$study/src/stage_test.cc" "$scratch/build/libleveldb.a" -Wl,--wrap=posix_madvise -lzstd -o "$scratch/test"
for i in 1 2 3;do "$scratch/test" "$scratch/db-$i" vgroup;done
