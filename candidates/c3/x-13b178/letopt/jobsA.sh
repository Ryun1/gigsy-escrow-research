#!/bin/bash
# one job at a time: climbs over changed forms, each judged by the best sharing
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; L=tool/bin/letopt2
for x in "two-of-three 2 4906.9 lib/two-of-three-1.tok" "swap 2 6135.7 lib/swap-1.tok" "shop 2 5841.2 lib/shop-1.tok" "counter 3 7626.9 lib/counter-1.tok" "escrow 2 10080.3 tok/escrow_best-10174.tok"; do set -- $x
  $S perl -e 'alarm shift; exec @ARGV' 240 $L $W/$1.cases $4 --climb --k $2 --live $3 --slack 130 --write 25 --width 10 --levels 9 --secs 225 --show 6 --dump out/climb-$1.tsv --dumpn 60 --top 200 > out/climb-$1.log 2>&1; echo "exit $?" >> out/climb-$1.log
done
