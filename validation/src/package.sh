#!/bin/bash
set -euo pipefail
export HOME="$PWD/home" TMPDIR="$PWD/tmp"
test -z "$(git -C lab status --porcelain)"
test -z "$(git -C pages-core status --porcelain)"
test -z "$(find data/steady/pending -mindepth 1 -maxdepth 1 -print -quit)"
test -z "$(find data/pages/pending -mindepth 1 -maxdepth 1 -print -quit)"
bash lab/validation/src/verify.sh
python3 lab/validation/src/builds.py
node lab/validation/src/test_viewer.cjs
test -z "$(git -C lab status --porcelain)"
git -C pages-core bundle verify ../lab/validation/patches/validation.bundle
git -C lab bundle create ../validation-lab.bundle --all
git -C lab bundle verify ../validation-lab.bundle
export ARCH=Bitcoin-Core-Validation-Lab.zip
git -C lab archive --format=zip --prefix=lab/ --output="../$ARCH" HEAD
python3 - <<'PY'
import os,subprocess as sp,tempfile,zipfile,hashlib
from pathlib import Path
with zipfile.ZipFile(os.environ['ARCH'],'a',compression=zipfile.ZIP_DEFLATED) as f:
    f.write('validation-lab.bundle')
    f.writestr('START-HERE.txt','Begin with lab/validation/README.md for the latest investigation. Open lab/validation/report.html to compare runs offline.\nThe first study is in lab/README.md. Run bash lab/validation/src/verify.sh offline.\nFull lab history is in validation-lab.bundle. To restore it use git clone -b research/validation validation-lab.bundle restored-lab.\nThe small Bitcoin Git bundle in lab/validation/patches requires the pinned parent.\nNo raw block files, chainstate, personal wallet or compiled programs are in this package.\n')
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    with zipfile.ZipFile(os.environ['ARCH']) as z:
        assert not z.testzip()
        assert len(z.namelist())==len(set(z.namelist()))
        z.extractall(tmp)
        print('ZIP entries',len(z.namelist()))
    sp.run(['bash','lab/validation/src/verify.sh'],cwd=tmp,check=True)
    sp.run(['node','lab/validation/src/test_viewer.cjs'],cwd=tmp,check=True)
    sp.run(['git','clone','--quiet','-b','research/validation','validation-lab.bundle','restored-lab'],cwd=tmp,check=True)
    assert sp.check_output(['git','-C','lab','rev-parse','HEAD'])==sp.check_output(['git','-C','restored-lab','rev-parse','HEAD'],cwd=tmp)
    print('Both archived results and cloned history checked.')
PY
sha256sum "$ARCH" > "$ARCH.sha256"
cat "$ARCH.sha256"
ls -lh "$ARCH" validation-lab.bundle
git -C lab status -sb
git -C pages-core status -sb
