#!/bin/bash
# p.sh NAME..: prices v/*NAME-*.src on the judge's machine
H=/Users/xxxx/auto-research/gigsy-escrow-research; cd $H/candidates/c3/x-c05188/values
for n in "$@"; do $H/.venv/bin/python run.py $n $(ls v/$n-*.src v/UNSAFE-$n-*.src 2>/dev/null); done
