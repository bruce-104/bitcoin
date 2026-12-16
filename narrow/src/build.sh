#!/bin/bash
set -euo pipefail
out=lab/narrow/results
for name in "$@";do
    mkdir -p "narrow/headers/$name"
    git -C pages-core archive "$(cat "$name/commit")" src/leveldb |tar -x -C "narrow/headers/$name"
    base=narrow/headers/$name/src/leveldb
    g++ -std=c++20 -DLEVELDB_PLATFORM_POSIX=1 -fno-access-control -O2 -pthread -static -I"$base" -I"$base/include" lab/narrow/src/read.cc "$name/libleveldb.a" pages-build/src/libcrc32c.a -Wl,--wrap=posix_madvise -o "narrow/$name"
    sha256sum "$name/libleveldb.a" "narrow/$name" >"$out/$name.sha256"
done
if [[ " $* " == *" pmaster "* ]];then
    for i in 0 1;do narrow/pmaster prepare "$i" narrow/tables < "$out/calls.txt";done >narrow/queries 2>"$out/reference.log"
    sha256sum narrow/queries narrow/tables.img >"$out/inputs.sha256"
fi
