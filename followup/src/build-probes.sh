#!/bin/bash
# Build three other db_test executables in an isolated copy of LevelDB.
# Use the exact db_test that ran in the first guard suite.
source lab/followup/src/env.sh
mkdir -p db-probe/{guard/bin,src}
if ! test -e db-probe/guard/bin/db_test; then
    test "$(git -C bitcoin rev-parse HEAD)" = "$(cat guard/commit)"
    cp ldb-base/db_test db-probe/guard/bin/db_test
fi
for name in latest point resident;do
  commit=$(cat "$name/commit")
  git -C bitcoin archive "$commit" src/leveldb | tar -xf - -C db-probe/src
  # Touch changed files. Git archive restores commit times.
  touch db-probe/src/src/leveldb/util/env_posix.cc
  if test "$name" = point; then
    touch db-probe/src/src/leveldb/{db/db_test.cc,include/leveldb/env.h,table/table.cc}
  fi
  cmake -S db-probe/src/src/leveldb -B db-probe/build -GNinja -DCMAKE_BUILD_TYPE=Release -DLEVELDB_BUILD_BENCHMARKS=OFF -DLEVELDB_BUILD_TESTS=ON -DCMAKE_CXX_STANDARD=20
  ninja -C db-probe/build -j3 db_test
  mkdir -p "db-probe/$name/bin"
  cp db-probe/build/db_test "db-probe/$name/bin/"
done
sha256sum db-probe/*/bin/db_test
