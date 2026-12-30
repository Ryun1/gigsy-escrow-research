#!/bin/sh
# run1.sh START: the frozen search from one start, with its own killer list (same settings as candidates/y11/real.sh)
cd "$(dirname "$0")" && mkdir -p real/$1/found && cp frozen/kill.txt real/$1/kill.txt && ln -sfn ../../../y2/work/cases real/$1/cases && cp work/$1.tok real/$1/ && cd real/$1 && SAME=4 exec nice -n 15 ../../frozen/search search $1.tok 5000 1200 160 6 200 w17-$1 > log.txt 2>&1
