#!/bin/bash
# Run from the parent of lab/, after installing build dependencies.
set -euo pipefail
ref=65800c81b1aa85d1e5f4b0a9d515891d38cc1d15
if ! test -d bitcoin; then
  git init bitcoin
  git -C bitcoin remote add origin https://github.com/bitcoin/bitcoin.git
  git -C bitcoin fetch --depth=1 origin "$ref"
  git -C bitcoin switch -c research/leveldb-readahead FETCH_HEAD
fi
test "$(git -C bitcoin rev-parse HEAD)" = "$ref"
test -z "$(git -C bitcoin status --porcelain --untracked-files=no)"
cmake -S bitcoin -B build -GNinja -DCMAKE_BUILD_TYPE=Release '-DCMAKE_CXX_FLAGS_RELEASE=-O2 -g0' -DENABLE_WALLET=OFF -DENABLE_IPC=OFF -DWITH_ZMQ=OFF -DBUILD_TESTS=ON -DBUILD_GUI=OFF
ninja -C build -j"${JOBS:-4}" bitcoind bitcoin-cli test_bitcoin
python3 lab/src/instrument.py bitcoin build instruments
