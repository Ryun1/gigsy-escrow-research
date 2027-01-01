#!/bin/bash
# repair.sh NAME WRONG.src LIMIT: the ways of opening, for a wrong start, one turn of under 4 minutes
cd "$(dirname "$0")"; export LAZY=lazy-v6
for m in "--names --to 110 --secs 6 --total 70" "--pairs --to 70 --secs 1.5 --total 75" "--triples --to 50 --secs 1 --total 75"; do echo "== $1 $(basename $2) under $3: $m"; ./lazy.sh $1 $2 --under $3 --quiet $m; done
