#!/bin/bash
# From the common workspace. Requires a saved unmodified pmaster build.
source lab/fifo/src/env.sh
project="$(cd "$(dirname "$0")"/..;pwd)"
master=$(cat pmaster/commit)
test "$master" = f1a8c07a0728a37819f29d5d2fd3d856e948f981
test "$(git -C pages-core rev-parse HEAD)" = "$master"
test -z "$(git -C pages-core status --porcelain)"
branch_git(){
    git -C pages-core -c user.name="Read-ahead lab" -c user.email=lab@localhost "$@"
}
build_arm(){
    bash "$project/src/build.sh" "$1" >"$project/results/build/$1.log" 2>&1
    if grep -E 'warning:|error:' "$project/results/build/$1.log"; then return 1; fi
}
branch_git switch -c research/ppoint
branch_git am --directory=src/leveldb "$PWD/lab/patches/upstream-70.mbox"
test "$(branch_git rev-parse HEAD:src/leveldb)" = "$(git -C refs70 rev-parse 'f1fa37152556c29802428942ad4c3ab240009844^{tree}')"
build_arm ppoint
branch_git switch -c research/pordered
branch_git apply "$PWD/lab/fifo/patches/fifo12.patch"
branch_git apply "$PWD/lab/fifo/patches/tidy.patch"
branch_git add src
branch_git commit -m 'research: stage ordered groups of twelve prevouts with the tested decoder cleanup'
build_arm pordered
branch_git switch -c research/pbulk
branch_git apply "$project/patches/pbulk.patch"
branch_git add src/leveldb/db/table_cache.{h,cc}
branch_git commit -m 'research: bound the initial table suffix hint to staged lookup opens'
build_arm pbulk
branch_git bundle create "$project/patches/pages.bundle" research/ppoint research/pordered research/pbulk "^$master"
branch_git bundle verify "$project/patches/pages.bundle"
