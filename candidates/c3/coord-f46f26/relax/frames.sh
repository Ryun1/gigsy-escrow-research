#!/bin/bash
# frames.sh NAME START.src SECS SLACK KEEP: programs right but for the one-redeemer rule, near START (which lacks the check), into NAME.frames (price, bits, program)
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; H=candidates/c3/coord-f46f26/relax; .venv/bin/python lab/c3/cases.py tok $2 > /dev/null || exit 1
caffeinate -i $H/size/target/release/moves $H/$1.cases ${2%.src}.tok --pareto --secs $3 --slack $4 --keep $5 --dump $H/$1.frames > $H/$1.log 2>&1; echo "$1 $(wc -l < $H/$1.frames) frames; $(grep -c 'every program within' $H/$1.log) finished; $(head -1 $H/$1.frames | cut -c1-14); $(tail -1 $H/$1.log)"
