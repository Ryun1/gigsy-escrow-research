#!/bin/sh
# link.sh BASE CUT GROW: refills the marked places of ../marks/BASE-CUT.tok together, at most GROW bits longer in all
cd "$(dirname "$0")"; l=link-$1-$2; cp ../$1.sharp $l.sharp; r=; [ $1 = a4 ] && r="--repair 1471"
nice -n 12 ../refill22 cases/q7.txt ../$1.tok --sharp $l.sharp $r --keep 40 --link ../marks/$1-$2.tok --need -$3 --below 11060 --secs ${4:-20} --cpu ${5:-150} --total 240 > $l.log 2>&1 || echo "FAILED $l"
