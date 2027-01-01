#!/bin/bash
# more.sh N TAG NAME FILE.src LIMIT: N more turns of a chain.sh run, taken up from state/TAG: same binary (lazy-v9), rounds, turn length and end rule. Refuses while state/TAG.stop is there or the old chain still runs.
cd "$(dirname "$0")"; M=$1; G=$2; N=$3; F=$4; U=$5; export LAZY=lazy-v9; Q=${QUEUE-../../x-398a15/slot.sh}
[ -s state/$G ] || { echo "no saved state for $G"; exit 1; }
pgrep -f "chain.sh $G " > /dev/null && { echo "the old chain for $G still runs"; exit 1; }
for t in $(seq 1 $M); do
  [ -e state/$G.stop ] && { echo "state/$G.stop is there: stopped before extra turn $t" | tee -a runs/$G.log; break; }
  echo "== extra turn $t of $M queued $(date -u +%T)" >> runs/$G.log
  $Q ./lazy.sh $N $F --under $U --rounds 3,10,30,90 --save $PWD/state/$G --total 225 > runs/$G.turn 2>&1; x=$?; cat runs/$G.turn >> runs/$G.log; echo "exit $x, $(date -u +%T)" >> runs/$G.log
  [ $x = 0 ] || break; grep -qE "ALL ROUNDS DONE|^    NEW" runs/$G.turn && break
done; echo "EXTRA TURNS OVER $(date -u +%T)" >> runs/$G.log
