#!/bin/bash
# ck.sh FILE..: price and wrong answers
cd /Users/xxxx/auto-research/gigsy-escrow-research; for f in "$@"; do echo "$(basename $f) $(lab/c3/moves.sh two-of-three candidates/c3/x-9f68e4/t1-class/$f --check | tail -1)"; done
