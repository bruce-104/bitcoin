#!/bin/bash
# Independent second prototype derived directly from the PR import.
source lab/followup/src/env.sh
test "$(git -C bitcoin branch --show-current)" = research/leveldb-selective
test -z "$(git -C bitcoin status --porcelain)"
test ! -e resident/bin/bitcoind
test "$(git -C bitcoin rev-parse HEAD~1)" = "$(cat point/commit)"
git -C bitcoin switch -c research/leveldb-resident HEAD~1
git -C bitcoin apply ../lab/followup/patches/resident.patch
git -C bitcoin add src/leveldb/util/env_posix.cc
git -C bitcoin -c user.name="Read-ahead lab" -c user.email="lab@localhost" commit -m 'leveldb: back off on point prefetch after repeated sampled hits'
git -C bitcoin diff --check "$(cat latest/commit)" HEAD
git -C bitcoin format-patch -1 --stdout --no-signature > "$lab2/patches/resident.mbox"
git -C bitcoin diff "$(cat latest/commit)" HEAD > "$lab2/patches/resident-combined.patch"
git -C bitcoin diff --numstat "$(cat latest/commit)" HEAD
ninja -C build -j3 bitcoind bitcoin-cli test_bitcoin
mkdir -p resident/bin
cp -p build/bin/{bitcoind,bitcoin-cli,test_bitcoin} resident/bin/
cp -p build/src/libleveldb.a resident/
git -C bitcoin rev-parse HEAD | tee resident/commit
sha256sum resident/bin/bitcoind resident/libleveldb.a
python3 "$lab2/src/link_resident.py"
git -C bitcoin switch research/leveldb-selective
ninja -C build -j3 bitcoind bitcoin-cli test_bitcoin
cmp build/bin/bitcoind guard/bin/bitcoind
