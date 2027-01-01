#!/bin/bash
# price and quick check for my files
cd /Users/xxxx/auto-research/gigsy-escrow-research; W=candidates/c3/swap/w-0d26ba
for f in "$@"; do F=$W/$f; .venv/bin/python lab/r2/tohex.py $F.src && .venv/bin/python lab/c3/c3.py price lab/c3/work/swap.json $F.hex | tail -1; [ -n "$C" ] && lab/c3/moves.sh swap $F.src --check | tail -2; done
