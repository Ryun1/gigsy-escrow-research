#!/bin/sh
# queue8.sh START..: frozen4 from real starts, five of my searches at a time (plant-blind4 on frozen3 is one of them until it ends)
cd "$(dirname "$0")"
for s in "$@"; do while :; do n=$(./mine.sh); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt 5 ] && [ "$b" -ge 30 ] && break; sleep 15; done; echo "$(date -u +%H:%M) start $s"; ./real4.sh $s & sleep 5; done
wait; for s in "$@"; do echo "== $s"; grep -E "^start|^depth|EXACT|TRIMMED|^END" real4/$s/log.txt | cut -c1-240; done
