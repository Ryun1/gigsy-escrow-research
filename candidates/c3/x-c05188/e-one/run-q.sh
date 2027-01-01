#!/bin/bash
# run.sh NAME JMAX MODE SECONDS [plain|pick] [x|bnd]  (LT, HOLES, SL, KD, JO, CO, LISTS, MORE from the environment)
cd "$(dirname "$0")"; ./joins-q $2 $3 $4 ${5:-plain} ${6:-x} sol-$1.txt 2> log-$1.txt; echo "$1: $(tail -1 log-$1.txt), $(sort -u sol-$1.txt | wc -l) programs" | tee -a runs.txt
