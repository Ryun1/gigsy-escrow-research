#!/bin/bash
# tagex.sh PID: two kept pieces on f46f26's pick-tagex (only a refund's tag unproved), ahead of real.sh (PID, paused meanwhile)
cd "$(dirname "$0")"
for a in "t1 --kept 2 --lo 4 --hi 17 --secs 12 --total 57" "t2 --kept 2 --lo 18 --hi 20 --secs 25 --total 57" "t3 --kept 2 --lo 21 --hi 22 --secs 25 --total 57" "t4 --kept 2 --lo 23 --hi 24 --secs 25 --total 57" "t5 --kept 2 --lo 25 --hi 26 --secs 25 --total 57"; do ./e.sh pick-tagex 10173.7 $a; done
kill -CONT $1; echo DONE
