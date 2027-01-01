#!/bin/bash
# n3s.sh: d6b-n3 again with 34 bits of growth (1,429 to 1,463), after d6n.sh, one run at a time
cd "$(dirname "$0")"; until grep -q "^DONE" d6n.log; do sleep 15; done
for a in "sw1 --lo 4 --hi 24 --secs 12 --total 57" "sw2 --lo 25 --hi 34 --secs 25 --total 57" "sk1 --kept 1 --lo 4 --hi 16 --secs 12 --total 57" "sk2 --kept 1 --lo 17 --hi 21 --secs 20 --total 57" "sk3 --kept 1 --lo 22 --hi 24 --secs 28 --total 57" "st1 --kept 2 --lo 4 --hi 13 --secs 12 --total 57" "st2 --kept 2 --lo 14 --hi 17 --secs 20 --total 57"; do ./e34.sh d6b-n3 10173.0 $a; done; echo DONE
