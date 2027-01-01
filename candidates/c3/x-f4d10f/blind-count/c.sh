#!/bin/bash
# c.sh NAME..: balance brackets and run the quick check
cd /Users/xxxx/auto-research/gigsy-escrow-research
for n in "$@"; do f=candidates/c3/x-f4d10f/blind-count/$n.src; python3 candidates/c3/x-f4d10f/blind-count/chk.py $f && echo "$n: $(lab/c3/moves.sh counter $f --check 2>&1 | tail -2)"; done
