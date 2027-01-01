#!/bin/bash
# pick.sh PID: repairs of UNSAFE-pick-no-tag and parts of pick.src, ahead of real.sh (PID, paused meanwhile)
cd "$(dirname "$0")"
for a in "w1 --lo 4 --hi 34 --secs 10 --total 56" "k1 --kept 1 --lo 4 --hi 22 --secs 8 --total 56" "w2 --lo 35 --hi 40 --secs 25 --total 57" "w3 --lo 41 --hi 46 --secs 25 --total 57" "k2 --kept 1 --lo 23 --hi 26 --secs 20 --total 57" "k3 --kept 1 --lo 27 --hi 30 --secs 25 --total 57" "t1 --kept 2 --lo 4 --hi 18 --secs 10 --total 56" "t2 --kept 2 --lo 19 --hi 23 --secs 20 --total 57"; do ./e.sh pick-no-tag 10173.7 $a; done
kill -CONT $1; echo DONE
