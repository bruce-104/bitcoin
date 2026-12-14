#!/bin/bash
# Confirm the second prototype without diagnostic wrappers. Fresh clones.
source lab/followup/src/env.sh
trial="$lab2/src/trial.py"
python3 "$trial" backtrace replay residentcount hint --blocks 288 --dbcache default
python3 "$trial" repeatlimit replay latest resident point --ballast 8192
python3 "$trial" repeatwarm replay resident latest point --blocks 288 --dbcache default --condition warm
