#!/bin/sh
C=cases/q7.txt
./refill7 $C base-11038.tok --sharp cases/all.sharp --multi 0 --up 2 --region 40 --spare 8 --secs 0.1 --total 285 > m0.log 2>&1
./refill7 $C base-11038.tok --sharp cases/all.sharp --multi 1 --up 2 --region 40 --spare 8 --secs 0.1 --total 285 > m1.log 2>&1
./refill7 $C base-11038.tok --sharp cases/all.sharp --kept 1 --lo 16 --hi 48 --secs 2 --total 285 > b1k.log 2>&1
