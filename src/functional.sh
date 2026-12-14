#!/bin/bash
set -euo pipefail
build=$(realpath "$1")
python3 "$build/test/functional/test_runner.py" -j2 --timeout-factor=4 --tmpdirprefix="${TMPDIR:-/tmp}" feature_assumeutxo.py feature_dbcrash.py feature_reindex.py rpc_dumptxoutset.py feature_utxo_set_hash.py feature_utxo_abort_on_error.py rpc_blockchain.py rpc_scantxoutset.py
