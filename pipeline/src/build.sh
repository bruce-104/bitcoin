#!/bin/bash
# Run from the common parent of lab/, bitcoin/, build/ and the saved binaries.
source lab/pipeline/src/env.sh
for name in "$@"; do
  test -z "$(git -C bitcoin status --porcelain)"
  test ! -e "$name/bin/bitcoind"
  test -s "$project/patches/$name.patch"
  test -s "$project/patches/$name.description"
  git -C bitcoin switch -c "research/$name" "$(cat point/commit)"
  git -C bitcoin apply --index "$project/patches/$name.patch"
  git -C bitcoin diff --cached --check
  git -C bitcoin -c user.email=lab@localhost -c user.name='Read-ahead lab' commit -F "$project/patches/$name.description"
  bash "$project/src/save.sh" "$name"
done
