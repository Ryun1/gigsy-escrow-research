#!/bin/bash
# two2.sh: two and three kept pieces on the three right starts (whole parts and one kept piece: f46f26), one run at a time, each under a minute; then real.sh goes on
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3
for f in two-a two-b two-t; do for a in "t3 --kept 2 --lo 24 --hi 29 --secs 12 --total 57" "t4 --kept 2 --lo 30 --hi 36 --secs 15 --total 57" "h1 --kept 3 --lo 4 --hi 22 --secs 8 --total 57" "h2 --kept 3 --lo 23 --hi 28 --secs 15 --total 57"; do
 coord-f46f26/repair/parts2.sh escrow $PWD/x-c05188/e-tag/$f.src c051-${a%% *} ${a#* } --slack 5 --below 10173.7 | sed "s#^.*/out/#$f #"; done; done
echo DONE
