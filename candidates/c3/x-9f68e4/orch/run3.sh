#!/bin/bash
# run3.sh: the runs R1 left waiting, with mend-v2; controls first. One slot job at a time, at most 5 minutes of processor time each. Logs r1-superopt/step/v3-*.log
X="$(cd "$(dirname "$0")/.." && pwd)"; D=$X/r1-superopt; C=$X/..; export MEND=mend-v2
one() { t=$1; shift; "$X/slot.sh" "$D/mend.sh" "$@" > "$D/step/v3-$t.log" 2>&1 < /dev/null; echo "$(date -u +%H:%M) $t exit $?"; }
one ctl-two two-of-three $C/two-of-three/best-5116.src --secs 140 --first 0.2 --slack 8
one ctl-tl time-lock $C/time-lock/best-5168.src --secs 140 --first 0.2 --slack 8
P=$C/escrow/w-b87ff1/pick3-1490a.src
one pick-guard escrow $P --guard --min 1 --max 250 --w 33 --each 0.8 --slack 17 --same 12 --secs 280
for k in 0 1 2; do one pick-all-$k escrow $P --min 1 --w 20 --each 0.2 --slack 17 --same 12 --secs 280 --part $k/3; done
one two two-of-three $C/two-of-three/best-5087.src --secs 285 --first 0.25 --slack 8
one esc escrow $C/escrow/best-10289.src --secs 285 --first 0.25 --slack 8 --mid 90
one ctr counter $C/counter/best-7721.src --secs 285 --first 0.25 --slack 8
