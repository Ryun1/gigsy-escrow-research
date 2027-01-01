#!/bin/bash
# rnd.sh: after run.sh has ended, share the random 300 (escrow-rnd.tok) with a cut-off of 100 instead of 40, so that anything within 50 of the live price shows
cd "$(dirname "$0")/.." || exit 1; while kill -0 "$1" 2>/dev/null; do sleep 5; done
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work
for i in 0 50 100 150 200 250; do $S perl -e 'alarm shift; exec @ARGV' 420 tool/bin/l5 $W/escrow.cases join/escrow-rnd.tok --skip $i --take 50 --from 2 --k 3 --slack 100 --show 1 --dumpn 3 --top 200 --live 10080.3 -v --dump join/escrow-rnd$i.tsv > join/escrow-rnd$i.log 2>&1; echo "random $i: exit $?, starts $(grep -c '^== ' join/escrow-rnd$i.log), finished $(grep -c '^  [0-9]* cores.*programs made' join/escrow-rnd$i.log), best $(cut -f1 join/escrow-rnd$i.tsv | sort -n | head -1)"; done
