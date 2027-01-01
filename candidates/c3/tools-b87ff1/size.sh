#!/bin/bash
# size.sh SECS NAME FILE.src [--slack N] [--keep N]   search from one program, trading bits against steps (one core)
# slack = how much dearer (lovelace) a step in between may be; keep = programs kept per size. "every program within" in the output = finished.
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; T=candidates/c3/tools-b87ff1; n=$2; d=$T/out/$n.$(basename $3 .src).$$
grep -v '^#' $3 > $d.src; .venv/bin/python lab/c3/cases.py tok $d.src > /dev/null || exit 1
nice caffeinate -i -s $T/bin/size lab/c3/work/$n.cases $d.tok --pareto --secs $1 "${@:4}" > $d.out 2>&1
echo "$n $d.out finished:$(grep -c 'every program within' $d.out)"; sed -n '/^the front/,$p' $d.out | tr '\n' ';' | cut -c1-700; echo
