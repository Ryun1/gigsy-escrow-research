#!/bin/sh
# chk.sh FILE..: price, bits, steps, wrong answers, padding
cd "$(dirname "$0")/../../../.."; for f in "$@"; do f=candidates/c3/x-9f68e4/e4-sharing/$(basename $f); echo "== $(basename $f)"; lab/c3/moves.sh escrow $f --check 2>&1 | tail -2; .venv/bin/python candidates/c3/x-f4d10f/profile/prof.py escrow $f 2>&1 | head -1 | grep -o '([0-9]* bits.*steps)'; done
