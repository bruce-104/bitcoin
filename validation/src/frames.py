"""Compiler stack-usage diagnostics. Leave production objects and flags untouched."""
import csv,re,shlex,subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
assert subprocess.check_output(['git','-C','pages-core','rev-parse','HEAD'],text=True).strip()=='9f3e1638f04fb3a3d8714b237cb3bd357b396022'
cmds=subprocess.check_output(['ninja','-C','pages-build','-t','commands','bitcoind'],text=True).splitlines()
want=['coins.cpp','txdb.cpp','dbwrapper.cpp','leveldb/db/db_impl.cc','leveldb/db/version_set.cc',
      'leveldb/db/table_cache.cc','leveldb/table/table.cc','leveldb/util/env_posix.cc']
rows=[]
with tempfile.TemporaryDirectory(dir='tmp') as d:
    for unit in want:
        path=Path('pages-core/src',unit).resolve()
        cmd,=[shlex.split(line) for line in cmds if line.rstrip().endswith(' -c '+str(path))]
        assert Path(cmd[0]).name in ('c++','g++')
        for opt in ('-MF','-MT','-o'):
            if opt in cmd:
                k=cmd.index(opt)
                del cmd[k:k+2]
        cmd=[x for x in cmd if x not in ('-MD','-MMD')]
        out=(Path(d)/(path.name+'.o')).resolve()
        subprocess.run(cmd+['-fstack-usage','-o',out],cwd='pages-build',check=True)
        names='ReadBatch|PrepareGet|FinishGet|DBImpl::GetMany|TableCache::(Prepare|Finish)|ProcessInput|PeekCoin|CoinsViewOverlay::StartFetching|CCoinsViewDB::GetCoin|CDBWrapper::(ReadImpl|TryRead)|DBImpl::Get\\(|Version::Get\\(|TableCache::Get\\(|Table::InternalGet|PosixMmapReadableFile::Prefetch'
        for row in out.with_suffix('.su').read_text().splitlines():
            loc,amount,form=row.split('\t')
            method=re.sub(r'^.*?:[0-9]+:[0-9]+:', '',loc)
            if re.search(names,method) and not method.startswith(')'):
                rows.append((unit,int(amount),form,method.replace(str(Path.cwd())+'/','')))
        print('inspected',unit,flush=True)
with (root/'results/frames.csv').open('w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(('translation_unit','frame_bytes','kind','function'))
    writer.writerows(rows)
