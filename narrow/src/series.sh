#!/bin/bash
# Serial measured workloads. Verification readers only start between groups.
source lab/fifo/src/env.sh
project="$PWD/lab/narrow"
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
    python3 -u "$project/src/run_reads.py" --tag "$tag" --mode "$mode" --dest "$project/results/readonly" --variants "$@"
}
run_rpc sparse lookup nmaster npoint ntail
run_rpc back lookup ntail npoint nmaster
run_cohort pressure npoint ntail nmaster --blocks 36
run_cohort reverse nmaster ntail npoint --blocks 36
run_cohort first ntail nmaster npoint --blocks 288
run_cohort second npoint nmaster ntail --blocks 288
echo "FINISH $(date -u)"
