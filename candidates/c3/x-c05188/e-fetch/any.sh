#!/bin/bash
# any.sh KIND FROM TO BASE PARTS: any.py in parts, each through the shared slot
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/e-fetch; export PYTHONPATH=../../../../lab
for ((i=0;i<$5;i++)); do f=any-$1-$2-$3-$4-$i.txt; [ -s $f ] || ../../x-398a15/slot.sh ../../../../.venv/bin/python any.py $1 $2 $3 $4 $i/$5 > $f 2>&1; done
