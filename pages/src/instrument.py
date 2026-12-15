"""Generate an out-of-tree set of Linux probe object files and a standalone measurement binary."""
from pathlib import Path
import subprocess as sp, shlex, os, sys, shutil, difflib
here=Path(__file__).resolve().parents[2]/"src"
core,build,out=map(lambda x:Path(x).resolve(),sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
cmds=sp.check_output(['ninja','-C',build,'-t','commands','bitcoind'],text=True).splitlines()
patch=[]
os.chdir(build)
objects=[]
for fn,edits in {
 'db/table_cache.cc':[
 ('        if (tail != 0) file->Prefetch(file_size - tail, tail);','''        auto& p = ra_lab::probe();
        p.add(17);
        p.add(18, tail);
        if (tail != 0 && !getenv("RA_EXACT_ONLY")) {
          p.add(19);
          p.add(20, tail);
          file->Prefetch(file_size - tail, tail);
        }'''),
 ],
 'util/env_posix.cc':[
 ('    ::posix_madvise(mmap_base_ + start, end - start, POSIX_MADV_WILLNEED);','''    auto& count = ra_lab::probe();
    count.add(21);
    count.add(22, end - start);
    count.add(23, n);
    if (::posix_madvise(mmap_base_ + start, end - start, POSIX_MADV_WILLNEED)) count.add(24);'''),
 ('    *result = Slice(mmap_base_ + offset, n);','    ra_lab::probe().add(0); ra_lab::probe().add(1,n);\n    *result = Slice(mmap_base_ + offset, n);'),
 ('    int fd = fd_;','    ra_lab::probe().add(2); ra_lab::probe().add(3,n);\n    int fd = fd_;'),
 ('    size_t write_size = data.size();','    ra_lab::probe().add(4); ra_lab::probe().add(5,data.size());\n    size_t write_size = data.size();'),
 ('      if (mmap_base != MAP_FAILED) {','      ra_lab::probe().map(filename,mmap_base,file_size,mmap_base==MAP_FAILED?errno:0);\n      if (mmap_base != MAP_FAILED) {'),
 ],
 'db/db_impl.cc':[
 ('    count -= n;\n    requests += n;', '''    auto& p = ra_lab::probe();
    if (dbname_ == p.db) {
      p.add(25);
      p.add(26, n);
      p.add(6, n);
      for (size_t i = 0; i < n; ++i) {
        p.add(7, requests[i].key.size());
        if (requests[i].status.ok()) {
          p.add(8, requests[i].value.size());
          p.add(15);
        }
      }
    }
    count -= n;
    requests += n;'''),
 ('  current->Unref();\n  return s;\n}', '''  current->Unref();
  auto& p = ra_lab::probe();
  if(dbname_==p.db){p.add(6);p.add(7,key.size());if(s.ok()){p.add(8,value->size());p.add(15);}}
  return s;
}'''),
 ('Status DBImpl::Write(const WriteOptions& options, WriteBatch* updates) {','''Status DBImpl::Write(const WriteOptions& options, WriteBatch* updates) {
  if(updates && dbname_==ra_lab::probe().db) {ra_lab::probe().add(9,WriteBatchInternal::ByteSize(updates));ra_lab::probe().add(16);}''')
 ]}.items():
    file=core/'src/leveldb'/fn
    original=file.read_text()
    new='#include "probe.h"\n'+original
    for a,b in edits:
        assert new.count(a)==1,(fn,a)
        new=new.replace(a,b)
    target=out/file.name
    target.write_text(new)
    patch.extend(difflib.unified_diff(original.splitlines(True),new.splitlines(True),'a/src/leveldb/'+fn,'b/src/leveldb/'+fn))
    args=shlex.split(next(c for c in cmds if c.rstrip().endswith(' -c '+str(file))))
    obj=out/(file.name+'.o')
    sp.run(args[:args.index('-MD')]+['-I'+str(here),'-o',obj,'-c',target],check=True)
    objects.append(obj)
(out/'instrument.patch').write_text(''.join(patch))
lib=out/'leveldb.a'
shutil.copyfile('src/libleveldb.a',lib)
sp.run(['ar','rs',lib,*objects],check=True)
args=shlex.split(cmds[-1].split(' && ')[1])
assert 'src/libleveldb.a' in args
args[args.index('src/libleveldb.a')]=lib
args[args.index('-o')+1]=out/'bitcoind-meter'
sp.run([a for a in args if not str(a).startswith('-Wl,--dependency-file')],check=True)
