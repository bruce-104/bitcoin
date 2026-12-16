#!/bin/bash
# Compile the ordinary POSIX fallback on this Linux host. No cross-build claim.
source lab/fifo/src/env.sh
test "$(git -C pages-core rev-parse HEAD)" = "$(cat rkeep/commit)"
study=lab/positional
work=$(mktemp -d "$TMPDIR"/positional-fallback.XXXXXX)
flags=(-std=c++20 -O2 -pthread -DLEVELDB_PLATFORM_POSIX=1 -DHAVE_O_CLOEXEC=1
       -DHAVE_FDATASYNC=1 -DHAVE_FULLFSYNC=0 -DHAVE_SNAPPY=0 -DHAVE_CRC32C=1
       -Ipages-core/src/leveldb -Ipages-core/src/leveldb/include -Ipages-core/src/crc32c/include)
g++ "${flags[@]}" -Wall -Wextra -Werror -U__linux__ -c pages-core/src/leveldb/util/env_posix.cc -o "$work/env_posix.cc.o"
nm -u "$work/env_posix.cc.o" > "$work/symbols"
if grep -E 'posix_(f|m)advise' "$work/symbols";then exit 1;fi
cp rkeep/libleveldb.a "$work/fallback.a"
ar rs "$work/fallback.a" "$work/env_posix.cc.o"
g++ "${flags[@]}" "$study/src/faults.cc" "$work/fallback.a" pages-build/src/libcrc32c.a \
    -Wl,--wrap=pread -Wl,--wrap=posix_madvise -Wl,--wrap=posix_fadvise -o "$work/portable"
for test in {1..5};do
    for mmap in 0 1;do
        "$work/portable" "$work/table.ldb" fallback "$mmap"
    done
done
for file in portable symbols env_posix.cc.o fallback.a;do unlink "$work/$file";done
rmdir "$work"
