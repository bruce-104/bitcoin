#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
g(){ git -C pages-core -c user.name='Read-ahead lab' -c user.email=lab@localhost "$@"; }
test "$(g rev-parse HEAD)" = "$(cat vorder/commit)"
test -z "$(g status --porcelain)"
g switch -c research/vgroup
python3 "$study/src/group.py"
g diff --check
g diff >"$study/patches/vgroup-order.patch"
g add src/coins.cpp src/coins.h src/dbwrapper.h src/leveldb/db/db_impl.cc src/test/coinsviewoverlay_tests.cpp
g commit -m 'research: stage 32 prevout reads together and publish each group with one release'
bash "$study/src/node.sh" vgroup >"$study/results/build/vgroup.log" 2>&1
g bundle create "$study/patches/validation.bundle" research/vpoint research/vorder research/vgroup "^$(cat vmaster/commit)"
g bundle verify "$study/patches/validation.bundle"
bash "$study/src/suites.sh" vgroup
bash "$study/src/extra.sh" vgroup >"$study/results/tests/vgroup-extra.log" 2>&1
bash "$study/src/probe.sh"
date -u
