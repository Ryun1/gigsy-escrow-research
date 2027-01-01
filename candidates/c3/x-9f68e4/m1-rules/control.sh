#!/bin/bash
# control.sh: one turn of at most 290 s in a slot: swaps.py on every contract's best (known.sh is the control)
cd "$(dirname "$0")/../../../.." || exit 1; M=candidates/c3/x-9f68e4/m1-rules; SECONDS=0
while read n f b; do l=$((290 - SECONDS)); [ $l -gt 5 ] || { echo "$n: no time left"; continue; }
  perl -e 'alarm shift; exec @ARGV' $l .venv/bin/python $M/swaps.py $n candidates/c3/$n/$f.src $b > $M/swaps-$n.txt 2>&1; echo "$n exit $? at $SECONDS s"; done <<L
two-of-three best-5087 1
escrow best-10289 0
L
