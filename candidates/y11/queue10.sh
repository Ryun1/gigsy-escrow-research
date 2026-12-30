#!/bin/sh
# queue10.sh START..: frozen5 from real starts; four of my searches at a time on battery, five on mains
cd "$(dirname "$0")"
for s in "$@"; do while :; do n=$(./mine.sh); c=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); l=5; pmset -g batt | grep -q "Battery Power" && l=4; [ "$n" -lt $l ] && [ "$c" -ge 30 ] && break; sleep 15; done; echo "$(date -u +%H:%M) start $s"; ./real5.sh $s & sleep 5; done
wait; for s in "$@"; do echo "== $s"; grep -E "^start|^depth|EXACT|TRIMMED|^END" real5/$s/log.txt | cut -c1-240; done
