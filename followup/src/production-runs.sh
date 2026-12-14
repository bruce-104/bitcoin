#!/bin/bash
source lab/followup/src/env.sh
trial="$lab2/src/trial.py"
# Timed intervals are sequential. Each group is restarted with the same pinned stock reader.
python3 "$trial" normal replay latest point guard --blocks 288 --dbcache default
python3 "$trial" limited replay guard point latest --ballast 8192
python3 "$trial" warm replay point guard latest --blocks 288 --dbcache default --condition warm
python3 "$trial" fresh scan latest guard point
