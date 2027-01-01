#!/bin/bash
# smooth2.sh: wide spread over right programs, two of each price
cd "$(dirname "$0")"; for x in counter:60 swap:75 escrow:50 time-lock:80 shop:80 owner:80 two-of-three:80 secret:90; do n=${x%:*}; ./run.sh $n smooth --secs 55 --slack ${x#*:} --same 2 --show 0 > log/$n.wide2; echo "== $n $(grep start log/$n.wide2)"; grep -c HIT log/$n.wide2; grep HIT log/$n.wide2 | head -3; sed -n '/opened/,$p' log/$n.wide2 | cut -c1-75; done
