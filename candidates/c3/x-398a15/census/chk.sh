#!/bin/bash
# chk.sh NAME FILE..: price, bits, wrong answers of each
cd /Users/xxxx/auto-research/gigsy-escrow-research; n=$1; shift
for f in "$@"; do printf '%s: ' "$(basename $f)"; lab/c3/moves.sh $n candidates/c3/x-398a15/census/$f --check 2>&1 | tail -1; done
