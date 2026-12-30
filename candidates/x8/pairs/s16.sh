#!/bin/zsh
while pgrep -f "pairs/s14.sh k" >/dev/null; do sleep 5; done
./refill14 cases/q7.txt e1.tok --sharp cases/e1.sharp --lo 10 --hi 60 --slack 1 --keep 40 --secs 30 --total 300 --tag e > E1.log 2>&1
./refill14 cases/q7.txt e1.tok --sharp cases/e1.sharp --kept 1 --lo 12 --hi 48 --slack 1 --keep 40 --secs 20 --total 580 --tag ek > E2.log 2>&1
