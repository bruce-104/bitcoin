#!/bin/bash
# Run while the fifo12defer tree is checked out. None of these executables are timed.
source lab/fifo/src/env.sh
name=fifo12defer
test "$(git -C bitcoin rev-parse HEAD)" = "$(cat "$name/commit")"
test -z "$(git -C bitcoin status --porcelain)"
log="$project/results/tests"
scratch=$(mktemp -d "$TMPDIR/fifo-tests.XXXXXX")
c++ -std=c++20 -O2 -pthread -Ibitcoin/src/leveldb/include "$previous/src/test.cc" "$name/libleveldb.a" \
    build/src/libcrc32c.a -Wl,--wrap=posix_madvise -o "$scratch/threshold"
for i in {1..5};do
    "$scratch/threshold" "$scratch/case$i" defer
done > "$log/$name-threshold.log"
python3 "$project/src/frames.py" > "$log/$name-frames.log" 2>&1
# This standalone LevelDB CMake project builds without RTTI.
flags="-O1 -g1 -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize=vptr -fno-sanitize-recover=all"
(
  cmake -S bitcoin/src/leveldb -B "$scratch/build" -G Ninja -DCMAKE_CXX_STANDARD=20 \
      -DLEVELDB_BUILD_TESTS=OFF -DLEVELDB_BUILD_BENCHMARKS=OFF -DCMAKE_CXX_FLAGS="$flags"
  ninja -C "$scratch/build" -j3 leveldb
  c++ -std=c++20 $flags -fno-rtti -no-pie -pthread -DLEVELDB_PLATFORM_POSIX=1 \
      -Ibitcoin/src/leveldb -Ibitcoin/src/leveldb/include "$project/src/stage_test.cc" \
      "$scratch/build/libleveldb.a" -Wl,--wrap=posix_madvise -lzstd -o "$scratch/instrumented"
  for i in {1..5};do
     "$scratch/instrumented" "$scratch/checked$i" "$name"
  done
) >"$log/$name-sanitized.log" 2>&1
echo "Independent threshold checks, compiler frames and sanitized probes passed."
# Continue with a separate warning-cleanup build after the diagnostics in this tree.
bash "$project/src/tidy.sh"
