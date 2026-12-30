#!/bin/sh
# pair.sh NAME BASE CUT ARGS..: a two-place search with merging; at most 1.5 GB
cd "$(dirname "$0")"; n=$1; b=$2; k=$3; shift 3; cp ../$b.sharp $n.sharp; r=; [ $b = a4 ] && r="--repair 1471"
nice -n 10 ../refill22 cases/q7.txt ../$b.tok --sharp $n.sharp $r --keep 40 --link ../marks/$b-$k.tok --below 11060 --cpu 45 --total 50 --each "$@" > $n.log 2>&1
echo "== $n $b $k $*: $(grep -E '^(round|STOPPED|  stopped|FOUND)' $n.log | cut -c1-230)"
