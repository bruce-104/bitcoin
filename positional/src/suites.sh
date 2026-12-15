#!/bin/bash
# Run after rebuilding the selected candidate in pages-build/.
set -euo pipefail
name=${1:?candidate name}
dest="$PWD/lab/positional/results/tests"
mkdir -p "$dest" "$PWD/tmp" "$PWD/home"
export DIR_UNIT_TEST_DATA="$PWD/qa" HOME="$PWD/home" TEST_TMPDIR="$PWD/tmp" TMPDIR="$PWD/tmp"
cmp "pages-build/bin/bitcoind" "$name/bin/bitcoind"
cmp "pages-build/bin/test_bitcoin" "$name/bin/test_bitcoin"
sha256sum -c lab/fifo/results/tests/qa.txt
pages-build/bin/test_bitcoin --log_level=warning --report_level=short --color_output=no >"$dest/$name-unit.log" 2>&1 &
unit=$!
python3 pages-build/test/functional/test_runner.py -j2 --timeout-factor=4 --tmpdirprefix="$TMPDIR" feature_block.py feature_assumeutxo.py feature_reindex.py rpc_dumptxoutset.py feature_utxo_set_hash.py feature_utxo_abort_on_error.py rpc_blockchain.py rpc_scantxoutset.py rpc_invalidateblock.py >"$dest/$name-functional.log" 2>&1 &
functional=$!
(
 cmake -S pages-core/src/leveldb -B position-ldb -GNinja -DCMAKE_BUILD_TYPE=Release -DLEVELDB_BUILD_BENCHMARKS=OFF -DLEVELDB_BUILD_TESTS=ON -DCMAKE_CXX_STANDARD=20
 ninja -C position-ldb -j2 db_test env_posix_test table_test fault_injection_test recovery_test
 ctest --test-dir position-ldb -R '^(db_test|env_posix_test|table_test|fault_injection_test|recovery_test)$' --output-on-failure
) >"$dest/$name-leveldb.log" 2>&1 &
level=$!
result=0
for job in "$unit" "$functional" "$level"; do
  wait "$job" || result=1
done
tail -8 "$dest/$name-unit.log"
tail -17 "$dest/$name-functional.log"
tail -14 "$dest/$name-leveldb.log"
exit "$result"
