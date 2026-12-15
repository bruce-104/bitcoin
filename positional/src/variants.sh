#!/bin/bash
source lab/fifo/src/env.sh
out="$PWD/lab/positional"
commit_local(){
    git -C pages-core -c user.name='Read-ahead lab' -c user.email=lab@localhost "$@"
}
test "$(git -C pages-core rev-parse HEAD)" = "$(cat ppoint/commit)"
cmp ppoint/bin/bitcoind pages-build/bin/bitcoind
cmp ppoint/libleveldb.a pages-build/src/libleveldb.a
for name in rcopy rkeep;do
    if [ "${1:-}" != staged ] || [ "$name" != rcopy ];then
        commit_local switch -c "research/$name"
        python3 "$out/src/change.py" "$name"
    fi
    test "$(git -C pages-core branch --show-current)" = "research/$name"
    commit_local diff --check
    commit_local diff > "$out/patches/$name.patch"
    commit_local add src/leveldb
    if [ "$name" = rcopy ];then
        commit_local commit -m 'research: try exact positional data reads for point cache misses and keep scans mapped'
    else
        commit_local commit -m 'research: allow copied point blocks to enter the normal LevelDB block cache'
    fi
    commit_local diff "$(cat ppoint/commit)" HEAD >"$out/patches/$name-precise.patch"
    bash "$out/src/build.sh" "$name" >"$out/results/build/$name.log" 2>&1
    if grep -E 'warning:|error:' "$out/results/build/$name.log";then exit 1;fi
done
commit_local bundle create "$out/patches/positional.bundle" research/ppoint research/rcopy research/rkeep "^$(cat pmaster/commit)"
commit_local bundle verify "$out/patches/positional.bundle"
