"""Compile the local optional-reset change under the exact release flags."""
import pathlib,shlex,subprocess as sp,tempfile
P=pathlib.Path
root=P(__file__).resolve().parents[1]
path=P('bitcoin/src/txdb.cpp').resolve()
src=path.read_text()
cmds=sp.check_output(['ninja','-C','build','-t','commands','bitcoind'],text=True).splitlines()
cmd,=[shlex.split(s) for s in cmds if s.rstrip().endswith(' -c '+str(path))]
for flag in ('-MT','-MF','-o'):
    i=cmd.index(flag)
    del cmd[i:i+2]
cmd.remove('-MD')
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    folder=P(tmp).resolve()
    (folder/'src').mkdir()
    new=folder/'src/txdb.cpp'
    new.write_text(src)
    sp.run(['git','apply',root/'patches/tidy.patch'],cwd=folder,check=True)
    for label,file in [('original',path),('tidy',new)]:
        obj=folder/(label+'.o')
        flags=['-Werror=maybe-uninitialized'] if label=='tidy' else []
        proc=sp.run(cmd[:-1]+[str(file),'-o',obj,*flags],cwd='build',text=True,capture_output=True)
        log=proc.stderr.replace(str(folder),'<tmp>')
        (root/f'results/tests/{label}-compile.log').write_text('exit code '+str(proc.returncode)+'\n'+log)
        print(label,proc.returncode,log.count('warning:'),'warnings',flush=True)
        proc.check_returncode()
