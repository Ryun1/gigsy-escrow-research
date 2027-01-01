#!/bin/bash
# rr.sh BELOW LAYOUT CUT RUN: one repair run and its finds
cd /Users/xxxx/auto-research/gigsy-escrow-research; BELOW=$1 ONLY=$2 RUNS=$4 .venv/bin/python candidates/c3/x-c05188/orch/repair.py $3 | grep -o "^c051[^ :]*\|to beat.*\|panick.*" | cut -c1-120
grep -o "FOUND [0-9.]* [0-9]* bits" candidates/c3/coord-f46f26/repair/out/c051-$2-$3-$4/out | sort | uniq -c
