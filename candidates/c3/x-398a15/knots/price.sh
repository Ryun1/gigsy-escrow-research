#!/bin/bash
# price.sh: prices and tests every real/NAME-*.src that has no line yet in out/prices.txt (inside slot.sh)
cd "$(dirname "$0")/../../../.."; K=candidates/c3/x-398a15/knots
for f in $K/real/*.src; do b=$(basename $f .src); grep -q "^$b " $K/out/prices.txt 2>/dev/null && continue; n=${b%%-*}; echo "$b $(lab/c3/moves.sh $n $f --check 2>&1 | tr '\n' ' ')" >> $K/out/prices.txt; done
