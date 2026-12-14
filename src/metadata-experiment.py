"""Isolated refinement of subtree PR 70. Never changes the selected Bitcoin checkout."""
from pathlib import Path
import difflib, os, shlex, shutil, subprocess as sp

here=Path.cwd()
core=here/'bitcoin'
build=here/'build'
out=here/'metadata'
up='f1fa37152556c29802428942ad4c3ab240009844'
def git(path,tree):
    return sp.check_output(['git','-C',path,'rev-parse',tree])
assert git(core,'HEAD:src/leveldb')==git('refs70',up+'^{tree}')
assert sp.check_output(['git','-C',core,'status','--porcelain','--untracked-files=no'])==b''
out.mkdir(exist_ok=True)
(out/'bin').mkdir(exist_ok=True)
cmds=sp.check_output(['ninja','-C',build,'-t','commands','bitcoind'],text=True).splitlines()
os.chdir(build)
rel='src/leveldb/table/table.cc'
file=core/rel
original=file.read_text()
new=original
changes=[
  ('  char footer_space[Footer::kEncodedLength];','''  // Opening a table first touches the footer and the metadata it points to.
  // Avoid speculative reads of the data blocks preceding each range.
  file->Prefetch(size - Footer::kEncodedLength, Footer::kEncodedLength);'''),
  ('    s = ReadBlock(file, opt, footer.index_handle(), &index_block_contents);','''    file->Prefetch(footer.index_handle().offset(),
                   static_cast<size_t>(footer.index_handle().size()) +
                       kBlockTrailerSize);'''),
  ('  if (!ReadBlock(rep_->file, opt, footer.metaindex_handle(), &contents).ok()) {','''  rep_->file->Prefetch(footer.metaindex_handle().offset(),
                       static_cast<size_t>(footer.metaindex_handle().size()) +
                           kBlockTrailerSize);'''),
  ('  if (!ReadBlock(rep_->file, opt, filter_handle, &block).ok()) {','''  rep_->file->Prefetch(filter_handle.offset(),
                       static_cast<size_t>(filter_handle.size()) +
                           kBlockTrailerSize);''')]
for anchor,addition in changes:
    assert new.count(anchor)==1
    new=new.replace(anchor,addition+'\n'+anchor)
target=out/'table.cc'
target.write_text(new)
patch=''.join(difflib.unified_diff(original.splitlines(True),new.splitlines(True),'a/'+rel,'b/'+rel))
(here/'lab/patches/metadata-experiment.patch').write_text(patch)
args=shlex.split(next(c for c in cmds if c.rstrip().endswith(' -c '+str(file))))
obj=out/'table.cc.o'
sp.run(args[:args.index('-MD')]+['-o',obj,'-c',target],check=True)
lib=out/'leveldb.a'
shutil.copyfile('src/libleveldb.a',lib)
sp.run(['ar','rs',lib,obj],check=True)
assert sp.check_output(['ar','t',lib],text=True).splitlines().count('table.cc.o')==1
args=shlex.split(cmds[-1].split(' && ')[1])
args[args.index('src/libleveldb.a')]=lib
args[args.index('-o')+1]=out/'bin/bitcoind'
sp.run([a for a in args if not str(a).startswith('-Wl,--dependency-file')],check=True)
os.chdir(here)
(out/'bin/bitcoind').stat()
(here/'lab/results/native-metadata.sha256').write_bytes(sp.check_output(['sha256sum','metadata/bin/bitcoind']))
