#!/bin/bash
# seedrun.sh: table-first pairs, whole-move pairs and a short spread from every seed of the pool
cd "$(dirname "$0")"; R=$PWD
one() { n=$1; s=$2; m=$3; shift 3; SRC=$R/seeds/$s.tok ./run.sh $n $m "$@" --show 3 >> log/seed-$s.$m 2>&1; h=$(grep -c HIT log/seed-$s.$m); echo "$s $m hits $h $(grep opened log/seed-$s.$m | tail -1)"; }
for n in escrow two-of-three shop swap time-lock counter secret; do for s in $(cut -d' ' -f1 seeds/$n.list | sort -u); do one $n $s smooth --secs 25 --slack 30 --same 2; one $n $s tab --secs 45; one $n $s mix --secs 45; done; done; echo done
