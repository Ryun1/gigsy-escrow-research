#!/bin/bash
# every Python differential test on the listed files, four processes at a time; run from the repo root
P=.venv/bin/python; O=candidates/r2-super/final-checks.txt; : > $O
for F in "$@"; do for t in "candidates/lead-b/samekey.py $F" "candidates/lead-b/datumwinner.py $F" "lab/marker.py $F" "lab/ledger.py $F 8000 17" "lab/redeem.py $F" "lab/grid.py $F" "lab/fuzz.py $F 20000 17"; do echo "$t"; done; done |
 xargs -P4 -I{} sh -c "r=\$($P {} 2>&1 | tail -1); echo \"{} => \$r\" >> $O"
echo DONE >> $O
