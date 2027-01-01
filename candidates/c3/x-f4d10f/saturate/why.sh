#!/bin/bash
# does each start come through its graph
cd "$(dirname "$0")"; export CPU=10; for a in ${*:-time-lock shop swap two-of-three counter escrow}; do echo "== $a"; ./run.sh $a in/$a-best.src --off eq --facts 200 --helpers 0 --sinks 0 --sink 0 --passes 2.5,0.05,0.002,2 --show 2>&1 | grep -E "^start|goal is|why|ev:|way through|NEVER|BOUND|BEST|panick" -A1 | grep -vE "no way|^--" | cut -c1-420 | head -14; done
