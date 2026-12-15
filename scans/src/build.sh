#!/bin/bash
set -euo pipefail
source lab/fifo/src/env.sh
project="$(cd "$(dirname "$0")"/..;pwd)"
name=${1:?}
test -z "$(git -C pages-core status --porcelain)"
test ! -e "$name/bin/bitcoind"
git -C pages-core show -s --format='%H %ci %s'
if [ "$name" = pmaster ]; then
  test "$(git -C pages-core rev-parse HEAD)" = f1a8c07a0728a37819f29d5d2fd3d856e948f981
  cmake -S pages-core -B pages-build -GNinja -DCMAKE_BUILD_TYPE=Release '-DCMAKE_CXX_FLAGS_RELEASE=-O2 -g0' -DENABLE_WALLET=OFF -DENABLE_IPC=OFF -DWITH_ZMQ=OFF -DBUILD_TESTS=ON -DBUILD_GUI=OFF
else
  test "$(git -C pages-core branch --show-current)" = "research/$name"
  git -C pages-core diff --check "$(cat pmaster/commit)" HEAD
  git -C pages-core diff --numstat "$(cat pmaster/commit)" HEAD
  git -C pages-core format-patch --no-signature -1 --stdout > "$project/patches/$name.mbox"
  git -C pages-core diff "$(cat pmaster/commit)" HEAD > "$project/patches/$name-master.patch"
fi
ninja -C pages-build -j4 bitcoind bitcoin-cli test_bitcoin
mkdir -p "$name/bin"
cp -p pages-build/bin/{bitcoind,bitcoin-cli,test_bitcoin} "$name/bin/"
cp -p pages-build/src/libleveldb.a "$name/"
git -C pages-core rev-parse HEAD >"$name/commit"
sha256sum "$name/bin/bitcoind" "$name/libleveldb.a"
