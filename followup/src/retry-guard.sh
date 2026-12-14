#!/bin/bash
source lab/followup/src/env.sh
cmp ldb-base/db_test db-probe/guard/bin/db_test
dest="$lab2/results/tests"
test -s "$dest/hidden/first-db.log"
test -s "$dest/hidden/first-ctest.log"
ctest --test-dir ldb-base -R '^(db_test|env_posix_test|table_test|fault_injection_test|recovery_test)$' --output-on-failure > "$dest/guard-leveldb-retry.log" 2>&1
