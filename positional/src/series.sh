#!/bin/bash
# Serial measured workloads. Verification readers only start between groups.
source lab/fifo/src/env.sh
project="$PWD/lab/positional"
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
run_cohort first pmaster ppoint rcopy rkeep --blocks 288 --scan
run_cohort second rkeep rcopy ppoint pmaster --blocks 288 --scan
run_cohort pressure ppoint pmaster rkeep rcopy --blocks 36
run_cohort reverse rcopy rkeep pmaster ppoint --blocks 36
run_cohort hot rcopy ppoint pmaster rkeep --blocks 144 --condition warm
run_rpc sparse lookup rcopy pmaster rkeep ppoint
run_rpc back lookup ppoint rkeep pmaster rcopy
run_rpc cold scan rkeep ppoint rcopy pmaster
echo "FINISH $(date -u)"
