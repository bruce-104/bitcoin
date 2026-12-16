#!/bin/bash
set -euo pipefail
source lab/fifo/src/env.sh
project="$(cd "$(dirname "$0")"/..;pwd)"
name=${1:?}
test -z "$(git -C pages-core status --porcelain)"
test ! -e "$name/bin/bitcoind"
git -C pages-core show -s --format='%H %ci %s'
if [ "$name" = nmaster ]; then
  test "$(git -C pages-core rev-parse HEAD)" = 7089f549fc8a2d5cecc37e69ce5777e4dabf061a
  cmake -S pages-core -B pages-build -GNinja -DCMAKE_BUILD_TYPE=Release '-DCMAKE_CXX_FLAGS_RELEASE=-O2 -g0' -DENABLE_WALLET=OFF -DENABLE_IPC=OFF -DWITH_ZMQ=OFF -DBUILD_TESTS=ON -DBUILD_GUI=OFF
else
  test "$(git -C pages-core branch --show-current)" = "research/$name"
  git -C pages-core diff --check "$(cat nmaster/commit)" HEAD
  git -C pages-core diff --numstat "$(cat nmaster/commit)" HEAD
  git -C pages-core format-patch --no-signature -1 --stdout > "$project/patches/$name.mbox"
  git -C pages-core diff "$(cat nmaster/commit)" HEAD > "$project/patches/$name-master.patch"
fi
ninja -C pages-build -j4 bitcoind bitcoin-cli test_bitcoin
mkdir -p "$name/bin"
cp -p pages-build/bin/{bitcoind,bitcoin-cli,test_bitcoin} "$name/bin/"
cp -p pages-build/src/libleveldb.a "$name/"
git -C pages-core rev-parse HEAD >"$name/commit"
sha256sum "$name/bin/bitcoind" "$name/libleveldb.a"
