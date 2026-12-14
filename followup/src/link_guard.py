"""Measuring variant only, on the production candidate's exact compiled objects."""
from pathlib import Path
import os,shlex,subprocess as sp,hashlib
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
root=Path.cwd()
lab=root/'lab/followup'
assert sha(root/'build/bin/bitcoind')==sha(root/'guard/bin/bitcoind')
path=root/'guardcount/bin'
path.mkdir(parents=True,exist_ok=True)
os.chdir('build')
cmds=sp.check_output(['ninja','-t','commands','bitcoind'],text=True).splitlines()
args=shlex.split(cmds[-1].split(' && ')[1])
args=[a for a in args if not a.startswith('-Wl,--dependency-file')]
args[args.index('-o')+1]=str(path/'bitcoind')
for name in ('count','count_probe'):
    sp.run([args[0],'-O2','-std=c++20','-fPIE','-c',lab/f'src/{name}.cc','-o',path/f'{name}.o'],check=True)
sp.run(args+[path/'count.o',path/'count_probe.o','-Wl,--wrap=posix_madvise','-Wl,--wrap=mincore'],check=True)
with (lab/'results/native.sha256').open('w') as f:
    for name in ('latest','point','guard','guardcount'):
        print(sha(root/name/'bin/bitcoind'),name,file=f)
