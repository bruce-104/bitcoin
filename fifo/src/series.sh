#!/bin/bash
# Run from work/ on a clean system, with all builds saved. One group at a time.
source lab/fifo/src/env.sh
run(){
    if (($# == 0));then return 2;fi
    case "${selection:-all}" in all|"$1") ;; *) return 0;; esac
    if [[ "$2" == replay ]];then
        python3 "$project/src/trials.py" "$@" --threads
    else
        python3 "$project/src/trials.py" "$@"
    fi
}
selection=${1:-all}
run base replay latest point pipeline12defer
run screen replay fifo12 fifoserial fifo48
run joint replay latest pipeline12defer fifo12defer
run back replay fifo12defer pipeline12defer latest
run depth replay latest point fifo12 fifo12defer --scan-after yes
run depthrev replay fifo12defer fifo12 point latest --scan-after yes
run workers2 replay latest point fifo12 --workers 2
run pressure replay latest point fifo12 fifo12defer --blocks 36 --dbcache 64 --ballast 8192
run flipped replay fifo12defer fifo12 point latest --blocks 36 --dbcache 64 --ballast 8192
run sustained replay point fifo12 fifo12defer fifo12tidy --ballast 8192 --checkpoints yes
run warm replay latest fifo12defer fifo12 point --condition warm
run sparse lookup latest point fifo12 fifo12defer
run again lookup fifo12defer fifo12 point latest
run full scan latest point fifo12 fifo12defer
run backward scan fifo12defer fifo12 point latest
