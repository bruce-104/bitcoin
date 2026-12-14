#!/bin/bash
# From the parent of bitcoin/, lab/, refs70/ and an existing Core build tree.
source lab/followup/src/env.sh
latest=9cbb313207efe4cb5a72134e82daa72c2477633a
original=65800c81b1aa85d1e5f4b0a9d515891d38cc1d15
pr=f1fa37152556c29802428942ad4c3ab240009844
test "$(git -C bitcoin branch --show-current)" = research/leveldb-readahead
test -z "$(git -C bitcoin status --porcelain)"
git -C bitcoin cat-file -e "$latest^{commit}" || git -C bitcoin fetch --no-tags --depth=3 origin "$latest"
test "$(git -C bitcoin rev-parse "$latest:src/leveldb")" = "$(git -C bitcoin rev-parse "$original:src/leveldb")"
git -C bitcoin diff --stat "$original" "$latest"
git -C bitcoin switch -c research/leveldb-selective "$latest"
build_arm() {
  local name="$1"
  test ! -e "$name/bin/bitcoind"
  git -C bitcoin diff --check "$latest" HEAD
  git -C bitcoin show -s --format='%H %s'
  ninja -C build -j4 bitcoind bitcoin-cli test_bitcoin
  mkdir -p "$name/bin"
  cp -p build/bin/{bitcoind,bitcoin-cli,test_bitcoin} "$name/bin/"
  cp -p build/src/libleveldb.a "$name/"
  git -C bitcoin rev-parse HEAD > "$name/commit"
  sha256sum "$name/bin/bitcoind" "$name/libleveldb.a"
}
build_arm latest
git -C bitcoin -c user.name="Read-ahead lab" -c user.email="lab@localhost" am ../lab/patches/core-pr70.mbox
test "$(git -C bitcoin rev-parse HEAD:src/leveldb)" = "$(git -C refs70 rev-parse "$pr^{tree}")"
build_arm point
git -C bitcoin apply ../lab/followup/patches/guard.patch
git -C bitcoin add src/leveldb
git -C bitcoin -c user.name="Read-ahead lab" -c user.email="lab@localhost" commit -m 'leveldb: limit mapped point prefetch to periods of observed page eviction'
build_arm guard
git -C bitcoin format-patch -1 --stdout --no-signature > "$lab2/patches/guard.mbox"
git -C bitcoin diff "$latest" HEAD > "$lab2/patches/combined.patch"
git -C bitcoin diff --stat "$latest" HEAD
git -C bitcoin diff --numstat "$latest" HEAD
