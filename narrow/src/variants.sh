#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/narrow"
base=7089f549fc8a2d5cecc37e69ce5777e4dabf061a
coregit(){ git -C pages-core -c user.name='Read-ahead lab' -c user.email=lab@localhost "$@"; }
test -z "$(coregit status --porcelain)"
coregit switch --detach "$base"
bash "$study/src/node.sh" nmaster >"$study/results/build/nmaster.log" 2>&1
coregit switch -c research/npoint
coregit am "$PWD/lab/positional/patches/ppoint.mbox"
test "$(coregit rev-parse HEAD:src/leveldb)" = "$(coregit rev-parse research/ppoint:src/leveldb)"
bash "$study/src/node.sh" npoint >"$study/results/build/npoint.log" 2>&1
coregit switch -c research/ntail
python3 - <<'PY'
from pathlib import Path
p=Path('pages-core/src/leveldb/table/table.cc')
s=p.read_text()
where='  char footer_space[Footer::kEncodedLength];'
assert s.count(where)==1
s=s.replace(where,'''  // The footer, index and filter of a large filtered SST are read together
  // on open. Bound the first fault by hinting a suffix of at most 1 MiB.
  // The ordinary reads below still handle other metadata sizes.
  if (options.filter_policy != nullptr && size >= (1U << 20)) {
    const size_t tail = size >= (32U << 20) ? (1U << 20) : size / 32;
    file->Prefetch(size - tail, tail);
  }

'''+where)
p.write_text(s)
PY
coregit diff --check
coregit diff > "$study/patches/ntail-point.patch"
coregit add src/leveldb/table/table.cc
coregit commit -m 'research: bound the initial mapped read of large filtered tables'
bash "$study/src/node.sh" ntail >"$study/results/build/ntail.log" 2>&1
coregit bundle create "$study/patches/narrow.bundle" research/npoint research/ntail "^$base"
coregit bundle verify "$study/patches/narrow.bundle"
bash "$study/src/build.sh" nmaster npoint ntail
bash "$study/src/suites.sh" ntail
bash "$study/src/extra.sh" ntail >"$study/results/tests/ntail-extra.log" 2>&1
date -u
