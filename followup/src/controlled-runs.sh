#!/bin/bash
# Additional experiments. Run after production-runs has completed.
source lab/followup/src/env.sh
trial="$lab2/src/trial.py"
python3 "$lab2/src/mechanism.py" > "$lab2/results/tests/mechanism.log" 2>&1
python3 "$trial" reversal replay guard point latest --blocks 288 --dbcache default
python3 "$trial" observe replay guardcount hint skip --blocks 36
python3 "$trial" pressureobs replay hint guardcount --ballast 8192
python3 "$trial" real lookup latest point guard guardcount
python3 "$trial" real lookup guardcount guard point latest --condition warm
python3 "$trial" links scan layoutpoint layoutguard layoutlatest
python3 "$lab2/src/scan_nohash.py" stats point guard latest
python3 "$trial" swap scan hint skip
