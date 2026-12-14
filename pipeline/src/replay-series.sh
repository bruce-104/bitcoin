#!/bin/bash
# Replay on fresh private clones in a clean results folder.
source lab/pipeline/src/env.sh
runner="$project/src/trials.py"
python3 "$runner" control replay latest point defer
python3 "$runner" overlap replay pipeline4 point pipeline12
python3 "$runner" reverse replay pipeline12 point pipeline4 --threads
python3 "$runner" tails replay tighttail point widetail --threads
python3 "$runner" join replay latest point pipeline12defer --threads
python3 "$runner" workers2 replay latest point pipeline12 --workers 2 --threads
python3 "$runner" confirm replay pipeline12defer point latest --threads
