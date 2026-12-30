#!/bin/zsh
cp cases/all.sharp cases/hot2.sharp
./refill15 cases/q7.txt base-11038.tok --sharp cases/hot2.sharp --areas pairs/hot.tok --area 1,2,3,4,5 --slack 9 --keep 40 --fast --kept 1 --lo 12 --hi 48 --skip 18 --secs 40 --total 420 --tag k > H3.log 2>&1
for i in 159 167 168; do ./refill15 cases/q7.txt base-11038.tok --sharp cases/w.sharp --areas pairs/areas.tok --slack 1 --keep 40 --kept 1 --lo 12 --hi 48 --only $i --secs 200 --tag k > K3-$i.log 2>&1; done
