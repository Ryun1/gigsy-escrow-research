#!/bin/zsh
for k in const bound drop drop2 arg whole; do for nk in 0 1; do ./refill14 cases/q7.txt pairs/p1-$k.tok --sharp cases/all.sharp --areas pairs/p1-$k.m.tok --area 1 --kept $nk --lo 4 --hi 60 --slack 0 --secs 10 --total 60 > pairs/p1-$k-$nk.log 2>&1; done; done
