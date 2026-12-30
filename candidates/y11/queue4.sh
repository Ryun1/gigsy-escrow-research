#!/bin/sh
# queue4.sh PLANT..: frozen3 on development plants, up to three of my searches at a time so that a slot stays free for the new secret plants
cd "$(dirname "$0")"
for s in "$@"; do while :; do n=$(./mine.sh); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt 3 ] && [ "$b" -ge 30 ] && break; sleep 15; done; echo "$(date -u +%H:%M) start $s"; ./exam3.sh $s & sleep 5; done
wait; for p in "$@"; do echo "== $p"; grep -E "^start|^depth|EXACT|TRIMMED|^END" exam3/$p/log.txt | cut -c1-240; done
