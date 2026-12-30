#!/bin/bash
# two starts at a time, while the battery is at 30% or more
cd "$(dirname "$0")"
for s in "$@"; do
  while :; do n=$(jobs -rp | wc -l); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt 2 ] && [ "$b" -ge 30 ] && break; sleep 15; done
  echo "$(date -u +%H:%M) start $s (battery $b%)"; ./run1.sh $s & sleep 3
done; wait; echo "$(date -u +%H:%M) all done"
for s in "$@"; do echo "== $s"; grep -E "^start|EXACT|^END" real/$s/log.txt | cut -c1-230; done
