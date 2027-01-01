#!/bin/bash
# sopen.sh: e-refund's UNSAFE-start-open (refuses awards without a start) through the repair tool, after nfam.sh
cd "$(dirname "$0")"; until grep -q "^DONE" nfam.log; do sleep 20; done
for a in "w1 --lo 4 --hi 34 --secs 10 --total 56" "w2 --lo 35 --hi 44 --secs 25 --total 57" "k1 --kept 1 --lo 4 --hi 22 --secs 8 --total 56" "k2 --kept 1 --lo 23 --hi 27 --secs 20 --total 57" "k3 --kept 1 --lo 28 --hi 31 --secs 25 --total 57" "t1 --kept 2 --lo 4 --hi 18 --secs 10 --total 56" "t2 --kept 2 --lo 19 --hi 23 --secs 20 --total 57"; do ./e.sh start-open 10173.7 $a; done; echo DONE
