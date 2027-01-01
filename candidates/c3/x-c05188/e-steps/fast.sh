#!/bin/bash
# keeps faster equal parts too (--fast), on ties of d6b (d6b itself: done by f46f26); every part may grow by 3 bits. Goes through one slot.
R=/Users/xxxx/auto-research/gigsy-escrow-research; cd $R; H=candidates/c3/x-c05188/e-steps; P=candidates/c3/coord-f46f26/repair/parts2.sh
for f in ../e-left/d-datum-inside.src ../e-left/d-range-first.src ../e-left/d-dl-late.src; do n=$(basename $f .src)
 $P escrow $H/$f c05188-st-$n-0 --slack 3 --fast 40 --lo 12 --hi 60 --secs 5 --total 45
 $P escrow $H/$f c05188-st-$n-1 --kept 1 --slack 3 --fast 34 --lo 12 --hi 48 --secs 3 --total 60
done
echo done
