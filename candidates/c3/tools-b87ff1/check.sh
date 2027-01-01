#!/bin/bash
# check.sh NAME FILE.src ..   price, bits and wrong answers in a second (not the full check)
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; T=candidates/c3/tools-b87ff1; n=$1; shift
for f in "$@"; do d=$T/out/check.$$; grep -v '^#' $f > $d.src; .venv/bin/python lab/c3/cases.py tok $d.src > /dev/null && echo "$f $($T/bin/size lab/c3/work/$n.cases $d.tok --check | tail -1 | cut -c12-)"; done
