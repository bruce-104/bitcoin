#!/bin/bash
source lab/pointcost/src/env.sh
test "$(git -C bitcoin branch --show-current)" = research/leveldb-point
test -z "$(git -C bitcoin status --porcelain)"
test ! -e pointtrace/bin/bitcoind
git -C bitcoin switch -c research/point-trace
python3 - <<'PY'
from pathlib import Path
f=Path('bitcoin/src/leveldb/util/env_posix.cc')
s=f.read_text()
old='::posix_madvise(mmap_base_ + start, end - start, POSIX_MADV_WILLNEED);'
assert s.count(old)==1
s=s.replace(old,'RecordPrefetch(mmap_base_, start, off, end, filename_, page_size);')
mark='// Implements random read access in a file using mmap().'
assert s.count(mark)==1
f.write_text(s.replace(mark,Path('lab/pointcost/src/trace.inc').read_text()+'\n'+mark))
PY
git -C bitcoin diff --check
git -C bitcoin diff > "$project/patches/trace.patch"
git -C bitcoin add src/leveldb
git -C bitcoin -c user.email=lab@localhost -c user.name="Read-ahead lab" commit -m "lab: trace point spans and per-page residency before issuing hints"
ninja -C build -j3 bitcoind
mkdir -p pointtrace/bin
cp -p build/bin/bitcoind pointtrace/bin/
git -C bitcoin rev-parse HEAD >pointtrace/commit
sha256sum pointtrace/bin/bitcoind
git -C bitcoin switch research/leveldb-point
ninja -C build -j3 bitcoind
cmp build/bin/bitcoind point/bin/bitcoind
