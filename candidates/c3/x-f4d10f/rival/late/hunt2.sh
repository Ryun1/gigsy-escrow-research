#!/bin/bash
# hunt2.sh: the same from 398a15's starts, and wider pairs on the 976
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; X=candidates/c3/x-f4d10f; M=$X/arch/micro; D=$X/rival/late
for j in "a1 tab 0" "a1 smooth 60" "b974 tab 0" "b974 smooth 60" "t57 mix 0" "a1 mix 0" "t57 two 0"; do set -- $j; l=$D/$1.$2.log
  $X/slot.sh $M/pairs/target/release/pairs $M/cases/counter.cases $D/$1.tok 7755 $2 --secs 50 --show 4 --slack $3 --same 3 > $l 2>&1; echo "$1 $2 (exit $?): $(head -1 $l | cut -c1-90) | hits $(grep -c HIT $l) | $(tail -1 $l | cut -c1-140)"; done
