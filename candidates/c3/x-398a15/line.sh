#!/bin/bash
# line.sh gap|rest: everything still to run, in the order agreed with 9f68e4 on 31 December: first the 5,000.38 two-of-three (one slot), then the escrow, then the rest.
# Tries again each minute when slot.sh refuses (battery under 35%), holds the Mac awake only while a job runs. A job named in resume/done.txt isn't run again.
cd "$(dirname "$0")" || exit 1; mkdir -p resume; D=resume/done.txt; touch $D
r() { local n=$1 e; shift; grep -q " $n exit" $D && return
  while :; do caffeinate -i "$@" > resume/$n.log 2>&1; e=$?; grep -q "heavy work is on hold" resume/$n.log || break; sleep 60; done; echo "$(date -u +%H:%M) $n exit $e" >> $D; }
case $1 in
gap) TARGET=5000 r gap-pairs ./slot.sh pairs/twoof.sh t5001; r gap-anneal anneal/job8.sh;;
rest) until grep -q " gap-anneal3 exit" $D; do sleep 10; done
  r anneal7 anneal/job7.sh; r breed0 bash -c 'cd breed && ../slot.sh ./batch.sh'
  r anneal5 anneal/job5.sh; r anneal4 anneal/job4.sh; r pairs-s2 ./slot.sh pairs/twoof.sh s2
  for i in 1 2 3 4 5 6 7 8 9; do ls breed/jobs/*.job >/dev/null 2>&1 || break; r breed$i bash -c 'cd breed && ../slot.sh ./batch.sh'; done
  for i in 1 2 3; do r knots$i ./slot.sh knots/j1.sh; done; r mend-s1 ./slot.sh mend/all.sh s1;;
esac
[ "$1" = rest ] && r anneal6 anneal/job6.sh
[ "$1" = gap ] && r gap-anneal2 anneal/job9.sh
[ "$1" = gap ] && r gap-anneal3 anneal/job10.sh
