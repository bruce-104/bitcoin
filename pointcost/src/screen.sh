#!/bin/bash
# In sequence. First collect the diagnostic trace. Then compare to master and PR.
source lab/pointcost/src/env.sh
runner="$project/src/trials.py"
python3 "$runner" capture replay pointtrace
python3 "$runner" reference replay latest point
python3 "$runner" screen replay once pairs plainread
