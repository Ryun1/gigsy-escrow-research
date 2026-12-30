#!/bin/sh
# run2.sh START: patched/search (trims candidates at 600,000 instead of 60,000), otherwise as run1.sh; results in real2/
cd "$(dirname "$0")" && mkdir -p real2/$1/found && cp frozen/kill.txt real2/$1/kill.txt && ln -sfn ../../../y2/work/cases real2/$1/cases && cp work/$1.tok real2/$1/ && cd real2/$1 && SAME=4 exec nice -n 15 ../../patched/search search $1.tok 5000 1200 160 6 200 w17b-$1 > log.txt 2>&1
