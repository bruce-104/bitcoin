#!/bin/bash
# No QA builds, recorders or other workloads during these timed sessions.
set -euo pipefail
source lab/fifo/src/env.sh
project="$PWD/lab/scans"
selection=${1:-all}
run_cohort(){
    case "$selection" in all|"$1") ;; *) return 0 ;; esac
    echo "GROUP $1 $(date -u)"
    python3 -u "$project/src/trials.py" "$@"
}
run_rpc(){
    case "$selection" in all|"$1") ;; *) return 0 ;; esac
    echo "RPC $1 $(date -u)"
    local tag="$1" mode="$2"
    shift 2
    python3 -u lab/src/readonly.py --tag "$tag" --mode "$mode" --dest "$project/results/readonly" --variants "$@"
}
run_cohort first pmaster ppoint sroll slead --blocks 144 --scan
run_cohort second slead sroll ppoint pmaster --blocks 144 --scan
run_cohort pressure ppoint pmaster slead sroll --blocks 36
run_cohort reverse sroll slead pmaster ppoint --blocks 36
run_rpc sparse lookup sroll pmaster slead ppoint
run_rpc back lookup ppoint slead pmaster sroll
run_rpc cold scan pmaster ppoint sroll slead
run_rpc reversed scan slead sroll ppoint pmaster
echo "FINISH $(date -u)"
