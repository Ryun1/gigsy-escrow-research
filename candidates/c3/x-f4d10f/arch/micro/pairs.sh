#!/bin/bash
# pairs.sh: every pair on every program, in parts of under a minute each
cd "$(dirname "$0")"; for spec in time-lock:8 two-of-three:7 shop:10 owner:2 swap:14 counter:20 escrow:40; do n=${spec%:*}; k=${spec#*:}
  for m in mix two; do for ((i=0;i<k;i++)); do ./run.sh $n $m --secs 52 --part $i/$k --show 8 >> log/$n.$m 2>&1; done; done; done; echo done >> log/pairs.end
