#!/bin/bash
# all safety checks on one candidate
cd /Users/xxxx/auto-research/gigsy-escrow-research; F=$1
python3 lab/cost.py $F
python3 candidates/lead-b/samekey.py $F; python3 candidates/lead-b/datumwinner.py $F; python3 lab/marker.py $F
python3 lab/redeem.py $F; python3 lab/grid.py $F; python3 lab/ledger.py $F 4000; python3 lab/fuzz.py $F 20000 77
date -u
