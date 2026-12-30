#!/bin/sh
# p5 then plant-blind2 on frozen2, before queue2.sh (paused with SIGSTOP, pid in $1) goes on to equal
cd "$(dirname "$0")"
for s in p5 b2; do
  while :; do n=$(./mine.sh); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt 4 ] && [ "$b" -ge 30 ] && break; sleep 15; done
  echo "$(date -u +%H:%M) start $s"; ./exam2.sh $s & sleep 5
done
ps -o command= -p "$1" | grep -q queue2.sh && kill -CONT "$1" && echo "queue2 resumed"
wait; for p in p5 b2; do echo "== $p"; grep -E "^start|^depth|EXACT|TRIMMED|^END" exam2/$p/log.txt | cut -c1-240; done
