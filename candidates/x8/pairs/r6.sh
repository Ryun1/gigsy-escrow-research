#!/bin/zsh
X=(cases/q7.txt base-11038.tok --sharp cases/all.sharp --areas pairs/areas.tok --slack 1 --keep 40)
./refill13 $X --area 1,2,3,4 --lo 12 --hi 48 --kept 1 --only 80 --secs 150 --tag kl > k6a.log 2>&1
./refill13 $X --area 1,2,3,4 --lo 12 --hi 48 --kept 1 --only 85 --secs 150 --tag kl > k6b.log 2>&1
./refill13 $X --lo 60 --hi 90 --secs 60 --cap 100000 --total 580 --tag wl > w6.log 2>&1
