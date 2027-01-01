#!/bin/bash
# modes.sh NAME FILE.src LIMIT [secs for each]: the four ways of opening, in one turn of under 4 minutes
cd "$(dirname "$0")"; n=$1; f=$2; u=$3; s=${4:-54}; export LAZY=${LAZY:-lazy-v5}
for m in "--to 110 --secs 6" "--names --to 100 --secs 3" "--pairs --to 90 --secs 1.5" "--triples --to 60 --secs 1"; do echo "== $n $(basename $f) under $u: $m"; ./lazy.sh $n $f --under $u --total $s --quiet $m; done
