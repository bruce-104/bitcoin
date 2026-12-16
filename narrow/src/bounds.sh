#!/bin/bash
set -euo pipefail
g++ -std=c++20 -DLEVELDB_PLATFORM_POSIX=1 -O2 -Ipages-core/src/leveldb -Ipages-core/src/leveldb/include lab/narrow/src/bounds.cc ntail/libleveldb.a pages-build/src/libcrc32c.a -pthread -o narrow/bounds
narrow/bounds | tee lab/narrow/results/tests/bounds.log
