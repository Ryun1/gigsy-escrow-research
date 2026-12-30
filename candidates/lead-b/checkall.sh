#!/bin/bash
# checkall.sh FILE: every differential test we have, in parallel. Exit 0 only if all report 0 differences.
F=$1; P=.venv/bin/python; D=$(mktemp -d); r=0
$P candidates/lead-b/samekey.py $F >$D/1 2>&1 & $P candidates/lead-b/datumwinner.py $F >$D/2 2>&1 & $P lab/marker.py $F >$D/3 2>&1 &
$P lab/ledger.py $F 8000 17 >$D/4 2>&1 & $P lab/redeem.py $F >$D/5 2>&1 & $P lab/grid.py $F >$D/6 2>&1 & wait
for i in 1 2 3 4 5 6; do cat $D/$i; grep -q "[, ]0 differences" $D/$i || r=1; done
[ $r = 0 ] && echo "ALL CLEAN" || echo "FAILED"; exit $r
