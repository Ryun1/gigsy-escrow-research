#!/bin/bash
# share.sh: right variants of d6b with one shared helper through the repair tool, under 10,173.0, up to 1,463 bits, one run at a time.
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3; X=$PWD/x-c05188
r(){ f=$1; t=$2; shift 2; coord-f46f26/repair/parts2.sh escrow $f c05188-$t "$@" --slack 7 --below 10173.0 | sed "s#^.*/out/#$(basename $f .src) $t #"; }
for f in $X/e-fetch/d6-J1.src $X/e-fetch/d6-O+FO.src; do
 r $f w1 --lo 4 --hi 44 --secs 8 --total 57; r $f w2 --lo 45 --hi 56 --secs 15 --total 57; r $f k1 --kept 1 --lo 4 --hi 30 --secs 8 --total 57; r $f k2 --kept 1 --lo 31 --hi 40 --secs 15 --total 57; done
for f in $X/e-fetch/d6-J1.src $X/e-pairs/d6b-n.src $X/e-fetch/d6-O+FO.src; do
 r $f t1 --kept 2 --lo 4 --hi 23 --secs 10 --total 57; r $f t2 --kept 2 --lo 24 --hi 30 --secs 15 --total 57; done; echo DONE
