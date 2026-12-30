#!/bin/zsh
X=(cases/q7.txt base-11038.tok --sharp cases/hot.sharp --areas pairs/hot.tok --area 1,2,3,4,5 --slack 9 --keep 40 --fast)
[ -f cases/hot.sharp ] || cp cases/all.sharp cases/hot.sharp
case $1 in
w) ./refill15 $X --lo 12 --hi 62 --secs 60 --total 560 --tag w > H1.log 2>&1;;
k) ./refill15 $X --kept 1 --lo 12 --hi 48 --secs 40 --total 590 --tag k > H2.log 2>&1;;
esac
