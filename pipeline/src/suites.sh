#!/bin/bash
# Rebuild from the pinned revision. Check the binary and run unmodified tests.
source lab/pipeline/src/env.sh
name=${1:?name}
dest="$project/results/tests"
test -z "$(git -C bitcoin status --porcelain)"
git -C bitcoin switch "research/$name"
test "$(cat "$name/commit")" = "$(git -C bitcoin rev-parse HEAD)"
ninja -C build -j4 bitcoind bitcoin-cli test_bitcoin >"$dest/$name-refresh.log"
cmp build/bin/test_bitcoin "$name/bin/test_bitcoin"
cmp build/bin/bitcoind "$name/bin/bitcoind"
outcome=0
if ! bash "$project/src/tests.sh" "$name" >"$TMPDIR/$name-overview" 2>&1;then
    outcome=1
    if test -e "$TMPDIR/db_test/LOG";then cp "$TMPDIR/db_test/LOG" "$dest/$name-LOG";fi
fi
bash lab/followup/src/extra-tests.sh "$name" >"$dest/$name-extra.log" 2>&1 || outcome=1
exit "$outcome"
