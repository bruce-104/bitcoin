"""Restore the small bundle with only the exact upstream commit available."""
import csv, pathlib, subprocess, tempfile
root=pathlib.Path(__file__).resolve().parents[1]
source=pathlib.Path('pages-core').resolve()
with (root/'results/builds.csv').open() as f:rows=list(csv.DictReader(f))
base=rows[0]['commit']
with tempfile.TemporaryDirectory(dir='tmp') as folder:
    def git(*args):
        return subprocess.check_output(['git','-C',folder,*args],text=True).strip()
    git('init','-q')
    git('fetch','--quiet','--no-tags','--depth=1',source.as_uri(),base)
    assert git('rev-parse','FETCH_HEAD')==base
    for r in rows[1:]:
        assert subprocess.run(['git','-C',folder,'cat-file','-e',r['commit']],stderr=subprocess.DEVNULL).returncode
    git('fetch','--quiet',str(root/'patches/validation.bundle'),'refs/heads/research/*:refs/heads/research/*')
    for r in rows[1:]:
        ref='research/'+r['arm']
        assert git('rev-parse',ref)==r['commit']
        assert git('rev-parse',ref+'^{tree}')==r['tree']
        assert git('rev-parse',ref+'^')==r['parent']
        git('diff','--check',base,ref)
        print('Restored',ref,r['commit'],r['tree'])
