#!/bin/bash
# plat.sh SLACK SECS KEEP NAME=FILE ..  : size --pareto with an open-ended shelf per size, so equal-priced programs aren't dropped
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-13b178/bench; s=$1; t=$2; k=$3; shift 3
for x in "$@"; do n=${x%%=*}; f=${x#*=}; b=$(basename $f .src); o=$B/plat/$n.$b.s$s; grep -v '^#' $f > $o.src; .venv/bin/python lab/c3/cases.py tok $o.src >/dev/null || continue
candidates/c3/tools-b87ff1/bin/size lab/c3/work/$n.cases $o.tok --pareto --secs $t --slack $s --keep $k > $o.out 2>&1
echo "$n $b slack $s: finished $(grep -c 'every program within' $o.out) | $(grep '^end' $o.out) | kept $(grep -oE 'kept [0-9]+' $o.out | awk '{s+=$2}END{print s}')"; done
