#!/bin/bash
# t.sh FILE.src..  exactness + price, then the step profile
cd /Users/xxxx/auto-research/gigsy-escrow-research; P=candidates/c3/x-c05188/c-blind
for f in "$@"; do candidates/c3/tools-b87ff1/check.sh counter $P/$f.src; .venv/bin/python $P/prof.py $P/$f.src | tail -2; done
