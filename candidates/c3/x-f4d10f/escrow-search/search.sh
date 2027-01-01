#!/bin/bash
# search.sh NAME MODE(0-3): exhaustive refill of one escrow start (NAME.src here). Prints the finds under 10,301. Run through slot.sh.
cd "$(dirname "$0")/../../../.." || exit 1; O=candidates/c3/x-f4d10f/escrow-search; N=$1; M=("--lo 12 --hi 44 --secs 3" "--kept 1 --lo 12 --hi 44 --secs 2" "--lo 45 --hi 72 --secs 8" "--kept 1 --lo 45 --hi 110 --secs 6")
D=$O/$N-$2; mkdir -p $D; cp $O/$N.src $D/start.src; [ -s candidates/c3/escrow/tests.sharp ] || true
lab/c3/refill.sh escrow $D/start.src ${M[$2]} --total ${TOTAL:-280} --slack 0 > $D/log 2>&1
grep -E '^(CHEAPER MUTANT|  FOUND)' $D/log | sed -E 's/^CHEAPER MUTANT ([0-9.]+) [0-9]+ /\1 /; s/^  FOUND ([0-9.]+) [0-9]+ bits: /\1 /' | sort -n | uniq | awk '$1 < 10300.01' > $D/finds
echo "$N mode $2: $(grep -c COMPLETE $D/log) of $(sed -n 3p $D/log) finished, $(grep -cE '^(CHEAPER|  FOUND)' $D/log) finds, $(wc -l < $D/finds) under 10,300: $(head -1 $D/finds | cut -d' ' -f1)"
