#!/bin/bash
# batch.sh "NAME FILE SECS".. : the restructuring search on each, one after another; finds into FILE.moves. Waits up to 2 hours in all for slot.sh to allow heavy work.
cd "$(dirname "$0")/../../../.." || exit 1; A=candidates/c3/x-f4d10f/atlas; end=$((SECONDS + 7200))
for j in "$@"; do set -- $j; while :; do candidates/c3/x-f4d10f/slot.sh lab/c3/moves.sh $1 $A/$2.src $3 > $A/$2.moves 2>&1; [ $? = 75 ] || break; [ $SECONDS -lt $end ] || exit 75; sleep 30; done
echo "$2: $(grep FOUND $A/$2.moves | sed -E 's/.*FOUND +//' | sort -n | head -1)"; done
