#!/bin/bash
# Original binary replication and diagnostic single-executable pairs.
source lab/followup/src/env.sh
trial="$lab2/src/trial.py"
python3 "$trial" repeat scan prefetch stock
python3 "$trial" isolate scan skip hint
python3 "$trial" costs lookup hint skip
python3 "$trial" costs lookup skip hint --condition warm
