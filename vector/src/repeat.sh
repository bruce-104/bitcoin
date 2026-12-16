#!/bin/bash
source lab/fifo/src/env.sh
dest=$PWD/lab/vector/results/tests
name=vfile
python3 pages-build/test/functional/test_runner.py -j2 --timeout-factor=4 --tmpdirprefix="$TMPDIR" feature_block.py feature_assumeutxo.py feature_reindex.py rpc_dumptxoutset.py feature_utxo_set_hash.py feature_utxo_abort_on_error.py rpc_blockchain.py rpc_scantxoutset.py rpc_invalidateblock.py >"$dest/$name-functional.log" 2>&1
bash lab/vector/src/extra.sh "$name" >"$dest/$name-extra.log" 2>&1
