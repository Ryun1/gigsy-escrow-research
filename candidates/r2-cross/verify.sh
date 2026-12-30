#!/bin/sh
# verify.sh NAME: encode, run the contest's judge, then the full kit; if both pass and it is cheaper, make it best
cd /Users/xxxx/auto-research/gigsy-escrow-research; f=candidates/r2-cross/$1
.venv/bin/python candidates/r2-cross/enc.py $f.src
j=$(node lab/r2/official.mjs $f.hex); echo "$j"
k=$(.venv/bin/python candidates/r2-cross/chk.py $f.hex --full); echo "$k" | head -20
a=$(echo "$j" | sed -n 's/.*award \([0-9]*\).*SAFE.*/\1/p'); b=$(cat candidates/r2-cross/best.price 2>/dev/null || echo 99999)
if [ -n "$a" ] && echo "$k" | grep -q '| EXACT \(|\|on everything the chain\)' && [ "$a" -lt "$b" ]; then cp $f.src candidates/r2-cross/best.src; cp $f.hex candidates/r2-cross/best.hex; echo $a > candidates/r2-cross/best.price; echo "NEW BEST $a"; fi
