#!/bin/bash
# stretch.sh NAME UNDER ARGS..: ONE stretch of 10 minutes of one search, carrying on from state/NAME-UNDER.s; 5 threads on mains, 1 on battery. long.sh calls it through slot.sh. Leaves one line in long.log. Exit 0 finished, 10 cut off, 1 failed, 2 memory.
cd "$(dirname "$0")"; X=${X:-bin/v25}; n=$1; u=$2; shift 2; s=state/$n-$u.s
p=1; pmset -g batt | grep -q 'AC Power' && p=5
o=$($X t/$n.t --under $u --secs ${SECS:-600} --par $p --state $s "$@" 2>&1); grep '^FOUND' <<<"$o" >> long.log
r=$(grep '^round' <<<"$o" | tail -1); echo "$(date +%d-%H:%M) $n $p threads | ${r:-$(tail -2 <<<"$o" | tr '\n' ' ')}" | cut -c1-900 >> long.log
grep -q FINISHED <<<"$r" && exit 0; [ -z "$r" ] && exit 1; grep -q 'MEMORY LIMIT' <<<"$o" && exit 2; exit 10
