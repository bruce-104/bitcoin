#!/bin/bash
# Additional controls after all the uninstrumented work has ended.
source lab/fifo/src/env.sh
ulimit -c 0
root=lab/scans
test -z "$(find data/steady/pending data/pages/pending -mindepth 1 -maxdepth 1 -print -quit)"
if [ "${RESTORED_GROW:-0}" != 1 ];then
    bash "$root/src/grow.sh" >"$root/results/build/growth.log" 2>&1
fi
echo "FOCUSED $(date -u)"
python3 "$root/src/probe.py" > "$root/results/tests/probe.log"
bash "$root/src/meter.sh"
echo "MASKS $(date -u)"
python3 -u "$root/src/fragment.py"
python3 "$root/src/check_fragment.py"
echo "SEEKS $(date -u)"
python3 -u "$root/src/seeks.py"
python3 "$root/src/check_seeks.py"
echo "GROW $(date -u)"
python3 -u "$root/src/trials.py" growth pmaster sgrow slead ppoint --blocks 144 --scan
echo "COUNTERS $(date -u)"
python3 -u "$root/src/diagnostics.py"
python3 "$root/src/check_meter.py"
python3 "$root/src/boundaries.py"
for name in steady pages;do
    python3 lab/src/manifest.py "data/$name" >"$root/results/$name-after.log"
    cmp "$root/results/$name-before.log" "$root/results/$name-after.log"
done
echo "RECOVERY $(date -u)"
bash "$root/src/recover.sh"
echo "COMPLETE $(date -u)"
