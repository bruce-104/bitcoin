#!/bin/bash
source lab/pipeline/src/env.sh
name="${1:?name}"
test "$(git -C bitcoin branch --show-current)" = "research/$name"
test -z "$(git -C bitcoin status --porcelain)"
test ! -e "$name/bin/bitcoind"
git -C bitcoin rev-parse HEAD
git -C bitcoin diff --numstat "$(cat latest/commit)" HEAD
git -C bitcoin format-patch --no-signature -1 --stdout > "$project/patches/$name.mbox"
ninja -C build -j4 bitcoind bitcoin-cli test_bitcoin
mkdir -p "$name/bin"
cp -p build/bin/{bitcoind,bitcoin-cli,test_bitcoin} "$name/bin/"
cp -p build/src/libleveldb.a "$name/"
git -C bitcoin rev-parse HEAD >"$name/commit"
sha256sum "$name/bin/bitcoind" "$name/libleveldb.a"
