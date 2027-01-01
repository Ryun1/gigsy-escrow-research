#!/bin/bash
# m.sh FILE BELOW TAG args..: one repair run from a file of this folder, through the queue
cd /Users/xxxx/auto-research/gigsy-escrow-research; H=candidates/c3/x-c05188/e-relax
candidates/c3/x-398a15/slot.sh candidates/c3/coord-f46f26/repair/run.sh escrow $H/$1.src c051-rx-$3 $2 --room 480 --slack 24 "${@:4}" > /dev/null
O=candidates/c3/coord-f46f26/repair/out/c051-rx-$3/out; echo "$1 $3 under $2: $(tail -1 $O | cut -c1-80) $(grep -o 'FOUND [0-9.]* [0-9]* bits' $O | sort | uniq -c | tr '\n' ' ')$(grep -m1 panick $O)"
