#!/bin/bash
# t.sh FILE.src..: price (with award and refund run costs) and wrong answers on the stored transactions
cd "$(dirname "$0")/../../../.."; for f in "$@"; do f=${f#$PWD/}; [ -f "$f" ] || f=candidates/c3/escrow/w-0d26ba/$f; .venv/bin/python candidates/c3/escrow/w-0d26ba/priceall.py $PWD/$f | tail -1 | cut -c1-90 ; lab/c3/moves.sh escrow $f --check 2>&1 | grep -o '|.*' ; done
