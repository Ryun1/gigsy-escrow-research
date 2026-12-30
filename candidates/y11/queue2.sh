#!/bin/sh
# as queue.sh, counting only this folder's searches; u3, e1 and rivals went to 77ea5f
cd "$(dirname "$0")"
for s in u1 snap5 both equal; do
  while :; do n=$(./mine.sh); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt 4 ] && [ "$b" -ge 30 ] && break; sleep 20; done
  echo "$(date -u +%H:%M) start $s (battery $b%)"; ./real.sh $s & sleep 5
done; wait
for s in u2 c10 u1 snap5 both equal; do echo "== $s"; grep -E "^start|^depth|EXACT|^END" real/$s/log.txt | cut -c1-230; done
