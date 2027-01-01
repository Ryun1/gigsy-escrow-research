#!/bin/bash
# step2.sh PID: after step0 (process PID): held-out controls for the chain, then the real runs with mend-v2. One slot job at a time, at most 5 minutes of processor time each. Logs step/v2-*.log
D="$(cd "$(dirname "$0")" && pwd)"; C=$D/../..; X=$D/..; export MEND=mend-v2; while kill -0 "$1" 2>/dev/null; do sleep 3; done
one() { t=$1; shift; "$X/slot.sh" "$D/mend.sh" "$@" > "$D/step/v2-$t.log" 2>&1 < /dev/null; echo "$t done"; }
one ctl-counter counter $C/counter/best-7937.src --secs 140 --first 0.2 --slack 8
one ctl-two two-of-three $C/two-of-three/best-5116.src --secs 140 --first 0.2 --slack 8
one ctl-tl time-lock $C/time-lock/best-5168.src --secs 140 --first 0.2 --slack 8
one two two-of-three $C/two-of-three/best-5087.src --secs 285 --first 0.25 --slack 8
one b87e two-of-three $C/x-398a15/two2/b87-e.src --secs 285 --first 0.25 --slack 8
one esc escrow $C/escrow/best-10289.src --secs 285 --first 0.25 --slack 8 --mid 90
one ctr counter $C/counter/best-7721.src --secs 285 --first 0.25 --slack 8
