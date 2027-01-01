#!/bin/bash
# wide.sh LEVEL FILE.src [refill options]: refill with every builtin (--wide), finds in census/found
R=/Users/xxxx/auto-research/gigsy-escrow-research; H=$R/candidates/c3/x-398a15/census; cd $R; L=$1; F=$H/$2; shift 2
.venv/bin/python lab/c3/cases.py tok "$F" || exit 1
cd $H; exec ../slot.sh wide/target/release/refill $R/lab/c3/work/$L.cases ${F%.src}.tok --sharp ${F%.src}.sharp --wide "$@"
