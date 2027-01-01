#!/bin/bash
# f.sh NAME FILE.src TAG flip-options..   one run of flip; log in logs/NAME.TAG.out
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-13b178/bench; mkdir -p $B/logs; n=$1; o=$B/logs/$n.$3; grep -v '^#' $2 > $o.src; .venv/bin/python lab/c3/cases.py tok $o.src > /dev/null || exit 1
$B/flip/target/release/flip lab/c3/work/$n.cases $o.tok "${@:4}" > $o.out 2>&1; echo "$n $3: $(grep -c FOUND $o.out) finds; $(tail -1 $o.out)"
