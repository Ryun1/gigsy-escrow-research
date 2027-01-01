#!/bin/bash
# check.sh NAME 'PROGRAM' OUT: turns a printed program into found/OUT.src, prices and tests it
cd "$(dirname "$0")/../../../../.." || exit 1; F=candidates/c3/x-f4d10f/arch/synth-pay/found/$3.src; echo "$2" > "$F"; lab/c3/moves.sh "$1" "$F" --check | tail -1
