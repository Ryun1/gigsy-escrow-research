#!/bin/bash
# base.sh NAME FILE SECS: what lab/c3/moves.sh alone reaches from the same start (the comparison for mend)
cd "$(dirname "$0")/../../../.." || exit 1
lab/c3/moves.sh "$1" "$2" "$3" > "candidates/c3/x-9f68e4/r1-superopt/base/$1-$(basename "$2" .src).log" 2>&1
