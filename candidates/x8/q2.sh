#!/bin/sh
C=cases/q7.txt
./refill5 $C e1.tok --lo 10 --hi 56 --secs 2 --total 300 > e0.log 2>&1
cp cases/q7.txt.e1.tok.sharp cases/e1.sharp
./refill5 $C e1.tok --fix --sharp cases/e1.sharp --lim 1471 --below 11090 --leaves 1 --edits 1 --climb 3 --total 600 > e1f.log 2>&1
./refill5 $C e1.tok --kept 1 --lo 16 --hi 52 --secs 2 --total 700 > e1k.log 2>&1
