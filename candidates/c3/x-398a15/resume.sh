#!/bin/bash
# resume.sh LANE: the rest of the queue, waiting for mains power and trying again when slot.sh refuses (exit 75). Lanes a and b run side by side.
cd "$(dirname "$0")" || exit 1; mkdir -p resume
ac() { until pmset -g batt | grep -q "AC Power"; do sleep 15; done; }
r() { local n=$1; shift; while :; do ac; caffeinate -i "$@" > resume/$n.log 2>&1; c=$?; grep -q "heavy work is on hold" resume/$n.log || break; sleep 30; done; echo "$(date -u +%H:%M) $n exit $c" >> resume/done.txt; }
ac; echo "$(date -u +%H:%M) lane $1 starts" >> resume/done.txt
case $1 in
a) while kill -0 ${AGENT:-0} 2>/dev/null; do sleep 20; done   # H8's agent runs job4 and job5 itself, but gives up after 30 minutes on battery
   for j in 5 4; do grep -q '^done' anneal/tmp/job$j.log 2>/dev/null || r anneal$j anneal/job$j.sh; done; r mend-s1 ./slot.sh mend/all.sh s1;;
b) r pairs-s2 ./slot.sh pairs/twoof.sh s2
   for i in 1 2 3 4 5 6 7 8 9 10; do ls breed/jobs/*.job >/dev/null 2>&1 || break; r breed$i bash -c 'cd breed && ../slot.sh ./batch.sh'; done
   for i in 1 2 3; do r knots$i ./slot.sh knots/j1.sh; done;;
esac; echo "$(date -u +%H:%M) lane $1 over" >> resume/done.txt
