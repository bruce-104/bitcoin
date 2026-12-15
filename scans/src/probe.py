"""Run isolated iterator contract tests against each archived tree."""
import io, tarfile, hashlib, subprocess as sp, tempfile
from pathlib import Path
base=Path(__file__).resolve().parents[1]
def build(test,arm,folder):
    exe=Path(folder)/arm
    commit=Path(arm,'commit').read_text().strip()
    tree=Path(folder)/(arm+"-headers")
    data=sp.check_output(['git','-C','pages-core','archive',commit,'src/leveldb'])
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:tar.extractall(tree,filter='data')
    ldb=tree/'src/leveldb'
    sp.run(['g++',*(['-DORIGINAL'] if arm=='pmaster' else []),'-std=c++20','-O2','-pthread','-DLEVELDB_PLATFORM_POSIX=1','-I'+str(ldb),
        '-I'+str(ldb/'include'),str(test if isinstance(test,Path) else base/f'src/{test}.cc'),arm+'/libleveldb.a',
        'pages-build/src/libcrc32c.a','-o',exe],check=True)
    return exe
if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir="tmp") as f:
        for arm in ['ppoint','sroll','slead','sgrow']:
            exe=build('probe',arm,f)
            print(arm,hashlib.file_digest(open(arm+'/libleveldb.a','rb'),'sha256').hexdigest(),flush=True)
            for i in range(5):
                sp.run([exe,Path(f)/f"{i}.ldb",arm],check=True)
