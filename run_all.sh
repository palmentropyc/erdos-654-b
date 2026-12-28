#!/bin/sh
# Reproduces every computation. Needs python3 with numpy and sympy. Exit status is non-zero on any failure.
# Usage: PYTHON=/path/to/python sh run_all.sh
set -eu
cd "$(dirname "$0")"
PYTHON="${PYTHON:-python3}"
mkdir -p logs
st=0
for f in check_construction check_modp check_lemmas; do
  "$PYTHON" "$f.py" > "logs/$f.log" 2>&1 || st=1
  cat "logs/$f.log"
done
if [ "$st" -ne 0 ]; then echo "RUN_ALL: FAILURE"; exit 1; fi
echo "RUN_ALL: all checks passed"
