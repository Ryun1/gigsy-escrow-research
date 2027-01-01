#!/bin/bash
# first looks: does each start come through the graph
cd "$(dirname "$0")"; export CPU=8; for a in "owner in/owner-f1.src" "escrow in/escrow-10301.src" "escrow in/escrow-l7.src" "shop in/shop.src" "swap in/swap.src" "time-lock in/time-lock.src" "two-of-three in/two-of-three.src"; do echo "== $a"; ./run.sh $a --facts 200 --helpers 0 --sinks 0 --sink 0 --passes 2.5,0.05,0.002,2 --show 2>&1 | grep -E "wrong|values|begin|began|no way|kept|panick|BEST|pass|many|unfold|cannot" | cut -c1-330 | head -24; done
