#!/bin/sh
cd /Users/xxxx/auto-research/gigsy-escrow-research; for f in "$@"; do echo "$f: $(lab/c3/moves.sh escrow $PWD/candidates/c3/x-9f68e4/e1-blind/$f --check 2>&1|tail -3)"; done
