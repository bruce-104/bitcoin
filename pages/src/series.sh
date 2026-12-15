#!/bin/bash
source lab/fifo/src/env.sh
project="$PWD/lab/pages"
selection=${1:-all}
run_cohort(){
    case "$selection" in all|"$1") ;; *) return 0 ;; esac
    echo "GROUP $1 $(date -u)"
    python3 -u "$project/src/trials.py" "$@"
}
run_cohort first pmaster ppoint pordered pbulk
run_cohort second pbulk pordered ppoint pmaster
run_cohort pressure ppoint pmaster pbulk pordered --blocks 36
run_cohort reverse pordered pbulk pmaster ppoint --blocks 36
run_cohort later pordered pbulk pmaster ppoint --blocks 144 --scan
run_cohort reversed ppoint pmaster pbulk pordered --blocks 144 --scan
run_cohort warm pmaster pbulk pordered ppoint --condition warm
