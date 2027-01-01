#!/bin/bash
# chk.sh CONTRACT FILE.src..: moves.sh --check on each
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; c=$1; shift
for f in "$@"; do echo "$(basename $f): $(nice -n 10 lab/c3/moves.sh $c $f --check 2>&1 | tail -1 | cut -c1-300)"; done
