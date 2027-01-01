#!/bin/bash
# resume2.sh: the l10 escrow turn, once mains power is there (starts with lanes a and b; slot.sh keeps it to two at a time)
cd "$(dirname "$0")" || exit 1; mkdir -p resume
while :; do until pmset -g batt | grep -q "AC Power"; do sleep 15; done; caffeinate -i anneal/job7.sh > resume/anneal7.log 2>&1; c=$?; grep -q "heavy work is on hold" resume/anneal7.log || break; sleep 30; done
echo "$(date -u +%H:%M) anneal7 exit $c" >> resume/done.txt
