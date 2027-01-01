#!/bin/bash
# hunt4.sh TARGET START MODE SLACK SECS ..: as hunt3 with the target given
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; X=candidates/c3/x-f4d10f; M=$X/arch/micro; D=$X/rival/late
T=$1; shift; while [ $# -ge 4 ]; do l=$D/$1.$2.log; $X/slot.sh $M/pairs/target/release/pairs $M/cases/counter.cases $D/$1.tok $T $2 --secs $4 --show 4 --slack $3 --same 3 > $l 2>&1; echo "$1 $2 (exit $?): $(head -1 $l | cut -c1-90) | hits $(grep -c HIT $l) | $(grep -hE '^made' $l | tail -1 | cut -c1-120)"; grep HIT $l | cut -c1-1300 | head -2; shift 4; done
