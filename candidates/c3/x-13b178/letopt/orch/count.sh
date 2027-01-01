#!/bin/bash
# which escrow programs have a written-out form that is itself wrong (so --only-full covered nothing)
W=../../../../lab/c3/work/escrow.cases
for f in escrow escrow-new escrow-new2; do tool/bin/l5 $W lib/$f.tok --from 2 --only-full --k 1 --slack 0 --show 0 --top 1 --live 10080.3 -v > orch/count-$f.log 2>&1; echo "$f exit $?"; done
