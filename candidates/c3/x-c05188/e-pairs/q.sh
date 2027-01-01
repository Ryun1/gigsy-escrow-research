#!/bin/bash
# the machine runs of this folder, one slot at a time
cd /Users/xxxx/auto-research/gigsy-escrow-research; E=candidates/c3/x-c05188/e-pairs; S=candidates/c3/x-398a15/slot.sh
$S candidates/c3/coord-f46f26/repair/run.sh escrow $E/UNSAFE-d-single.src c05188-dsingle-0 10173.0 --slack 13 --lo 4 --hi 44 --secs 5 --total 60 > $E/r-single-0.txt 2>&1
$S candidates/c3/coord-f46f26/repair/run.sh escrow $E/UNSAFE-d-single.src c05188-dsingle-1 10173.0 --kept 1 --slack 13 --lo 4 --hi 36 --secs 4 --total 60 > $E/r-single-1.txt 2>&1
$S candidates/c3/coord-f46f26/repair/parts2.sh escrow $E/d6b.src c05188-d6b-k2 --below 10173.7 --kept 2 --lo 12 --hi 40 --secs 3 --total 60 > $E/k2-d6b.txt 2>&1
echo done >> $E/k2-d6b.txt
