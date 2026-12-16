#!/bin/bash
# Only replays the immutable recorded trace against the library. No node or I/O timing.
source lab/fifo/src/env.sh
study=lab/positional
temp=$(mktemp -d "$TMPDIR/positional-lru.XXXXXX")
g++ -std=c++20 -O2 -pthread -Ipages-core/src/leveldb/include "$study/src/capacity.cc" \
    rkeep/libleveldb.a pages-build/src/libcrc32c.a -o "$temp/measure"
sha256sum rkeep/libleveldb.a > "$study/results/capacity.sha256"
python3 - <<'PY_TRACE' | "$temp/measure" >"$study/results/capacity.csv"
from pathlib import Path
import gzip,json,struct,sys
s=Path('lab/pointcost/results/replays/capture-288-default-cold-01-pointtrace')
v=json.loads((s/'boundaries.json').read_text())
sys.stdout.buffer.write(struct.pack('<289I',*[n-v[0] for n in v]))
sys.stdout.buffer.write(gzip.open(s/'trace.bin.gz','rb').read())
PY_TRACE
unlink "$temp/measure"
rmdir "$temp"
