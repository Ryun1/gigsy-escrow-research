#!/bin/bash
# step0.sh PID: once the job of mine that holds a slot (its both.sh, process PID, may be empty) ends: pick3, s8h. One slot job at a time, each at most 5 minutes of processor time
D="$(cd "$(dirname "$0")" && pwd)"; C=$D/../..; X=$D/..; export MEND=mend-v1; [ -n "$1" ] && while kill -0 "$1" 2>/dev/null; do sleep 3; done
one() { t=$1; shift; "$X/slot.sh" "$D/mend.sh" "$@" > "$D/step/$t.log" 2>&1 < /dev/null; echo "$t done"; }
for n in pick3 s8h; do F=$X/e4-sharing/$n.src; one $n-guard escrow "$F" --guard --min 1 --max 250 --w 33 --each 0.8 --slack 17 --same 12 --secs 280
  for k in 0 1 2; do one $n-all-$k escrow "$F" --min 1 --w 20 --each 0.2 --slack 17 --same 12 --secs 280 --part $k/3; done; done
