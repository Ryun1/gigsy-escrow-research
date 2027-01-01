#!/bin/bash
# step1.sh: the near misses, one slot job after another
D="$(cd "$(dirname "$0")" && pwd)"; C=$D/../..
while read -r t n f w; do "$D/../slot.sh" "$D/both.sh" "$t" "$n" "$C/$f" "$w" < /dev/null; echo "$t done"; done <<L
swap848 swap x-f4d10f/arch/micro/near/swap-848.src 23
tl704 time-lock x-f4d10f/arch/micro/near/time-lock-704.src 24
shop786 shop x-398a15/census/built/shop-h5-false.src 23
ctr965 counter x-398a15/count-hand/t1.src 21
esc1472 escrow escrow/w-0d26ba/early-w.src 18
L
