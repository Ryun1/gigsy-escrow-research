#!/bin/bash
# next.sh: the queued jobs one after the other, each taking its own place in the line (one at a time)
cd "$(dirname "$0")"; for j in "$@"; do until grep -qE '^done|error' tmp/${W}.log; do sleep 5; done; ./$j.sh > tmp/$j.log 2>&1; W=$j; done
