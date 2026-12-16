#!/bin/bash
source lab/fifo/src/env.sh
export PYTHONDONTWRITEBYTECODE=1
study="$PWD/lab/stride"
selected=${1:-all}
run_cohort(){
  case "$selected" in all|"$1") ;; *) return 0;; esac
  echo "GROUP $1 $(date -u)"
  python3 -u "$study/src/trials.py" "$@"
}
run_cohort one vmaster s64 vgroup --blocks 288 --workers 4 --par 4
run_cohort two vgroup s64 vmaster --blocks 288 --workers 4 --par 4
run_cohort three vgroup s64 vmaster --blocks 288 --workers 2 --par 4
run_cohort four vmaster s64 vgroup --blocks 288 --workers 2 --par 4
run_cohort five vmaster vgroup s64 --blocks 36
run_cohort six s64 vgroup vmaster --blocks 36
if [[ "$selected" == all ]];then
  python3 lab/src/manifest.py data/steady >"$study/results/fixture-after.log"
  cmp "$study/results/fixture-before.log" "$study/results/fixture-after.log"
fi
echo "FINISH $(date -u)"
