#!/bin/sh
# queue5.sh START..: frozen3 from real starts. The first goes at once if fewer than four of my searches run; the others leave a slot free for the new secret plants
cd "$(dirname "$0")"; lim=4
for s in "$@"; do while :; do n=$(./mine.sh); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt $lim ] && [ "$b" -ge 30 ] && break; sleep 15; done; echo "$(date -u +%H:%M) start $s"; ./real3.sh $s & sleep 5; lim=3; done
wait; for s in "$@"; do echo "== $s"; grep -E "^start|^depth|EXACT|TRIMMED|^END" real3/$s/log.txt | cut -c1-240; done
