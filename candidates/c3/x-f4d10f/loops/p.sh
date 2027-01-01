#!/bin/bash
# p.sh NAME FILE.lay|FILE.src..: quick price and wrong answers
cd /Users/xxxx/auto-research/gigsy-escrow-research; n=$1; shift; for f in "$@"; do case $f in *.lay) .venv/bin/python candidates/c3/x-f4d10f/loops/lay.py $f || continue; f=${f%.lay}.src;; esac; echo "$(basename $f) $(lab/c3/moves.sh $n $f --check 2>&1 | tail -1)"; done
