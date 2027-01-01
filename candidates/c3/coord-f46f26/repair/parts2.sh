#!/bin/bash
# parts2.sh: parts.sh with the repaired refill (cases on a kept piece inside a larger part) NAME FILE.src TAG refill-args..   replaces each part of a program with every other part of its size or less (one core)
# usual: "whole --lo 12 --hi 64 --secs 8 --total 60" and "kept1 --kept 1 --lo 12 --hi 52 --secs 6 --total 60"
R=/Users/xxxx/auto-research/gigsy-escrow-research; cd $R || exit 1; D=$R/candidates/c3/tools-b87ff1/out/p2.$(basename $2 .src).$3.$$; mkdir -p $D/found
grep -v '^#' $2 > $D/x.src; .venv/bin/python lab/c3/cases.py tok $D/x.src > /dev/null || exit 1; cd $D
nice caffeinate -i -s ${REFILL:-$R/candidates/c3/coord-f46f26/repair/target-v10/release/refill} $R/lab/c3/work/$1.cases x.tok --sharp x.sharp "${@:4}" > out 2>&1; echo "$D: $(tail -1 out | cut -c1-80)"; grep -E "FOUND|CHEAPER" out | cut -c1-300 | head -5
