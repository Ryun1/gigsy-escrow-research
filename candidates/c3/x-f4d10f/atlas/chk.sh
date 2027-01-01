#!/bin/bash
# chk.sh NAME FILE..: mend closing brackets, then price and wrong answers
cd "$(dirname "$0")/../../../.." || exit 1; A=candidates/c3/x-f4d10f/atlas; L=$1; shift
for f in "$@"; do .venv/bin/python $A/fix.py $A/$f.src; echo "$f $(lab/c3/moves.sh $L $A/$f.src --check 2>&1 | tail -1)"; done
