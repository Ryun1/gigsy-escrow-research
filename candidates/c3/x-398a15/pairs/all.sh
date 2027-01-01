#!/bin/bash
# all.sh SEED: every mode on one seed with the repaired pairs, inside one slot (about 3 minutes)
cd "$(dirname "$0")/../../../.." || exit 1; P=candidates/c3/x-398a15/pairs; s=$1
go() { m=$1; shift; $P/target/release/pairs candidates/c3/x-f4d10f/arch/micro/cases/counter.cases $P/seeds/$s.tok 7720 $m --show 4 "$@" >> $P/log/$s.$m 2>&1; }
go tab --secs 45; go mix --secs 45; go two --secs 45; go smooth --secs 40 --slack 60 --same 2; echo "$s done" >> $P/log/end
