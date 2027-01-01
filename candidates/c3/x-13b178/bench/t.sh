#!/bin/bash
# t.sh NAME FILE.src TAG ties-options..   one run of ties; log in logs/NAME.TAG.out
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-13b178/bench; mkdir -p $B/logs; n=$1; o=$B/logs/$n.$3; grep -v '^#' $2 > $o.src; .venv/bin/python lab/c3/cases.py tok $o.src > /dev/null || exit 1
$B/flip/target/release/ties lab/c3/work/$n.cases $o.tok "${@:4}" > $o.out 2>&1; echo "$n $3: $(tail -1 $o.out)"; grep FOUND $o.out | tail -1 | cut -c1-150
