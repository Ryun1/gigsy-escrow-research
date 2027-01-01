#!/bin/bash
# queue.sh: one search at a time, the most promising first (starts from seeds/ and near/)
cd "$(dirname "$0")"; R=$PWD
go() { f=$1; m=$2; k=$3; shift 3; n=$(basename $f | sed -E 's/-[0-9]+(-[0-9]+)?$//'); t=$(basename $f); for ((i=0;i<k;i++)); do SRC=$R/$f.tok ./run.sh $n $m --secs 52 --part $i/$k --show 4 "$@" >> log/q-$t.$m 2>&1; done; echo "$t $m hits $(grep -c HIT log/q-$t.$m) $(grep opened log/q-$t.$m | tr '\n' ';' | cut -c1-200)"; }
go seeds/shop-785-1491 smooth 1 --slack 60 --same 2; go seeds/shop-785-1491 tab 1; go seeds/shop-785-1491 mix 1
go seeds/time-lock-693-1088 smooth 1 --slack 60 --same 2; go seeds/time-lock-693-1088 tab 1; go seeds/time-lock-693-1088 mix 1
go near/swap-848 two 8
go near/time-lock-704 two 4; go near/counter-976 two 12
echo done
