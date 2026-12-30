#!/bin/bash
# t.sh NAME..: generate, price and fast-check
cd /Users/xxxx/auto-research/gigsy-escrow-research; .venv/bin/python candidates/z1/gen.py || exit 1
f=(); for n in "$@"; do f+=(candidates/z1/$n.src); done
candidates/y0/run.sh price "${f[@]}" | sed 1d; bash candidates/x0/fast/fast.sh "${f[@]}" 2>&1 | grep -v '^program [0-9]* = '
