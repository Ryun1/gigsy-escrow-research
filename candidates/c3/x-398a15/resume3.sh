#!/bin/bash
# resume3.sh pairs|anneal: the two searches from 5001c.src, first in line once mains power is there
cd "$(dirname "$0")" || exit 1; export TARGET=5000; n=gap-$1; [ $1 = pairs ] && c="./slot.sh pairs/twoof.sh t5001" || c="anneal/job8.sh"
while :; do until pmset -g batt | grep -q "AC Power"; do sleep 3; done; caffeinate -i $c > resume/$n.log 2>&1; e=$?; grep -q "heavy work is on hold" resume/$n.log || break; sleep 3; done; echo "$(date -u +%H:%M) $n exit $e" >> resume/done.txt
