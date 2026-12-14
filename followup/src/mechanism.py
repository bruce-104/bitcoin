"""Run after the selected guard is built. No overlap with the primary timed replays."""
from pathlib import Path
import subprocess as sp,random,tempfile,os,csv,io,statistics as st
from trial import root,results
opts=['c++','-O2','-std=c++20','-pthread','-Ibitcoin/src/leveldb/include']
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    out=Path(tmp)
    for arm in ('guard','resident'):
        defines=['-DTEST_RESIDENT'] if arm=='resident' else []
        sp.run(opts+defines+[root/'src/guard_test.cc',f'{arm}/libleveldb.a','build/src/libcrc32c.a','-Wl,--wrap=mincore','-Wl,--wrap=posix_madvise','-o',out/'test'],check=True)
        with (results/f'tests/{arm}-test.log').open('w') as f:
            for i in range(5):sp.run([out/'test',out/f'{arm}{i}'],check=True,stdout=f)
        print('Five',arm,'test passes',flush=True)
    for arm in ('point','guard','resident'):
        sp.run(opts+[root/'src/hot.cc',f'{arm}/libleveldb.a','build/src/libcrc32c.a','-o',out/arm],check=True)
    file=out/'file'
    with file.open('wb') as f:
        f.write(random.Random(6702).randbytes(32<<20))
        f.flush()
        os.fdatasync(f.fileno())
    data='arm,round,advise,ops,cpu_ns,elapsed_ns,major,inblock,checksum\n'
    for i in range(1,11):
        for arm in (['point','guard','resident'] if i%2 else ['resident','guard','point']):
            data+=sp.check_output([out/arm,file,arm,str(i)],text=True)
    rows=list(csv.DictReader(io.StringIO(data)))
    assert len(rows)==60 and len({r['checksum'] for r in rows})==1
    assert all(r['major']=='0' and r['inblock']=='0' for r in rows)
    (results/'hot.csv').write_text(data)
    for arm in ('point','guard','resident'):
        diff=[]
        for i in range(1,11):
            use={r['advise']:float(r['cpu_ns'])/int(r['ops']) for r in rows if r['arm']==arm and int(r['round'])==i}
            diff.append(use['1']-use['0'])
        print(arm,'incremental thread CPU ns per point',min(diff),st.median(diff),max(diff))
