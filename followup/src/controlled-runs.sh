#!/bin/bash
# Additional experiments. Run after production-runs has completed.
source lab/followup/src/env.sh
trial="$lab2/src/trial.py"
python3 "$lab2/src/mechanism.py" > "$lab2/results/tests/mechanism.log" 2>&1
python3 "$trial" reversal replay guard resident point latest --blocks 288 --dbcache default
python3 "$trial" observe replay guardcount hint skip --blocks 288 --dbcache default
python3 "$trial" pressureobs replay hint guardcount residentcount --ballast 8192
python3 "$trial" real lookup latest point resident guard guardcount residentcount
python3 "$trial" real lookup residentcount guardcount guard resident point latest --condition warm
python3 "$trial" costs2 lookup hint skip --condition warm
python3 "$trial" links scan layoutpoint layoutguard layoutlatest
python3 "$lab2/src/scan_nohash.py" stats point guard resident latest
python3 "$trial" swap scan hint skip
python3 "$trial" backscan scan resident point latest
