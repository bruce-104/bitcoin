#!/bin/bash
source lab/fifo/src/env.sh
export PYTHONDONTWRITEBYTECODE=1
study="$PWD/lab/budget"
selected=${1:-all}
run_cohort(){
  case "$selected" in all|"$1") ;; *) return 0;; esac
  echo "GROUP $1 $(date -u)"
  python3 -u "$study/src/trials.py" "$@"
}
run_cohort one vmaster bcap vgroup vfile --blocks 288 --workers 4 --par 4
run_cohort two vfile vgroup bcap vmaster --blocks 288 --workers 4 --par 4
run_cohort three vgroup vmaster vfile bcap --blocks 288 --workers 4 --par 4 --limited
run_cohort four bcap vfile vmaster vgroup --blocks 288 --workers 4 --par 4 --limited
run_cohort five vmaster vfile bcap vgroup --blocks 36
run_cohort six vgroup bcap vfile vmaster --blocks 36
if [[ "$selected" == all ]];then
  python3 lab/src/manifest.py data/steady >"$study/results/fixture-after.log"
  cmp "$study/results/fixture-before.log" "$study/results/fixture-after.log"
fi
echo "FINISH $(date -u)"
