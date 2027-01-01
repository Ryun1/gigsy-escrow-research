#!/bin/bash
# check.sh NAME 'PROGRAM' OUT: turns a printed program into ../found/OUT.src, prices and tests it, and runs batch.py
cd "$(dirname "$0")/../../../../.." || exit 1; F=candidates/c3/x-f4d10f/arch/synth/found/$3.src; echo "$2" > "$F"
lab/c3/moves.sh "$1" "$F" --check | tail -1; .venv/bin/python lab/r2/tohex.py "$F" >/dev/null; .venv/bin/python candidates/c3/w-0d26ba-orch/batch.py "$1" "${F%.src}.hex" | tail -1
