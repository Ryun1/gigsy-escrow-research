#!/bin/bash
# p.sh NAME-VARIANT.src..: our engine with arrays (small/pr.py) on the judge's 6,002 transactions, then moves.sh --check where it knows the builtins
R=/Users/xxxx/auto-research/gigsy-escrow-research; H=$R/candidates/c3/x-398a15/field9
for f in "$@"; do n=${f%%-*}; $R/.venv/bin/python $H/../small/pr.py $n $H/$f 2>&1 | tail -1; grep -q Array $H/$f || bash $R/lab/c3/moves.sh $n $H/$f --check 2>&1 | tail -1; done
