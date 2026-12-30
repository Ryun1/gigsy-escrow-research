#!/bin/sh
# t.sh NAME..: build and quick-test
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/r2-blind-a1
for n in "$@"; do python3 mk.py $n.txt || exit 1; done
../../.venv/bin/python enc.py $(for n in "$@"; do echo $n.src; done) || exit 1; cd ../..; F=""; for n in "$@"; do F="$F candidates/r2-blind-a1/$n.hex"; done
.venv/bin/python lab/r2/check.py round2 $F
