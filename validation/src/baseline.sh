#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
g(){ git -C pages-core -c user.name='Read-ahead lab' -c user.email=lab@localhost "$@"; }
test -z "$(g status --porcelain)"
g switch --detach 8e69dc824e5c0a3e4ef88056c21e753454676cb2
bash "$study/src/node.sh" vmaster >"$study/results/build/vmaster.log" 2>&1
g switch -c research/vpoint
g am "$PWD/lab/narrow/patches/npoint.mbox"
test "$(g rev-parse HEAD:src/leveldb)" = "$(git -C refs70 rev-parse f1fa37152556c29802428942ad4c3ab240009844^{tree})"
bash "$study/src/node.sh" vpoint >"$study/results/build/vpoint.log" 2>&1
g switch -c research/vorder
g am "$PWD/lab/pages/patches/pordered.mbox"
bash "$study/src/node.sh" vorder >"$study/results/build/vorder.log" 2>&1
date -u
