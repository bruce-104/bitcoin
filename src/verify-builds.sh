#!/bin/bash
# Local verification only. Run in the parent directory after completing native builds.
set -euo pipefail
base=65800c81b1aa85d1e5f4b0a9d515891d38cc1d15
up=f1fa37152556c29802428942ad4c3ab240009844
test "$(git -C bitcoin rev-parse HEAD~1)" = "$base"
test "$(git -C bitcoin rev-parse HEAD:src/leveldb)" = "$(git -C refs70 rev-parse "$up^{tree}")"
test "$(git -C bitcoin rev-parse "$base:src/leveldb")" = "$(git -C refs70 rev-parse "$up~1^{tree}")"
test "$(git -C bitcoin branch --show-current)" = research/leveldb-readahead
test -z "$(git -C bitcoin status --porcelain --untracked-files=no)"
git -C bitcoin log -2 --format='%H %s'
git -C bitcoin rev-parse "$base:src/leveldb" HEAD:src/leveldb
git -C bitcoin diff --numstat "$base" HEAD
git -C bitcoin diff --check "$base" HEAD
git -C bitcoin apply --reverse --check ../lab/patches/core-pr70.mbox
git -C bitcoin apply --check ../lab/patches/metadata-experiment.patch
cmp instruments/instrument.patch lab/patches/instrument.patch
sed 's@  build/bin/@  stock/bin/@' lab/results/binaries.sha256 | sha256sum -c -
sha256sum -c lab/results/native.sha256
sha256sum -c lab/results/native-metadata.sha256
sha256sum -c lab/results/tests/qa.txt
cmp data/steady/fixture.json lab/results/steady-fixture.json
cmp data/steady/blocks-288.json lab/results/blocks-288.json
cmp data/steady/blocks-36.json lab/results/blocks-36.json
cmp data/steady/result-36.json lab/results/result-36.json
cmp data/steady/result-288.json lab/results/result-288.json
echo 'Subtree, patches, executable checksums and mainnet manifests agree.'
