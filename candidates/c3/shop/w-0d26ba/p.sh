#!/bin/bash
# p.sh FILE.src..: price and number of wrong answers
cd /Users/xxxx/auto-research/gigsy-escrow-research
for f in "$@"; do F=candidates/c3/shop/w-0d26ba/$f; .venv/bin/python lab/r2/tohex.py $F >/dev/null || { echo "$f: tohex failed"; continue; }; .venv/bin/python lab/c3/c3.py price lab/c3/work/shop.json ${F%.src}.hex; lab/c3/moves.sh shop $F --check 2>&1 | tail -1 | cut -c1-200; done
