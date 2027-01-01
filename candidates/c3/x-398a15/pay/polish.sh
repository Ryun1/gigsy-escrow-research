#!/bin/bash
# polish.sh SECS FILE.src..: moves.sh from each, last lines to polish.log
cd /Users/xxxx/auto-research/gigsy-escrow-research; S=$1; shift; P=candidates/c3/x-398a15/pay
for b in "$@"; do k=swap; [[ $b == *shop* ]] && k=shop; echo "== $b $S s"; bash lab/c3/moves.sh $k $P/$b $S 2>&1 | grep -E 'FOUND|best|program' | tail -2 | cut -c1-900; done | tee -a $P/polish.log
