#!/bin/bash
# queue.sh: one slot at a time. Runs the lines of queue.txt ("LOG COMMAND.."), waiting (75 minutes at most in all) while slot.sh refuses; lines added later are picked up; ends at a line "END"
cd /Users/xxxx/auto-research/gigsy-escrow-research; W=candidates/c3/x-f4d10f/loops; S=candidates/c3/x-f4d10f/slot.sh; n=1; t0=$SECONDS
while [ $((SECONDS-t0)) -lt 4500 ]; do
  l=$(sed -n "${n}p" $W/queue.txt); [ -z "$l" ] && { sleep 10; continue; }; [ "$l" = END ] && break
  set -- $l; o=$W/$1; shift; $S "$@" > $o 2>&1; r=$?; [ $r = 75 ] && { sleep 45; continue; }
  echo "$(date +%H:%M) exit $r: $*"; n=$((n+1))
done
