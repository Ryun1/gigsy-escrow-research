#!/bin/bash
# chain.sh TAG NAME FILE.src LIMIT [options]: turns of under 4 minutes through the shared queue, one waiting at a time, state kept in state/TAG, until something right turns up or every job has had its rounds (3, 10, 30, 90 s)
cd "$(dirname "$0")"; G=$1; N=$2; F=$3; U=$4; shift 4; export LAZY=lazy-v9; mkdir -p state runs
for t in $(seq 1 30); do
  [ -e state/$G.stop ] && { echo "stopped by hand before turn $t" >> runs/$G.log; break; }
  echo "== turn $t queued $(date -u +%T)" >> runs/$G.log
  ../../x-398a15/slot.sh ./lazy.sh $N $F --under $U --rounds 3,10,30,90 --save $PWD/state/$G --total 225 "$@" > runs/$G.turn 2>&1; x=$?; cat runs/$G.turn >> runs/$G.log; echo "exit $x, $(date -u +%T)" >> runs/$G.log
  [ $x = 0 ] || break; grep -qE "ALL ROUNDS DONE|^    NEW" runs/$G.turn && break
done; echo "CHAIN OVER $(date -u +%T)" >> runs/$G.log
