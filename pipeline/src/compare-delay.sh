#!/bin/bash
# Does the window contribute anything on top of the earlier delayed rule?
source lab/pipeline/src/env.sh
runner="$project/src/trials.py"
python3 "$runner" isolate replay defer pipeline12defer --threads
python3 "$runner" switchback replay pipeline12defer defer --threads
