#!/bin/bash
# floor.sh: UNSAFE-floor (live frame, tag unproved, start read as in the live one) through the repair tool, after two2.sh
cd "$(dirname "$0")"; until grep -q "^DONE" two3.log; do sleep 10; done
for a in "w1 --lo 4 --hi 34 --secs 10 --total 56" "k1 --kept 1 --lo 4 --hi 22 --secs 8 --total 56" "t1 --kept 2 --lo 4 --hi 18 --secs 10 --total 56" "w2 --lo 35 --hi 42 --secs 25 --total 57" "k2 --kept 1 --lo 23 --hi 26 --secs 25 --total 57" "k3 --kept 1 --lo 27 --hi 30 --secs 25 --total 57" "t2 --kept 2 --lo 19 --hi 21 --secs 25 --total 57" "t3 --kept 2 --lo 22 --hi 24 --secs 25 --total 57"; do ./e.sh floor 10173.7 $a; done
echo DONE
