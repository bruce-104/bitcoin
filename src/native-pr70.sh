#!/bin/bash
# Comparison build only, after replication. Keeps exact stock binaries under stock/bin.
set -euo pipefail
core=65800c81b1aa85d1e5f4b0a9d515891d38cc1d15
up=f1fa37152556c29802428942ad4c3ab240009844
test "$(git -C bitcoin rev-parse HEAD)" = "$core"
test "$(git -C bitcoin branch --show-current)" = research/leveldb-readahead
test -z "$(git -C bitcoin status --porcelain --untracked-files=no)"
if ! test -d refs70/.git; then
  git init -q refs70
  git -C refs70 remote add origin https://github.com/bitcoin-core/leveldb-subtree.git
  git -C refs70 fetch --depth=2 origin "$up"
fi
test "$(git -C refs70 rev-parse "$up^1^{tree}")" = "$(git -C bitcoin rev-parse HEAD:src/leveldb)"
mkdir -p stock/bin
for t in bitcoind bitcoin-cli test_bitcoin;do
  if test -e "stock/bin/$t"; then cmp "build/bin/$t" "stock/bin/$t"; else cp -p "build/bin/$t" stock/bin/; fi
done
git -C refs70 format-patch -1 --stdout --no-signature "$up" > lab/patches/upstream-70.mbox
git -C bitcoin -c user.name="Read-ahead lab" -c user.email="lab@localhost" am --directory=src/leveldb ../lab/patches/upstream-70.mbox
test "$(git -C bitcoin rev-parse HEAD:src/leveldb)" = "$(git -C refs70 rev-parse "$up^{tree}")"
git -C bitcoin diff --check "$core"..HEAD
git -C bitcoin diff --stat "$core"..HEAD
git -C bitcoin show -s --format='%H %s'
ninja -C build -j"${JOBS:-4}" bitcoind bitcoin-cli test_bitcoin
mkdir -p prefetch/bin
cp -p build/bin/{bitcoind,bitcoin-cli,test_bitcoin} prefetch/bin/
sha256sum stock/bin/bitcoind prefetch/bin/bitcoind
