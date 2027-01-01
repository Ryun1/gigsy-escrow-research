#!/bin/bash
# p.sh NAME FILE.txt..: exact price and wrong answers (FILE.txt may leave out the last closing brackets)
cd /Users/xxxx/auto-research/gigsy-escrow-research
n=$1; shift; for f in "$@"; do .venv/bin/python candidates/c3/x-f4d10f/facts/bal.py $f && .venv/bin/python lab/r2/tohex.py ${f%.txt}.src 2>&1 | tail -1 || continue; .venv/bin/python lab/c3/c3.py price lab/c3/work/$n.json ${f%.txt}.hex | tail -1; lab/c3/moves.sh $n ${f%.txt}.src --check | tail -1; done
