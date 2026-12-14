#!/bin/bash
# Quiet, matched trials. Hashing is always outside the timed intervals.
set -euo pipefail
for r in 1 2 3 4 5; do
  bash lab/src/series.sh "rep$r" --first "$r"
  if test "$r" = "1"; then
    bash lab/src/series.sh limited --ballast 8192 --first 2
  fi
done
