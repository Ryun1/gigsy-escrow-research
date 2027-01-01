#!/bin/bash
export X=core/p13; r(){ local n=$1; shift; echo "-- $n $*: $(./run.sh nM.txt $n --par 8 --aref 4 --one --flat --show 2 --lets 1 "$@" | cut -c1-330)"; }
r DK-xmz-h01 --under 5086.72 --smem 6700 --secs 9
r ES-sxny --under 5086.72 --smem 6700 --secs 9
r CS-gym-h10 --under 5086.72 --smem 6700 --secs 9
r DS-gym-h10 --under 5086.72 --smem 6700 --secs 9
