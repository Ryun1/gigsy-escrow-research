#!/bin/bash
# one job at a time: the sweeps
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; L=tool/bin/letopt
$S perl -e 'alarm shift; exec @ARGV' 240 $L $W/escrow.cases all.tok --screen 10424 lib/escrow.tsv > out/screen-escrow.log 2>&1
../../../../.venv/bin/python totok.py lib/escrow.tsv
for x in "two-of-three 3 4906.9" "swap 3 6135.7" "shop 3 5841.2" "counter 3 7626.9" "escrow 2 10080.3" "time-lock 3 4902.2" "owner 3 3213" "secret 3 2139.9"; do set -- $x
  $S perl -e 'alarm shift; exec @ARGV' 240 $L $W/$1.cases lib/$1.tok --only-full --k $2 --live $3 --slack 30 --show 1 --dump out/sweep-$1.tsv --dumpn 5 --top 300 > out/sweep-$1.log 2>&1; echo "exit $?" >> out/sweep-$1.log
done
