#!/bin/sh
# runs every seed in s/ once, in name order; stops at 02:52 UTC. Done seeds are listed in done.txt
while :; do n=$(for f in s/*; do grep -qx "$f" done.txt 2>/dev/null || { echo $f; break; }; done); [ -z "$n" ] && break; [ $(date -u +%s) -gt $STOP ] && break
echo "== $n $(date -u +%T)" >> r.log; OB=56 ./t3/release/superopt nb $n 1 0 r1 > r.tmp 2> e.tmp; c=$?; sed "s|^|$n |" r.tmp >> r.out; tail -1 e.tmp >> r.log; [ $c -ne 0 ] && { echo "exit $c" >> r.log; sleep 5; }; echo $n >> done.txt; done; echo finished >> r.log
