#!/bin/bash
# p.sh name.. : balance, price, padding
cd /Users/xxxx/auto-research/gigsy-escrow-research
L=""; for f in "$@"; do L="$L candidates/y10/$f.src"; done
.venv/bin/python candidates/y10/fix.py $L | grep -v "paren 0 bracket 0"
candidates/y0/run.sh price $L | grep -v ^reference
for f in $L; do .venv/bin/python candidates/y10/prof.py $f; done
