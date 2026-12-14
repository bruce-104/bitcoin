#!/bin/bash
# From a fresh checkout with a configured build/ and no existing research refs.
# This does not overwrite any saved executable.
source lab/pipeline/src/env.sh
base=9cbb313207efe4cb5a72134e82daa72c2477633a
test -z "$(git -C bitcoin status --porcelain)"
git -C bitcoin cat-file -e "$base^{commit}"
git -C bitcoin bundle verify "$project/patches/point-pipeline.bundle"
git -C bitcoin fetch "$project/patches/point-pipeline.bundle" 'refs/heads/research/*:refs/heads/research/*'
for arm in stock latest point defer pipeline4 pipeline12 tighttail widetail pipeline12defer;do
  test ! -e "$arm/bin/bitcoind"
  case "$arm" in
    stock) git -C bitcoin switch --detach 65800c81b1aa85d1e5f4b0a9d515891d38cc1d15 ;;
    latest) git -C bitcoin switch --detach "$base";;
    point) git -C bitcoin switch research/leveldb-point ;;
    defer) git -C bitcoin switch research/point-defer ;;
    *) git -C bitcoin switch "research/$arm";;
  esac
  mkdir -p "$arm/bin"
  ninja -C build -j4 bitcoind bitcoin-cli test_bitcoin
  cp -p build/bin/{bitcoind,bitcoin-cli,test_bitcoin} "$arm/bin/"
  cp -p build/src/libleveldb.a "$arm/"
  git -C bitcoin rev-parse HEAD >"$arm/commit"
  sha256sum "$arm/bin/bitcoind" "$arm/libleveldb.a"
done
