"""Compile a link-time diagnostic version of the upstream point-prefetch build."""
from pathlib import Path
import os,shlex,subprocess as sp,hashlib
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
root=Path.cwd()
lab=root/'lab/followup'
assert sha(root/'build/bin/bitcoind')==sha(root/'prefetch/bin/bitcoind')
path=root/'counted/bin'
path.mkdir(parents=True,exist_ok=True)
os.chdir('build')
cmds=sp.check_output(['ninja','-t','commands','bitcoind'],text=True).splitlines()
args=shlex.split(cmds[-1].split(' && ')[1])
args=[a for a in args if not a.startswith('-Wl,--dependency-file')]
args[args.index('-o')+1]=str(path/'bitcoind')
sp.run([args[0],'-O2','-std=c++20','-fPIE','-c',lab/'src/count.cc','-o',path/'count.o'],check=True)
sp.run(args+[path/'count.o','-Wl,--wrap=posix_madvise'],check=True)
for name in ['hint','skip']:
    target=root/name/'bin'
    target.mkdir(exist_ok=True,parents=True)
    if not (target/'bitcoind').exists():(target/'bitcoind').symlink_to(path/'bitcoind')
    assert (target/'bitcoind').samefile(path/'bitcoind')
with (lab/'results/controls.sha256').open('w') as f:
    for name in ('stock','prefetch','hint','skip'):
        print(sha(root/name/'bin/bitcoind'),name,file=f)
