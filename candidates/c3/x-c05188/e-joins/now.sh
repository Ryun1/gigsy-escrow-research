#!/bin/bash
# now.sh GROUP..: the seven tickets outside the slot, as the coordinator allowed (31 Dec, about 20:30 UTC): one at a time, nice, on mains power only
cd "$(dirname "$0")"; for g in "$@"; do pmset -g batt | grep -q "AC Power" || { echo "$g: on battery, stopped"; exit 1; }; nice -n 10 ./group.sh $g; done; echo ALL DONE
