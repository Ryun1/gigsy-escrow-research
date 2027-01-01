#!/bin/bash
# ck.sh LEVEL NAME..: wrong answers (fast check) and exact price, steps, spare bits
cd /Users/xxxx/auto-research/gigsy-escrow-research; W=candidates/c3/x-f4d10f/whole; L=$1; shift; H=()
python3 $W/bal.py $(printf "$W/%s.src " "$@"); for f in "$@"; do echo "$f $(lab/c3/moves.sh $L $W/$f.src --check | grep -o '|.*')"; .venv/bin/python lab/r2/tohex.py $W/$f.src && H+=("$W/$f.hex"); done
.venv/bin/python lab/c3/c3.py price lab/c3/work/$L.json "${H[@]}" | grep -v ^reference
