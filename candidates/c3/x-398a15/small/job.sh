#!/bin/bash
# job.sh: builds the repaired search, then the control (from 3,307 and from a 3,459 to 3,350), then longer runs
cd "$(dirname "$0")"; (cd clean && cargo build --release -q --target-dir target 2>&1 | grep -A6 "^error")
run() { cp ref-$1.src fix-$1.src; ./clean.sh $PWD/fix-$1.src --secs $2 --width $3 --slack $4 > fix-$1.log 2>&1; }
run 3307c 45 60 110; run key-by-lambda 45 60 110; run p1 60 60 110; run o1 60 60 110; run rest-on-stack 60 60 110; run best-3350 120 200 160
