"""Semantic checks and CPU controls. Invoke from the parent of lab/ and bitcoin/."""
from pathlib import Path
import subprocess as sp,random,tempfile,os,csv,io,statistics as st
root=Path(__file__).resolve().parents[1]
results=root/'results'
opts=['c++','-O2','-std=c++20','-pthread','-Ibitcoin/src/leveldb/include','-Ibitcoin/src/leveldb']
arms=['point','once','once3','defer','pairs','fdhint']
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    out=Path(tmp)
    for arm in arms[1:]:
        source='fdtest.cc' if arm=='fdhint' else 'test.cc'
        libs=[f'{arm}/libleveldb.a','build/src/libcrc32c.a']
        extra=[]
        if arm=='fdhint':
            syms=sp.check_output(['nm','-u',libs[0]],text=True)
            assert 'posix_fadvise' in syms
            if 'posix_fadvise64' in syms:
                extra=['-D__wrap_posix_fadvise=__wrap_posix_fadvise64','-Wl,--wrap=posix_fadvise64']
            else:extra=['-Wl,--wrap=posix_fadvise']
        sp.run(opts+[root/'src'/source,*libs,*extra,'-Wl,--wrap=posix_madvise','-o',out/'test'],check=True)
        with (results/f'tests/{arm}-test.log').open('w') as f:
            for i in range(5):
                sp.run([out/'test',out/f'{arm}{i}',*([arm] if arm!='fdhint' else [])],check=True,stdout=f)
        print('Five',arm,'test passes',flush=True)
    for arm in arms:
        sp.run(opts+[root.parent/'followup/src/hot.cc',f'{arm}/libleveldb.a','build/src/libcrc32c.a','-o',out/arm],check=True)
    file=out/'file'
    with file.open('wb') as f:
        f.write(random.Random(6702).randbytes(32<<20))
        f.flush()
        os.fdatasync(f.fileno())
    data='arm,round,advise,ops,cpu_ns,elapsed_ns,major,inblock,checksum\n'
    for i in range(1,11):
        for arm in (arms if i%2 else arms[::-1]):
            data+=sp.check_output([out/arm,file,arm,str(i)],text=True)
    rows=list(csv.DictReader(io.StringIO(data)))
    assert len(rows)==120 and len({r['checksum'] for r in rows})==1
    assert all(r['major']=='0' and r['inblock']=='0' for r in rows)
    (results/'hot.csv').write_text(data)
    for arm in arms:
        diff=[]
        for i in range(1,11):
            use={r['advise']:float(r['cpu_ns'])/int(r['ops']) for r in rows if r['arm']==arm and int(r['round'])==i}
            diff.append(use['1']-use['0'])
        print(arm,'incremental thread CPU ns per point',min(diff),st.median(diff),max(diff))
