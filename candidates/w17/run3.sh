#!/bin/sh
# run3.sh START: frozen3 (helper and callers change together) with the usual settings; results in real3/
cd "$(dirname "$0")" && mkdir -p real3/$1/found && cp frozen3/kill.txt real3/$1/kill.txt && ln -sfn ../../../y2/work/cases real3/$1/cases && cp work/$1.tok real3/$1/ && cd real3/$1 && SAME=4 exec nice -n 15 ../../frozen3/search search $1.tok 5000 1200 160 6 200 w17c-$1 > log.txt 2>&1
