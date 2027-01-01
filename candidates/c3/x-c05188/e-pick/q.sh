#!/bin/bash
# one job at a time through the shared slot
cd "$(dirname "$0")"; for f in run1 run4 run5; do ../../x-398a15/slot.sh ./$f.sh > $f.log 2>&1; done
