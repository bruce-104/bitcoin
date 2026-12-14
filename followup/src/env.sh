# Run from the common parent of lab/, bitcoin/ and data/.
set -euo pipefail
if test -f env.sh; then source env.sh; fi
export HOME="$PWD/home" TMPDIR="$PWD/tmp" TEST_TMPDIR="$PWD/tmp" DIR_UNIT_TEST_DATA="$PWD/qa"
export PYTHONPATH="$PWD/lab/src:$PWD/deps/python"
lab2="$PWD/lab/followup"
