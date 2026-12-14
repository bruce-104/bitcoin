#!/bin/bash
source lab/pipeline/src/env.sh
runner="$project/src/trials.py"
flags=(--blocks 36 --dbcache 64 --ballast 8192 --threads)
python3 "$runner" pressure replay latest point pipeline12defer "${flags[@]}"
python3 "$runner" alternatives replay tighttail pipeline12 widetail "${flags[@]}"
python3 "$runner" flipped replay pipeline12defer point latest "${flags[@]}"
python3 "$runner" warm replay latest pipeline12defer point --condition warm --threads
