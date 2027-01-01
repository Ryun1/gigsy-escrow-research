#!/bin/bash
# twoof.sh SEED: pairs, then mend-v2, on an exact two-of-three, target 5,086 (a hit still needs two2/batch3.py)
cd "$(dirname "$0")/../../../.." || exit 1; X=candidates/c3/x-398a15; P=$X/pairs; s=$1; C=candidates/c3/x-f4d10f/arch/micro/cases/two-of-three.cases
go() { m=$1; shift; $P/target/release/pairs $C $P/seeds/$s.tok ${TARGET:-5086} $m --show 6 "$@" >> $P/log/$s.$m 2>&1; }
go tab --secs 45; go mix --secs 45; go two --secs 60 --part 0/2; go two --secs 60 --part 1/2
M=candidates/c3/x-9f68e4/r1-superopt/mend/mend-v2
$M lab/c3/work/two-of-three.cases $P/seeds/$s.tok --w 26 --each 0.6 --secs 150 --slack 20 -v >> $X/mend/$s.log 2>&1
