#!/bin/sh
# we (w23/e) and c6a with NOHIT, then h2 and p-hashs as normal runs, then d8u with NOHIT. u3 and both stop after the level they are on. Four of mine at most on battery, five on mains
cd "$(dirname "$0")"
lv() { grep -c "^depth" real4/$1/log.txt; }; a=$(lv u3); b=$(lv both)
( for z in "u3 $a" "both $b"; do set -- $z; ( while [ "$(lv $1)" -le "$2" ] && ! grep -q "^END" real4/$1/log.txt; do sleep 10; done; p=$(pgrep -f "real4-$1\$"); [ -n "$p" ] && cp real4/$1/log.txt real4/$1/log-before-stop.txt && kill -TERM $p && echo "stopped after $(lv $1) levels, no gain (hub's request)" > real4/$1/STOPPED.txt ) & done; wait ) &
for z in "we n" "c6a n" "h2 -" "phs -" "d8u n"; do set -- $z
  while :; do n=$(./mine.sh); c=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); l=5; pmset -g batt | grep -q "Battery Power" && l=4; [ "$n" -lt $l ] && [ "$c" -ge 30 ] && break; sleep 15; done
  echo "$(date -u +%H:%M) start $1"; if [ "$2" = n ]; then ./real4n.sh $1 & else ./real4.sh $1 & fi; sleep 5; done
wait; for s in we c6a h2 phs d8u u3 both; do echo "== $s"; grep -E "^start|^depth|EXACT|TRIMMED|^END" real4/$s/log.txt | cut -c1-240; done
