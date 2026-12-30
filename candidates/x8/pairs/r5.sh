#!/bin/zsh
X=(cases/q7.txt base-11038.tok --sharp cases/all.sharp --areas pairs/areas.tok --slack 1 --keep 40)
./refill13 $X --area 99 --lo 12 --hi 60 --secs 20 --total 560 --tag wr > w5.log 2>&1
./refill13 $X --area 99 --kept 1 --lo 12 --hi 48 --secs 12 --total 580 --tag kr > k5.log 2>&1
