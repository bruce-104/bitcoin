#!/bin/bash
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
cmp "$study/results/fixture-before.log" "$study/results/fixture-after.log"
run_cohort(){
  echo "GROUP $1 $(date -u)"
  python3 -u "$study/src/trials.py" "$@"
}
run_cohort seven vorder vgroup vmaster vpoint --blocks 288 --par 4
run_cohort eight vpoint vmaster vgroup vorder --blocks 288 --par 4
python3 lab/src/manifest.py data/steady >"$study/results/fixture-final.log"
cmp "$study/results/fixture-before.log" "$study/results/fixture-final.log"
echo "COMPLETE $(date -u)"
