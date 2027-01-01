#!/bin/bash
# run.sh SEED [OPTIONS]: 9f68e4's mend on one of pairs/seeds (counter), logs here; through slot.sh
cd "$(dirname "$0")/../../../.." || exit 1; X=candidates/c3/x-398a15; s=$1; shift
candidates/c3/x-9f68e4/r1-superopt/mend/mend-v2 lab/c3/work/counter.cases $X/pairs/seeds/$s.tok "$@" >> $X/mend/$s.log 2>&1
