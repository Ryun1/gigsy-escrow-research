#!/bin/sh
C=cases/q7.txt
./refill6 $C base-11038.tok --sharp cases/all.sharp --lo 88 --hi 112 --only 6 --start 45 --step 5 --secs 22 --cap 60000 > c0.log 2>&1
./refill6 $C f1.tok --sharp cases/all.sharp --lo 70 --hi 74 --start 45 --step 5 --secs 0.01 > c1i.log 2>&1
