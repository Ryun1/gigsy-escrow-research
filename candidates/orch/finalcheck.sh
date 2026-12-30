#!/bin/sh
# finalcheck.sh FILE: every safety test plus the official judge, side by side. Run from the repo root.
F=$1
(python3 lab/redeem.py $F) & (python3 lab/grid.py $F) &
(python3 lab/marker.py $F; python3 candidates/lead-b/samekey.py $F; python3 candidates/lead-b/datumwinner.py $F; python3 lab/ledger.py $F 4000 11; python3 candidates/r2-value/tokens.py $F 2>&1 | tail -1) &
(bin/measure --src $F --session orch | python3 -c "import json,sys; r=json.load(sys.stdin); print(r['config'],r['status'],r['metrics'],r['notes'])") &
wait
