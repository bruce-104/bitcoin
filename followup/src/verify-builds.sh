#!/bin/bash
# Local audit of the pristine native build, diagnostic links and new source branch.
source lab/followup/src/env.sh
base=9cbb313207efe4cb5a72134e82daa72c2477633a
pr=f1fa37152556c29802428942ad4c3ab240009844
test "$(git -C bitcoin branch --show-current)" = research/leveldb-selective
test -z "$(git -C bitcoin status --porcelain)"
test "$(git -C bitcoin rev-parse HEAD~2)" = "$base"
test "$(git -C bitcoin rev-parse HEAD~1:src/leveldb)" = "$(git -C refs70 rev-parse "$pr^{tree}")"
test "$(git -C bitcoin rev-parse "$base:src/leveldb")" = "$(git -C bitcoin rev-parse 65800c81:src/leveldb)"
git -C bitcoin diff --check "$base" HEAD
git -C bitcoin diff "$base" HEAD | cmp - "$lab2/patches/combined.patch"
git -C bitcoin apply --reverse --check "$lab2/patches/guard.patch"
git -C bitcoin apply --reverse --check "$lab2/patches/combined.patch"
git -C bitcoin log -3 --format='%H %s'
git -C bitcoin diff --numstat "$base" HEAD
cmp guard/bin/bitcoind build/bin/bitcoind
cmp guard/libleveldb.a build/src/libleveldb.a
sha256sum -c "$lab2/results/tests/qa.txt"
for f in fixture blocks-36 blocks-288 result-36 result-288; do
    old="$f"
    if test "$f" = fixture; then old="steady-fixture";fi
    cmp "data/steady/$f.json" "lab/results/$old.json"
done
python3 - <<'PY'
from pathlib import Path
from replay import sha
import json
p=Path('lab/followup/results')
for file in ('native.sha256','controls.sha256'):
    for line in (p/file).read_text().splitlines():
        h,name=line.split()
        assert sha(Path(name)/'bin/bitcoind')==h,(name,h)
for name,d in json.loads((p/'layout.json').read_text()).items():
    assert Path(name,'commit').read_text().strip()==d['commit']
    assert sha(Path('layout'+name,'bin/bitcoind'))==d['layout_sha256']
    for obj,h in d['objects'].items():assert sha(Path('layout'+name,obj))==h
print('Pinned executables, relinked objects, manifests and local tree checked.')
PY
