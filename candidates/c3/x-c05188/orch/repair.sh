#!/bin/bash
# repairs of programs with one check cut out; each run under a minute, one at a time
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3 || exit 1; D=candidates/c3/x-c05188/orch/cut; R=coord-f46f26/repair/run.sh
MAP="a b unMapData a b headList a a b dropList ki 8 v 2"
for n in swap-live swap-loop swap-info swap-value shop-live shop-value; do c=${n%%-*}; b=6229.1; [ $c = shop ] && b=5934.6
  $R $c $D/$n-nored.src c051-$n-red-w $b --piece "$MAP" --slack 24 --lo 4 --hi 44 --secs 4 --total 40
  $R $c $D/$n-nored.src c051-$n-red-k $b --piece "$MAP" --kept 1 --slack 24 --lo 4 --hi 30 --secs 3 --total 50
done; echo DONE
