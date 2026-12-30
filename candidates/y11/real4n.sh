#!/bin/sh
# real4n.sh START: the frozen4b search with NOHIT=headList from a real start, with its own copy of the killer list
cd "$(dirname "$0")" && mkdir -p real4/$1/found && cp frozen4b/kill.txt real4/$1/kill.txt && ln -sfn ../../../y2/work/cases real4/$1/cases && cp work/$1.tok real4/$1/ && cd real4/$1 && NOHIT=headList SAME=4 exec nice -n 15 ../../frozen4b/search search $1.tok 5000 1200 160 6 200 real4-$1 > log.txt 2>&1
