#!/bin/bash
# Additional IBD, reorganisation and reindex behaviour in the upstream regtest harness.
set -euo pipefail
name=${1:-vgroup}
test -e "$name/bin/bitcoind"
cmp pages-build/bin/bitcoind "$name/bin/bitcoind"
export HOME="$PWD/home" TMPDIR="$PWD/tmp" TEST_TMPDIR="$PWD/tmp"
python3 pages-build/test/functional/test_runner.py -j3 --timeout-factor=4 --tmpdirprefix="$TMPDIR" p2p_ibd_stalling.py p2p_ibd_txrelay.py p2p_ping_ibd.py mempool_reorg.py feature_assumevalid.py feature_reindex_init.py feature_reindex_readonly.py
