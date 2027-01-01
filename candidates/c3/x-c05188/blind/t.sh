#!/bin/bash
# t.sh NAME FILE..  check.sh and the profile
cd /Users/xxxx/auto-research/gigsy-escrow-research; n=$1; shift
for f in "$@"; do python3 candidates/c3/x-c05188/blind/bal.py candidates/c3/x-c05188/blind/$f || continue; candidates/c3/tools-b87ff1/check.sh $n candidates/c3/x-c05188/blind/$f; .venv/bin/python candidates/c3/x-c05188/blind/prof.py $n candidates/c3/x-c05188/blind/$f | tail -1; done
