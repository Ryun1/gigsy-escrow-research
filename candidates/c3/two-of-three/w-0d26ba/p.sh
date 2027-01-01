#!/bin/bash
# p.sh FILE.src..: price and wrong answers
cd /Users/xxxx/auto-research/gigsy-escrow-research; for f in "$@"; do .venv/bin/python lab/r2/tohex.py $f >/dev/null && .venv/bin/python lab/c3/c3.py price lab/c3/work/two-of-three.json ${f%.src}.hex; lab/c3/moves.sh two-of-three $f --check 2>&1 | tail -2; done
