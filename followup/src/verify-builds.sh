#!/bin/bash
# Local audit of the pristine native build, diagnostic links and new source branch.
source lab/followup/src/env.sh
base=9cbb313207efe4cb5a72134e82daa72c2477633a
pr=f1fa37152556c29802428942ad4c3ab240009844
test -z "$(git -C bitcoin status --porcelain)"
test "$(git -C bitcoin rev-parse "$base:src/leveldb")" = "$(git -C bitcoin rev-parse 65800c81:src/leveldb)"
test "$(git -C bitcoin rev-parse "$(cat point/commit):src/leveldb")" = "$(git -C refs70 rev-parse "$pr^{tree}")"
test "$(git -C bitcoin rev-parse "$(cat point/commit)~1")" = "$base"
for name in guard resident;do
    branch=research/leveldb-selective
    patch=combined.patch
    if test "$name" = resident; then branch=research/leveldb-resident;patch=resident-combined.patch;fi
    test "$(git -C bitcoin rev-parse "$branch")" = "$(cat "$name/commit")"
    test "$(git -C bitcoin rev-parse "$branch~1")" = "$(cat point/commit)"
    git -C bitcoin diff --check "$base" "$branch"
    git -C bitcoin diff "$base" "$branch" | cmp - "$lab2/patches/$patch"
    git -C bitcoin log -3 --format='%H %s' "$branch"
    git -C bitcoin diff --numstat "$base" "$branch"
done
case "$(git -C bitcoin branch --show-current)" in
    research/leveldb-selective) name=guard ;;
    research/leveldb-resident) name=resident ;;
    research/leveldb-point) name=point ;;
    *) exit 1 ;;
esac
test "$(git -C bitcoin rev-parse HEAD)" = "$(cat "$name/commit")"
cmp "$name/bin/bitcoind" build/bin/bitcoind
cmp "$name/libleveldb.a" build/src/libleveldb.a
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
for file in ('native.sha256','controls.sha256','resident.sha256'):
    for line in (p/file).read_text().splitlines():
        h,name=line.split()
        assert sha(Path(name)/'bin/bitcoind')==h,(name,h)
for name,d in json.loads((p/'layout.json').read_text()).items():
    assert Path(name,'commit').read_text().strip()==d['commit']
    assert sha(Path('layout'+name,'bin/bitcoind'))==d['layout_sha256']
    for obj,h in d['objects'].items():assert sha(Path('layout'+name,obj))==h
print('Pinned executables, relinked objects, manifests and local tree checked.')
PY
