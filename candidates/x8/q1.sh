#!/bin/sh
# one process at a time
C=cases/q7.txt; S=cases/all.sharp
./refill5 $C base-11038.tok --lo 12 --hi 54 --secs 3 --total 420 > a0.log 2>&1
cp cases/q7.txt.base-11038.tok.sharp $S
./refill5 $C UNSAFE-z2-notag.tok --fix --sharp $S --lim 1483 --below 11123 --leaves 2 --edits 0 --climb 3 --total 300 > z0.log 2>&1
./refill5 $C UNSAFE-z2-notag.tok --fix --sharp $S --lim 1483 --below 11123 --leaves 1 --edits 1 --climb 3 --total 700 > z1.log 2>&1
./refill5 $C base-11038.tok --fix --sharp $S --lim 1511 --below 11037 --leaves 1 --edits 1 --climb 3 --total 700 > b1.log 2>&1
