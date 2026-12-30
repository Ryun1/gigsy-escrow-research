#!/bin/sh
# exam3.sh PLANT: one frozen3 run from its own copy of the killer list, so that runs can't help each other
cd "$(dirname "$0")" && mkdir -p exam3/$1/found && cp frozen3/kill.txt exam3/$1/kill.txt && ln -sfn ../../../y2/work/cases exam3/$1/cases && cp work/$1.tok exam3/$1/ && cd exam3/$1 && SAME=4 exec nice -n 15 ../../frozen3/search search $1.tok 5000 1200 160 6 200 exam3-$1 > log.txt 2>&1
