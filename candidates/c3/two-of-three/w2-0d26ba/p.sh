#!/bin/bash
# p.sh NAME..: price of each, then the number of wrong answers
cd /Users/xxxx/auto-research/gigsy-escrow-research; W=candidates/c3/two-of-three/w2-0d26ba; h=(); for f in "$@"; do nice .venv/bin/python lab/r2/tohex.py $W/$f.src >/dev/null; h+=($W/$f.hex); done
nice .venv/bin/python lab/c3/c3.py price lab/c3/work/two-of-three.json "${h[@]}"
