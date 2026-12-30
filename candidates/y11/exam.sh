#!/bin/sh
# exam.sh PLANT: one frozen run from its own copy of the killer list, so that runs can't help each other
cd "$(dirname "$0")" && mkdir -p exam/$1/found && cp frozen/kill.txt exam/$1/kill.txt && ln -sfn ../../../y2/work/cases exam/$1/cases && cp work/$1.tok exam/$1/ && cd exam/$1 && SAME=4 exec nice -n 15 ../../frozen/search search $1.tok 5000 1200 160 6 200 exam-$1 > log.txt 2>&1
