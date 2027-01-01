#!/bin/sh
# m.sh NAME FILE..: m.py with full paths, without the reference's line
D=/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-f4d10f/inversion; n=$1; shift
for f in "$@"; do /Users/xxxx/auto-research/gigsy-escrow-research/.venv/bin/python $D/m.py $n $D/$f; done | grep -v ^reference
