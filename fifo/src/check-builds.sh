#!/bin/bash
# Local verification, to be run from the parent of lab/ and bitcoin/.
source lab/fifo/src/env.sh
base=9cbb313207efe4cb5a72134e82daa72c2477633a
test "$(cat latest/commit)" = "$base"
test "$(cat point/commit)" = "68df0982e77cb40cb1a6a1cf582a20af48d635a9"
test "$(git -C bitcoin rev-parse "$(cat point/commit):src/leveldb")" = "$(git -C refs70 rev-parse 'f1fa37152556c29802428942ad4c3ab240009844^{tree}')"
test -z "$(git -C bitcoin status --porcelain)"
test -z "$(find data/steady/pending -mindepth 1 -maxdepth 1 -print -quit)"
branch=$(git -C bitcoin branch --show-current)
case "$branch" in
  research/leveldb-point) active=point ;;
  research/point-defer) active=defer ;;
  research/*) active=${branch#research/} ;;
  *) exit 1 ;;
esac
test "$(git -C bitcoin rev-parse HEAD)" = "$(cat "$active/commit")"
cmp "$active/bin/bitcoind" build/bin/bitcoind
cmp "$active/libleveldb.a" build/src/libleveldb.a
sha256sum -c "$project/results/tests/qa.txt"
for f in fixture blocks-36 blocks-288 result-36 result-288; do
    old="$f"
    if test "$f" = fixture; then old="steady-fixture";fi
    cmp "data/steady/$f.json" "lab/results/$old.json"
done
python3 - <<'PY'
from pathlib import Path
from replay import sha
import subprocess as sp,csv
import tempfile,os
project=Path('lab/fifo')
def git(*a,**kw):return sp.check_output(['git','-C','bitcoin',*a],**kw).decode().strip()
with (project/'results/builds.csv').open('w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['arm','commit','parent','binary','archive','added','removed','test_added','test_removed'])
    for arm in 'latest point defer pipeline12 pipeline12defer fifo12 fifoserial fifo48 fifo12defer fifo12tidy'.split():
        commit=Path(arm,'commit').read_text().strip()
        parent=git('rev-parse',commit+'^')
        if arm!='latest':
            ref={'point':'research/leveldb-point','defer':'research/point-defer'}.get(arm,'research/'+arm)
            assert git('rev-parse',ref)==commit
            assert parent==Path('latest' if arm=='point' else 'point' if arm in ['defer','pipeline12','pipeline12defer','fifo12'] else 'fifo12defer' if arm=='fifo12tidy' else 'fifo12','commit').read_text().strip()
        base=Path('latest/commit').read_text().strip()
        git('diff','--check',base,commit)
        n=[0,0,0,0]
        for l in git('diff','--numstat',base,commit).splitlines():
            plus,minus,name=l.split('\t')
            assert name.startswith('src/leveldb/') or name in {'src/coins.cpp','src/coins.h','src/dbwrapper.cpp','src/dbwrapper.h','src/txdb.cpp','src/txdb.h','src/test/coinsviewoverlay_tests.cpp'}
            j=2 if name.endswith('_test.cc') or name.startswith('src/test/') else 0
            n[j]+=int(plus)
            n[j+1]+=int(minus)
        if arm not in ('latest','point'):
            folder=project.parent/'pointcost' if arm=='defer' else project.parent/'pipeline' if arm.startswith('pipeline') else project
            patch=(folder/'patches'/(arm+'.patch')).resolve()
            # Apply in a fresh, temporary index and match the committed tree.
            with tempfile.TemporaryDirectory(dir='tmp') as temp:
                e=dict(os.environ,GIT_INDEX_FILE=str(Path(temp,'index').resolve()))
                def verify_patch(ancestor,path):
                    git('read-tree',ancestor,env=e)
                    git('apply','--cached',str(path),env=e)
                    assert git('write-tree',env=e)==git('rev-parse',commit+'^{tree}')
                verify_patch(parent,patch)
                verify_patch(parent,patch.with_suffix('.mbox'))
                if arm.startswith(('pipeline','fifo')):
                    verify_patch(base,patch.with_name(arm+'-master.patch'))
        lib=Path(arm,'libleveldb.a')
        out.writerow([arm,commit,parent,sha(Path(arm,'bin/bitcoind')),sha(lib) if lib.exists() else '',*n])
        print('checked',arm,commit,*n)
PY
git -C bitcoin bundle verify "$project/patches/fifo.bundle"
