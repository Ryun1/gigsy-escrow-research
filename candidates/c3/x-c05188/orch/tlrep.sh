#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3; D=x-c05188/orch/cut
for n in tl-live tl-twice tl-named; do P="$(cat $D/$n-notime.piece)"
 for a in "w --lo 4 --hi 40 --secs 4 --total 20" "k --kept 1 --lo 4 --hi 24 --secs 2 --total 25"; do t=${a%% *}
 coord-f46f26/repair/run.sh time-lock candidates/c3/$D/$n-notime.src c051-$n-$t ${B:-4995.1} --piece "$P" --room 480 --slack 24 ${a#* }; done; done
