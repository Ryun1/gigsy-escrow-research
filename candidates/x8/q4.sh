#!/bin/sh
C=cases/q7.txt
./refill6 $C f1.tok --sharp cases/all.sharp --lo 70 --hi 74 --only 1 --start 50 --step 4 --secs 25 --cap 60000 > c1.log 2>&1
./refill6 $C base-11038.tok --sharp cases/all.sharp --multi 0 --up 2 --region 40 --spare 0 --secs 0.1 --total 280 > m0.log 2>&1
./refill6 $C base-11038.tok --sharp cases/all.sharp --multi 1 --up 2 --region 40 --spare 0 --secs 0.1 --total 280 > m1.log 2>&1
