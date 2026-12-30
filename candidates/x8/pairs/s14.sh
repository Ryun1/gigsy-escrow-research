#!/bin/zsh
X=(cases/q7.txt base-11038.tok --sharp cases/all.sharp --areas pairs/areas.tok --slack 1 --keep 40)
case $1 in
w) ./refill14 $X --lo 12 --hi 60 --secs 30 --total 200 --tag w > W1.log 2>&1; ./refill14 $X --lo 60 --hi 90 --secs 60 --cap 100000 --total 350 --tag wl > W2.log 2>&1;;
k) ./refill14 $X --kept 1 --lo 12 --hi 48 --secs 30 --total 590 --tag k > K1.log 2>&1;;
esac
