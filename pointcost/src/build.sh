#!/bin/bash
# Fresh local research branches, one alternative per branch. Keep build/ on the last.
source lab/pointcost/src/env.sh
for name in "$@";do
  test -z "$(git -C bitcoin status --porcelain)"
  test ! -e "$name/bin/bitcoind"
  test -s "$project/patches/$name.patch"
  test -s "$project/patches/$name.description"
  base=point
  if test "$name" = plainread; then base=latest; fi
  git -C bitcoin switch -c "research/point-$name" "$(cat "$base/commit")"
  git -C bitcoin apply "$project/patches/$name.patch"
  git -C bitcoin diff --check
  git -C bitcoin add src/leveldb
  git -C bitcoin -c user.email=lab@localhost -c user.name='Read-ahead lab' commit -F "$project/patches/$name.description"
  git -C bitcoin rev-parse HEAD
  git -C bitcoin diff --numstat "$(cat latest/commit)" HEAD
  git -C bitcoin format-patch --no-signature -1 --stdout > "$project/patches/$name.mbox"
  ninja -C build -j4 bitcoind bitcoin-cli test_bitcoin
  mkdir -p "$name/bin"
  cp -p build/bin/{bitcoind,bitcoin-cli,test_bitcoin} "$name/bin/"
  cp -p build/src/libleveldb.a "$name/"
  git -C bitcoin rev-parse HEAD >"$name/commit"
  sha256sum "$name/bin/bitcoind" "$name/libleveldb.a"
done
