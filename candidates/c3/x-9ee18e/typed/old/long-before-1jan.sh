#!/bin/bash
# long.sh NAME UNDER ARGS..: one search to the end, carrying on from state/NAME-UNDER.s. Call it through ../../x-398a15/slot.sh. Stretches of 10 minutes; before each the battery is asked: 5 threads on mains, 1 on battery. Every stretch leaves one line in long.log.
cd "$(dirname "$0")"; X=${X:-bin/v25}; n=$1; u=$2; shift 2; s=state/$n-$u.s
echo "== $n under $u $*" >> long.log
while :; do
  p=1; pmset -g batt | grep -q 'AC Power' && p=5
  o=$($X t/$n.t --under $u --secs 600 --par $p --state $s "$@" 2>&1); grep '^FOUND' <<<"$o" >> long.log
  r=$(grep '^round' <<<"$o" | tail -1); echo "$(date +%H:%M) $p threads | ${r:-$(tail -2 <<<"$o" | tr '\n' ' ')}" | cut -c1-900 >> long.log
  grep -q FINISHED <<<"$r" && exit 0; [ -z "$r" ] && exit 1; grep -q 'MEMORY LIMIT' <<<"$o" && exit 2
done
