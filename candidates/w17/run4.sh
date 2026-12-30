#!/bin/sh
# run4.sh START: frozen4 (joint helper moves, parameters, merges) with the usual settings; results in real4/
cd "$(dirname "$0")" && mkdir -p real4/$1/found && cp frozen4/kill.txt real4/$1/kill.txt && ln -sfn ../../../y2/work/cases real4/$1/cases && cp work/$1.tok real4/$1/ && cd real4/$1 && SAME=4 exec nice -n 15 ../../frozen4/search search $1.tok 5000 1200 160 6 200 w17d-$1 > log.txt 2>&1
