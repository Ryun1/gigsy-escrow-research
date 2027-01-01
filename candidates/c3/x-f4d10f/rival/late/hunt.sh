#!/bin/bash
# hunt.sh: pairs on the four counters at 7,756 to 7,799 for 7,755, one after the other, each in a slot
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; X=candidates/c3/x-f4d10f; M=$X/arch/micro; D=$X/rival/late
for j in "both smooth 40" "t57 tab 0" "t57 smooth 40" "t56 tab 0" "ours-7756 tab 0" "both tab 60"; do set -- $j; l=$D/$1.$2.log
  $X/slot.sh $M/pairs/target/release/pairs $M/cases/counter.cases $D/$1.tok 7755 $2 --secs 50 --show 4 --slack $3 --same 3 > $l 2>&1; echo "$1 $2 (exit $?): $(head -1 $l | cut -c1-90) | hits $(grep -c HIT $l) | $(tail -1 $l | cut -c1-140)"; done
