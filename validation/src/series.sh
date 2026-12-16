#!/bin/bash
# Independent, closed-start validations, with stock restarts between groups.
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
selected=${1:-all}
run_cohort(){
  case "$selected" in all|"$1") ;; *) return 0;; esac
  echo "GROUP $1 $(date -u)"
  python3 -u "$study/src/trials.py" "$@"
}
run_cohort one vmaster vgroup vpoint vorder --blocks 288
run_cohort two vorder vpoint vgroup vmaster --blocks 288
run_cohort three vpoint vmaster vorder vgroup --blocks 288 --par 4 --workers 4
run_cohort four vgroup vorder vmaster vpoint --blocks 288 --par 4 --workers 4
run_cohort five vmaster vpoint vorder vgroup --blocks 36
run_cohort six vgroup vorder vpoint vmaster --blocks 36
if [[ "$selected" == all ]];then
  python3 lab/src/manifest.py data/steady >"$study/results/fixture-after.log"
  cmp "$study/results/fixture-before.log" "$study/results/fixture-after.log"
fi
echo "FINISH $(date -u)"
