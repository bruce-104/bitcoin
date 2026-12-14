#!/bin/bash
source lab/pipeline/src/env.sh
runner="$project/src/trials.py"
python3 "$runner" sparse lookup latest tighttail point widetail pipeline12defer
python3 "$runner" again lookup pipeline12defer widetail point tighttail latest
python3 "$runner" full scan latest point pipeline12defer
python3 "$runner" tailscan scan tighttail widetail
python3 "$runner" backward scan pipeline12defer point latest
