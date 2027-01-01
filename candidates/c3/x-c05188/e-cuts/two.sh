#!/bin/bash
# two.sh FILE: a right start (two-a, two-b, two-t of e-tag) through parts2.sh, whole parts and kept pieces, runs of under a minute, one at a time
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3
for a in "w1 --lo 4 --hi 40 --secs 8 --total 55" "k1 --kept 1 --lo 4 --hi 24 --secs 8 --total 55" "t1 --kept 2 --lo 4 --hi 18 --secs 8 --total 55" "w2 --lo 41 --hi 48 --secs 20 --total 57" "k2 --kept 1 --lo 25 --hi 30 --secs 20 --total 57" "t2 --kept 2 --lo 19 --hi 23 --secs 15 --total 57"; do
 coord-f46f26/repair/parts2.sh escrow $PWD/x-c05188/e-tag/$1.src c051-${a%% *} ${a#* } --slack 5 --below 10173.7 | sed "s#^.*/out/#$1 #"; done
