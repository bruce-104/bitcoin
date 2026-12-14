#!/bin/bash
# Run when ldb-base contains the defer build. Link original test objects with
# a forwarded counter, then measure only HiddenValuesAreRemoved.
source lab/pointcost/src/env.sh
dest="$project/results/tests/hidden"
mkdir -p "$dest"
temp=$(mktemp -d "$TMPDIR/filtered.XXXXXXXX")
c++ -fno-exceptions -fno-rtti -O3 -DNDEBUG -Wl,--wrap=posix_madvise "$project/src/count-hidden.cc" ldb-base/CMakeFiles/db_test.dir/{util/testharness.cc.o,util/testutil.cc.o,db/db_test.cc.o} ldb-base/libleveldb.a -o "$temp/counted"
nm "$temp/counted" |grep -E 'posix_madvise'
sha256sum "$temp/counted" ldb-base/db_test
for trial in {1..5};do
  mkdir "$temp/$trial"
  TEST_TMPDIR="$temp/$trial" LEVELDB_TESTS='DBTest.HiddenValuesAreRemoved' "$temp/counted"
done
