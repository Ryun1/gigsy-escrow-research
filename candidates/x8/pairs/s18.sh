#!/bin/zsh
./refill15 cases/q7.txt pairs/p1-drop2.tok --sharp cases/w.sharp --areas pairs/p1-drop2.m.tok --area 1 --kept 1 --lo 30 --hi 36 --slack 0 --secs 40 --total 150 > pairs/p1-drop2-1.log 2>&1
X=(cases/q7.txt base-11038.tok --sharp cases/w.sharp --areas pairs/areas.tok --slack 1 --keep 40)
./refill15 $X --kept 1 --lo 12 --hi 48 --skip 169 --secs 60 --total 400 --tag k > K2.log 2>&1
