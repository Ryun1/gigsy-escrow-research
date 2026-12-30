#!/bin/sh
# real3.sh START: the frozen3 search from a real start, with its own copy of the killer list
cd "$(dirname "$0")" && mkdir -p real3/$1/found && cp frozen3/kill.txt real3/$1/kill.txt && ln -sfn ../../../y2/work/cases real3/$1/cases && cp work/$1.tok real3/$1/ && cd real3/$1 && SAME=4 exec nice -n 15 ../../frozen3/search search $1.tok 5000 1200 160 6 200 real3-$1 > log.txt 2>&1
