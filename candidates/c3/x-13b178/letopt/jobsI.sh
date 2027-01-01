#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
while pgrep -f 'lib/escrow.tok --skip 800' > /dev/null; do sleep 5; done
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; L=tool/bin/l5
run() { o=$1; shift; $S perl -e 'alarm shift; exec @ARGV' 240 $L $W/escrow.cases "$@" --live 10080.3 --dump out/$o.tsv > out/$o.log 2>&1; echo "exit $?" >> out/$o.log; }
run new4 lib/escrow-new.tok --from 2 --only-full --k 4 --slack 40 --show 1 --dumpn 5 --top 200
O="--reshare --state out/frames.state --k 2 --slack 60 --coreslack 90 --same 1 --width 30 --levels 3 --show 2 --dumpn 40 --top 60"
run frames0 lib/frames.tok --skip 0 --take 2 --secs 112 $O
run frames1 lib/frames.tok --skip 5 --take 4 --secs 56 $O
run part6 lib/escrow.tok --skip 960 --take 160 --from 2 --only-full --k 3 --slack 40 --show 1 --dumpn 5 --top 200
