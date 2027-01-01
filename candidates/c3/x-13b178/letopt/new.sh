#!/bin/bash
# screen the programs written since the last collection, then share the escrow ones with up to 4 names
W=../../../../lab/c3/work/escrow.cases
tool/bin/l5 $W tmp/new4.tok --screen 10424 lib/escrow-new2.tsv && ../../../../.venv/bin/python totok.py lib/escrow-new2.tsv && tool/bin/l5 $W lib/escrow-new2.tok --from 2 --only-full --k 4 --slack 40 --show 1 --dumpn 5 --top 200 --live 10080.3 --dump out/new5.tsv
