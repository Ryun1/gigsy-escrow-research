#!/bin/sh
# starts the next real start whenever fewer than four frozen searches run and the battery is fine
cd "$(dirname "$0")"
for s in u2 c10 u1 snap5 both e1 u3 equal rivals; do
  while :; do n=$(pgrep -x search | wc -l); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt 4 ] && [ "$b" -ge 30 ] && break; sleep 20; done
  echo "$(date -u +%H:%M) start $s (battery $b%)"; ./real.sh $s & sleep 5
done; wait
for s in u2 c10 u1 snap5 both e1 u3 equal rivals; do echo "== $s"; grep -E "^start|^depth|EXACT|^END" real/$s/log.txt | cut -c1-230; done
