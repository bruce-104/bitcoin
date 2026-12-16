#!/bin/bash
source lab/fifo/src/env.sh
tip=4832a03363ca1b796589556ec9ffce155dcddda3
git -C pages-core show --no-patch --format='%H %s' "$tip"
git -C pages-core diff --stat "$(cat vmaster/commit)" "$tip"
scratch=$(mktemp -d "$TMPDIR/sindex.XXXXXX")
export GIT_INDEX_FILE="$scratch/index"
for arm in vgroup vfile bcap; do
    git -C pages-core read-tree "$tip"
    git -C pages-core apply --cached "$PWD/lab/budget/patches/$arm-master.patch"
    echo "$arm applied on $tip, tree $(git -C pages-core write-tree)"
done
