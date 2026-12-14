#!/bin/bash
# Run after timing, from the directory containing lab/, bitcoin/, qa/ and build/.
source lab/followup/src/env.sh
test -z "$(git -C bitcoin status --porcelain)"
test "$(git -C bitcoin branch --show-current)" = research/leveldb-selective
if test "$#" = 0; then set -- guard resident point;fi
for name in "$@"; do
  case "$name" in
    resident) git -C bitcoin switch research/leveldb-resident ;;
    point)
      if ! git -C bitcoin show-ref --quiet --verify refs/heads/research/leveldb-point;then
        git -C bitcoin branch research/leveldb-point "$(cat point/commit)"
      fi
      git -C bitcoin switch research/leveldb-point ;;
  esac
  test "$(git -C bitcoin rev-parse HEAD)" = "$(cat "$name/commit")"
  ninja -C build -j3 bitcoind bitcoin-cli test_bitcoin
  cmp build/src/libleveldb.a "$name/libleveldb.a"
  bash "$lab2/src/tests.sh" "$name"
  if test "$name" != guard || ! grep -q 'ALL .*Passed' "$lab2/results/tests/guard-extra.log" 2>/dev/null; then
    bash "$lab2/src/extra-tests.sh" "$name" >"$lab2/results/tests/$name-extra.log" 2>&1
  fi
  tail -3 "$lab2/results/tests/$name-extra.log"
done
