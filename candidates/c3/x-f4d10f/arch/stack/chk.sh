#!/bin/bash
# chk.sh NAME FILE..: price, bits, wrong answers
R=/Users/xxxx/auto-research/gigsy-escrow-research; n=$1; shift
for f in "$@"; do [[ $f = /* ]] || f=$PWD/$f; echo "$(basename $f) $($R/lab/c3/moves.sh $n $f --check 2>&1 | tail -1)"; done
