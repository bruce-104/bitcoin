#!/bin/bash
# Serial checks and controls. Run after completing the uninstrumented series.
source lab/fifo/src/env.sh
project="$PWD/lab/positional"
case "${1:-all}" in all|logical)
    echo "Building the diagnostic binary $(date -u)"
    bash "$project/src/meter.sh"
    python3 -u "$project/src/diagnostics.py"
    python3 "$project/src/check_meter.py"
;; esac
case "${1:-all}" in all|layout)
    echo "Rebuilding sampled coins $(date -u)"
    python3 -u "$project/src/layout.py"
    python3 "$project/src/check_layout.py"
;; esac
case "${1:-all}" in all|crash)
    echo "Interrupted-write test $(date -u)"
    bash "$project/src/recover.sh"
    python3 "$project/src/test_records.py"
;; esac
case "${1:-all}" in all|manifest)
    for name in steady pages;do
        python3 lab/src/manifest.py "data/$name" >"$project/results/$name-after.log"
        cmp "$project/results/$name-before.log" "$project/results/$name-after.log"
    done
;; esac
echo "Finished ${1:-all} $(date -u)"
