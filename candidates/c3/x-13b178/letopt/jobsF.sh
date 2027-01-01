#!/bin/bash
# escrow only, one job at a time: the live program with 4 names, the sweep over every core in parts, the climb
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; L=tool/bin/letopt4
run() { o=$1; shift; $S perl -e 'alarm shift; exec @ARGV' 240 $L $W/escrow.cases "$@" --live 10080.3 --dump out/$o.tsv > out/$o.log 2>&1; echo "exit $?" >> out/$o.log; }
run live4 tok/escrow_best-10174.tok --k 4 --slack 60 --keep 3 --secs 225 -v --dumpn 100
run part0 lib/escrow.tok --skip 0 --take 160 --from 2 --only-full --k 3 --slack 40 --show 1 --dumpn 5 --top 200
run climb tok/escrow_best-10174.tok --climb --k 2 --slack 130 --write 25 --width 8 --levels 8 --secs 220 --show 6 --dumpn 60 --top 200
for i in 1 2 3 4 5 6; do run part$i lib/escrow.tok --skip $((i*160)) --take 160 --from 2 --only-full --k 3 --slack 40 --show 1 --dumpn 5 --top 200; done
