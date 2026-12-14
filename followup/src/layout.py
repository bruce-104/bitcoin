"""Link order control. Move unchanged iterator objects to a common place in the link order.
No instructions or flags within any of the compiled objects are edited. Restore the research branch.
"""
import hashlib,json,shlex,subprocess as sp
from pathlib import Path
from replay import sha
top=Path.cwd()
lab=top/'lab/followup'
def git(*args):return sp.check_output(['git','-C','bitcoin',*args],text=True).strip()
def sigs(file):
    out={}
    names=('::DBIter::Next()', '::MergingIterator::Next()', '::Block::Iter::Next()', '::Block::Iter::ParseNextKey()', '::TwoLevelIterator::Next()', 'CCoinsViewDBCursor::Next()', 'CCoinsViewDBCursor::GetValue(Coin&) const')
    for line in sp.check_output(['nm','-S','-C',file],text=True).splitlines():
        for name in names:
            if line.endswith(name):
                addr,size=line.split()[:2]
                out[name]={'address':addr,'size':size}
    assert len(out)==len(names),out
    return out
def build(name):
    sp.run(['ninja','-C','build','-j4','bitcoind','bitcoin-cli','test_bitcoin'],check=True)
    assert sha(Path('build/bin/bitcoind'))==sha(Path(name)/'bin/bitcoind'), name
    assert sha(Path('build/src/libleveldb.a'))==sha(Path(name)/'libleveldb.a')
def relink(name):
    out=top/('layout'+name)
    (out/'bin').mkdir(parents=True,exist_ok=True)
    binary=out/'bin/bitcoind'
    src=top/name/'bin/bitcoind'
    cmds=sp.check_output(['ninja','-C','build','-t','commands','bitcoind'],text=True).splitlines()
    args=shlex.split(cmds[-1].split(' && ')[1])
    args=[a for a in args if not a.startswith('-Wl,--dependency-file')]
    args[args.index('-o')+1]=str(binary)
    obj=[]
    for item in ('db_iter','iterator','merger','block','two_level_iterator'):
        file=out/(item+'.cc.o')
        file.write_bytes(sp.check_output(['ar','p',top/name/'libleveldb.a',file.name]))
        assert file.stat().st_size>0
        obj.append(file)
    i=args.index('src/libleveldb.a')
    sp.run([*args[:i],*obj,*args[i:]],cwd='build',check=True)
    return dict(commit=git('rev-parse','HEAD'),original_sha256=sha(src),layout_sha256=sha(binary),
                objects={f.name:sha(f) for f in obj},original=sigs(src),layout=sigs(binary))
branch='research/leveldb-selective'
assert git('branch','--show-current')==branch and not git('status','--porcelain')
report={}
try:
    for arm in ['latest','point']:
        git('switch','--detach',(top/arm/'commit').read_text().strip())
        build(arm)
        report[arm]=relink(arm)
finally:
    git('switch',branch)
    build('guard')
report['guard']=relink('guard')
(lab/'results/layout.json').write_text(json.dumps(report,indent=2)+'\n')
for arm in ['point','guard']:
    print(arm,'all five iterator objects identical',report['latest']['objects']==report[arm]['objects'])
    for n in report[arm]['layout']:
        a,b=report['latest'],report[arm]
        print(n,'original',a['original'][n]['address'],b['original'][n]['address'],
              'reordered',a['layout'][n]['address'],b['layout'][n]['address'])
