#!/bin/bash
source lab/fifo/src/env.sh
out="$PWD/lab/positional/results"
mkdir -p "$out/tests"
select_build(){
    git -C pages-core switch "research/$1"
    ninja -C pages-build -j4 bitcoind bitcoin-cli test_bitcoin
    cmp pages-build/bin/bitcoind "$1/bin/bitcoind"
    cmp pages-build/bin/test_bitcoin "$1/bin/test_bitcoin"
    cmp pages-build/src/libleveldb.a "$1/libleveldb.a"
}
for name in "${@}";do
    select_build "$name"
    bash lab/positional/src/suites.sh "$name"
    bash lab/positional/src/extra.sh "$name" > "$out/tests/$name-extra.log" 2>&1
done
select_build rkeep
python3 lab/positional/src/builds.py
python3 lab/positional/src/restore_source.py > "$out/build/restored.log"
