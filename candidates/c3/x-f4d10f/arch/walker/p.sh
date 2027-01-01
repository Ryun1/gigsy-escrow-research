#!/bin/bash
# p.sh FILE.src..: price and wrong answers; the contract is the first part of the name
D="$(cd "$(dirname "$0")" && pwd)"; for f in "$@"; do b=$(basename $f .src); n=${b%%-*}; [ $n = tl ] && n=time-lock; echo "$b $(cd $D/../../../../.. && lab/c3/moves.sh $n $D/$b.src --check 2>&1 | tail -1)"; done
