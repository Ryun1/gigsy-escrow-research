#!/bin/zsh
# lets the run in progress finish, drops the rest of list 9, then runs list 10
until grep -q "Xr2-rkk2.log done" BATTERY || grep -q "FELL" BATTERY; do sleep 0.3; done
grep -q FELL BATTERY && exit
for p in $(pgrep -f "pairs/one.py pairs/l9.txt"); do for c in $(pgrep -P $p); do kill $c; done; kill $p; done
for c in $(pgrep -f "^./refill15 cases/q7.txt c10.tok"); do kill $c; done
exec python3 pairs/one.py pairs/l10.txt
