#!/bin/sh
# run5.sh START: frozen5 (joint helper moves, parameters, merges) with the usual settings; results in real5/
cd "$(dirname "$0")" && mkdir -p real5/$1/found && cp frozen5/kill.txt real5/$1/kill.txt && ln -sfn ../../../y2/work/cases real5/$1/cases && cp work/$1.tok real5/$1/ && cd real5/$1 && SAME=4 exec nice -n 15 ../../frozen5/search search $1.tok 5000 1200 160 6 200 w17d-$1 > log.txt 2>&1
