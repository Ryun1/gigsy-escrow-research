#!/bin/sh
# exam2.sh PLANT: one frozen2 run from its own copy of the killer list, so that runs can't help each other
cd "$(dirname "$0")" && mkdir -p exam2/$1/found && cp frozen2/kill.txt exam2/$1/kill.txt && ln -sfn ../../../y2/work/cases exam2/$1/cases && cp work/$1.tok exam2/$1/ && cd exam2/$1 && SAME=4 exec nice -n 15 ../../frozen2/search search $1.tok 5000 1200 160 6 200 exam2-$1 > log.txt 2>&1
