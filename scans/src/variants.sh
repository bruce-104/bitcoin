#!/bin/bash
source lab/fifo/src/env.sh
work="$PWD/lab/scans"
commit_source(){
  git -C pages-core -c user.name='Read-ahead lab' -c user.email=lab@localhost "$@"
}
test "$(git -C pages-core rev-parse HEAD)" = "$(cat ppoint/commit)"
test -z "$(git -C pages-core status --porcelain)"
cmp ppoint/bin/bitcoind pages-build/bin/bitcoind
cmp ppoint/libleveldb.a pages-build/src/libleveldb.a
for name in sroll slead;do
    commit_source switch -c "research/$name"
    python3 "$work/src/prepare.py" "$name"
    commit_source diff --check
    commit_source diff >"$work/patches/$name.patch"
    commit_source add src/leveldb/table/{table.cc,two_level_iterator.cc,two_level_iterator.h}
    if [ "$name" = sroll ];then
        commit_source commit -m 'research: bound read-ahead to forward table walks that cross four data blocks'
    else
        commit_source commit -m 'research: ask for a small initial range on a non-filling table seek'
    fi
    commit_source diff "$(cat ppoint/commit)" HEAD >"$work/patches/$name-precise.patch"
    bash "$work/src/build.sh" "$name" >"$work/results/build/$name.log" 2>&1
    if grep -E 'warning:|error:' "$work/results/build/$name.log"; then exit 1;fi
done
commit_source bundle create "$work/patches/scans.bundle" research/ppoint research/sroll research/slead "^$(cat pmaster/commit)"
commit_source bundle verify "$work/patches/scans.bundle"
