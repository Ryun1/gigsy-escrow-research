#!/bin/bash
# e34.sh: e.sh with 34 bits of growth. e.sh CUT BELOW TAG args..: one repair run on the escrow from UNSAFE-no-CUT.src with its piece (or from UNSAFE-1448-T, tag and extra without a piece)
export REFILL=/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/coord-f46f26/repair/target-v10/release/refill
cd /Users/xxxx/auto-research/gigsy-escrow-research; H=candidates/c3/x-c05188/e-cuts; F=$H/UNSAFE-no-$1.src; [ -f $F ] || F=$H/UNSAFE-$1.src
P=(); case $1 in sign|poster|deadline|pay) P=(--piece "$(.venv/bin/python $H/piece.py $1)");; esac
candidates/c3/coord-f46f26/repair/run.sh escrow $F c051-e-$1-$3 $2 "${P[@]}" --room 480 --slack 34 "${@:4}" > /dev/null
O=candidates/c3/coord-f46f26/repair/out/c051-e-$1-$3/out; echo "$1 $3 under $2: $(tail -1 $O | cut -c1-80) $(grep -o 'FOUND [0-9.]* [0-9]* bits' $O | sort | uniq -c | tr '\n' ' ')$(grep -m1 panick $O)"
