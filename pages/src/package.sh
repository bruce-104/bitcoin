#!/bin/bash
set -euo pipefail
export HOME="$PWD/home" TMPDIR="$PWD/tmp"
test -z "$(git -C lab status --porcelain)"
test -z "$(git -C pages-core status --porcelain)"
test -z "$(find data/steady/pending -mindepth 1 -maxdepth 1 -print -quit)"
test -z "$(find data/pages/pending -mindepth 1 -maxdepth 1 -print -quit)"
bash lab/pages/src/verify.sh
python3 lab/pages/src/windows.py
node lab/pages/src/test_viewer.cjs
test -z "$(git -C lab status --porcelain)"
git -C pages-core bundle verify ../lab/pages/patches/pages.bundle
git -C lab bundle create ../pages-lab.bundle --all
git -C lab bundle verify ../pages-lab.bundle
export ARCH=Bitcoin-Core-Batch-Open-Lab.zip
git -C lab archive --format=zip --prefix=lab/ --output="../$ARCH" HEAD
python3 - <<'PY'
import os,subprocess as sp,tempfile,zipfile,hashlib
from pathlib import Path
with zipfile.ZipFile(os.environ['ARCH'],'a',compression=zipfile.ZIP_DEFLATED) as f:
    f.write('pages-lab.bundle')
    f.writestr('START-HERE.txt','Begin with lab/pages/README.md for the latest investigation. Open lab/pages/report.html to compare runs offline.\nThe first study is in lab/README.md. Run bash lab/pages/src/verify.sh offline.\nFull lab history is in pages-lab.bundle. To restore it use git clone -b research/pages pages-lab.bundle restored-lab.\nThe small Bitcoin Git bundle in lab/pages/patches requires the pinned parent.\nNo blockchain data, personal wallet or executables are in this package.\n')
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    with zipfile.ZipFile(os.environ['ARCH']) as z:
        assert not z.testzip()
        assert len(z.namelist())==len(set(z.namelist()))
        z.extractall(tmp)
        print('ZIP entries',len(z.namelist()))
    sp.run(['bash','lab/pages/src/verify.sh'],cwd=tmp,check=True)
    sp.run(['node','lab/pages/src/test_viewer.cjs'],cwd=tmp,check=True)
    sp.run(['git','clone','--quiet','-b','research/pages','pages-lab.bundle','restored-lab'],cwd=tmp,check=True)
    assert sp.check_output(['git','-C','lab','rev-parse','HEAD'])==sp.check_output(['git','-C','restored-lab','rev-parse','HEAD'],cwd=tmp)
    print('Both archived results and cloned history checked.')
PY
sha256sum "$ARCH" > "$ARCH.sha256"
cat "$ARCH.sha256"
ls -lh "$ARCH" pages-lab.bundle
git -C lab status -sb
git -C pages-core status -sb
