#!/bin/bash
# escrow, second search: changes to the shared program, each shared again the best way
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-13b178/letopt
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; L=tool/bin/l5
run() { o=$1; shift; $S perl -e 'alarm shift; exec @ARGV' 240 $L $W/escrow.cases "$@" --reshare --dump out/$o.tsv --state out/$o.state > out/$o.log 2>&1; echo "exit $?" >> out/$o.log; }
run re-10174 tok/escrow_best-10174.tok --live 10080.3 --k 2 --slack 60 --secs 225 --width 8 --levels 6 --show 6 --dumpn 100 --top 60
run re-10205 tok/escrow_best-10205.tok --k 2 --slack 60 --secs 225 --width 8 --levels 6 --show 6 --dumpn 100 --top 60
run re-10289 tok/escrow_best-10289.tok --k 2 --slack 60 --secs 225 --width 8 --levels 6 --show 6 --dumpn 100 --top 60
