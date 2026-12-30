#!/bin/sh
# all.sh VARIANT FILE: every adapted Round 1 test, at most 4 at once. Run from the repo root.
K="python3 candidates/r2fix-a/check.py $1"; F=$2
$K price $F
($K redeem $F) & ($K grid $F) & ($K creds $F; $K tokens $F; $K samekey $F; $K marker $F; $K datumwinner $F) & ($K fuzz $F 8000 3; $K ledger $F 8000 4) & wait
