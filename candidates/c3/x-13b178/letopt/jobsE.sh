#!/bin/bash
# escrow only, one job at a time (narrowed by the coordinator, 31 December): waits for the screen, then the sweep, then the climbs
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; L=tool/bin/letopt2
while kill -0 $1 2>/dev/null; do sleep 3; done
run() { o=$1; shift; $S perl -e 'alarm shift; exec @ARGV' 240 $L $W/escrow.cases "$@" --live 10080.3 --dump out/$o.tsv > out/$o.log 2>&1; echo "exit $?" >> out/$o.log; }
run live-k3 tok/escrow_best-10174.tok --k 3 --slack 60 --keep 5 --secs 200 -v --dumpn 100
../../../../.venv/bin/python totok.py lib/escrow.tsv
run sweep-escrow lib/escrow.tok --only-full --k 2 --slack 30 --show 1 --dumpn 5 --top 200
run climb-escrow tok/escrow_best-10174.tok --climb --k 2 --slack 130 --write 25 --width 8 --levels 8 --secs 220 --show 6 --dumpn 60 --top 200
