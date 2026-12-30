#!/bin/bash
# short frozen search from many different layouts, two at a time, while the battery is at 30% or more
cd "$(dirname "$0")"
one() { mkdir -p real/$1/found; cp frozen/kill.txt real/$1/; ln -sfn ../../../../y2/work/cases real/$1/cases; cp work/$1.tok real/$1/; cd real/$1 && SAME=4 exec nice -n 16 ../../frozen/search search $1.tok 1000 600 100 7 200 m-$1 > log.txt 2>&1; }
for s in "$@"; do
  while :; do n=$(jobs -rp | wc -l); b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$n" -lt 2 ] && [ "$b" -ge 30 ] && break; sleep 10; done
  (one $s) & sleep 2
done; wait
for s in "$@"; do echo "$s: $(grep -E '^start' real/$s/log.txt | head -1 | cut -c1-60) -> $(grep EXACT real/$s/log.txt | tail -1 | cut -c1-100)"; done
