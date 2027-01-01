#!/bin/bash
# the rest of sweep.sh's sets, about a minute a part, through the shared slot
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/e-fetch; export PYTHONPATH=../../../../lab
tail -n +101 sets3.txt | split -l 320 - rest-
for p in rest-??; do [ -s least-$p.txt ] || ../../x-398a15/slot.sh ../../../../.venv/bin/python orders3.py least $(cat $p) > least-$p.txt 2>&1; done
