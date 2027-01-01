#!/bin/bash
# pr.sh FILES : balance check then price
D=/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/e-blind
for f in "$@"; do python3 $D/bal.py $D/$f | grep -v '^open: \[\]'; $D/../../tools-b87ff1/check.sh escrow $D/$f 2>&1 | tail -1 | sed "s|$D/||"; done
