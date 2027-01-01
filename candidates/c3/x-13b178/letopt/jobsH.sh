#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
while pgrep -f '^/bin/bash ./jobsG.sh' > /dev/null; do sleep 5; done
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; L=tool/bin/l5
run() { o=$1; shift; $S perl -e 'alarm shift; exec @ARGV' 240 $L $W/escrow.cases "$@" --reshare --dump out/$o.tsv --state out/$o.state > out/$o.log 2>&1; echo "exit $?" >> out/$o.log; }
run re3-10205 tok/escrow_best-10205.tok --k 2 --slack 40 --coreslack 90 --secs 225 --width 40 --levels 3 --same 1 --show 3 --dumpn 100 --top 60
run re3-10174 tok/escrow_best-10174.tok --live 10080.3 --k 2 --slack 40 --coreslack 90 --secs 225 --width 40 --levels 6 --same 1 --show 3 --dumpn 100 --top 60
run re2-10174 tok/escrow_best-10174.tok --live 10080.3 --k 3 --slack 130 --coreslack 330 --secs 225 --width 8 --levels 1 --show 3 --dumpn 100 --top 60
