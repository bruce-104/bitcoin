"""Bind binary and library digests to the core Git trees and cumulative patches."""
import csv, hashlib, os, subprocess as sp, tempfile
from pathlib import Path
base=Path(__file__).resolve().parents[1]
def hashfile(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def git(*args,**kw):return sp.check_output(['git','-C','pages-core',*args],**kw).decode().strip()
def commit(name):return Path(name,'commit').read_text().strip()
master=commit('pmaster')
assert master=='f1a8c07a0728a37819f29d5d2fd3d856e948f981'
assert not git('status','--porcelain')
assert git('rev-parse','HEAD')==commit('slead')
assert git('rev-parse',commit('ppoint')+':src/leveldb')==sp.check_output(['git','-C','refs70','rev-parse','f1fa37152556c29802428942ad4c3ab240009844^{tree}']).decode().strip()
with (base/'results/builds.csv').open('w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('arm commit tree parent binary archive added removed test_added test_removed'.split())
    parent=''
    for arm in ['pmaster','ppoint','sroll','slead']:
        c=commit(arm)
        tree=git('rev-parse',c+'^{tree}')
        git('diff','--check',master,c)
        counts=[0]*4
        for line in git('diff','--numstat',master,c).splitlines():
            a,b,name=line.split('\t')
            assert name.startswith('src/leveldb/') or name in ['src/coins.cpp','src/coins.h','src/dbwrapper.cpp','src/dbwrapper.h','src/txdb.cpp','src/txdb.h','src/test/coinsviewoverlay_tests.cpp']
            i=2 if name.endswith('_test.cc') or name.startswith('src/test/') else 0
            counts[i]+=int(a)
            counts[i+1]+=int(b)
        if parent:
            if arm=="ppoint":assert c=="ebb1bb701e869c09baf745f4efc122d7b165a71c"
            assert c==git('rev-parse','research/'+arm)
            assert parent==git('rev-parse',c+'^')
            with tempfile.TemporaryDirectory(dir='tmp') as d:
                e=dict(os.environ,GIT_INDEX_FILE=str(Path(d,'index').resolve()))
                for ref,patch in [(master,arm+'-master.patch'),(parent,arm+'.mbox')]+([(parent,arm+'.patch')] if arm in ('sroll','slead') else []):
                    git('read-tree',ref,env=e)
                    git('apply','--cached',str(base/'patches'/patch),env=e)
                    assert git('write-tree',env=e)==tree
        exe=hashfile(Path(arm,'bin/bitcoind'))
        lib=hashfile(Path(arm,'libleveldb.a'))
        if arm=='slead':
            assert exe==hashfile(Path('pages-build/bin/bitcoind'))
            assert lib==hashfile(Path('pages-build/src/libleveldb.a'))
        log=(base/f'results/build/{arm}.log').read_text()
        assert exe in log and lib in log and c in log
        out.writerow([arm,c,tree,parent,exe,lib,*counts])
        parent=c
        print('Verified',arm,c,*counts)
print('Independent reader',hashfile(Path('stock/bin/bitcoind')))
