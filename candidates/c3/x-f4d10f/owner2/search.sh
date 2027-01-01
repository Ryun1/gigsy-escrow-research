#!/bin/bash
# search.sh PART(0-11): one part of the exhaustive refill of owner, from the two starts that pass the batch check. Prints finds under 3,349 and whether they pass batch.py. Run each part through slot.sh, at most 3 at once.
cd "$(dirname "$0")/../../../.." || exit 1; O=candidates/c3/x-f4d10f/owner2; W=candidates/c3/owner/w-0d26ba
S=($W/f1-lambdas-datum-outside $W/best-3350); M=("--lo 12 --hi 44 --secs 6" "--lo 45 --hi 70 --secs 12" "--kept 1 --lo 12 --hi 48 --secs 5" "--lo 66 --hi 105 --secs 100" "--kept 1 --lo 48 --hi 130 --secs 40" "--kept 2 --lo 24 --hi 150 --secs 30"); if [ $1 -lt 6 ]; then i=$(($1 / 3)); m=$(($1 % 3)); else i=$((($1 - 6) / 3)); m=$(($1 % 3 + 3)); fi
D=$O/part$1; mkdir -p $D; cp ${S[$i]}.src $D/start.src
lab/c3/refill.sh owner $D/start.src ${M[$m]} --total ${TOTAL:-420} --slack ${SLACK:-8} --with sndPair,tailList,equalsByteString > $D/log 2>&1
grep -E '^(CHEAPER MUTANT|  FOUND)' $D/log | sed -E 's/^CHEAPER MUTANT ([0-9.]+) [0-9]+ /\1 /; s/^  FOUND ([0-9.]+) [0-9]+ bits: /\1 /' | sort -un | awk '$1 < 3348.01' > $D/finds; n=0
while read -r price src; do n=$((n + 1)); [ $n -gt 40 ] && break; echo "$src" > $D/f$n.src; .venv/bin/python lab/r2/tohex.py $D/f$n.src > /dev/null; echo "$price f$n $(.venv/bin/python candidates/c3/w-0d26ba-orch/batch.py owner $D/f$n.hex | tail -1 | grep -oE 'batches: [^|]*')"; done < $D/finds
echo "part $1: $(grep -c COMPLETE $D/log) of $(grep -c '^#' $D/log) parts finished, $(wc -l < $D/finds) finds under 3,348.01"; tail -2 $D/log | cut -c1-200
