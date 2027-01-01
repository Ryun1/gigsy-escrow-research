#!/bin/bash
# one.sh award|refund FILE.src..   price of a one-path program on its own scored transaction, bits, wrong answers against that path's cases
R=/Users/xxxx/auto-research/gigsy-escrow-research; H=$R/candidates/c3/x-9ee18e/merge; T=$R/candidates/c3/tools-b87ff1; p=$1; shift; mkdir -p $H/out
for f in "$@"; do d=$H/out/$$; $R/.venv/bin/python - "$f" $d.src <<'P'
import sys,re
s=re.sub(r";[^\n]*","",open(sys.argv[1]).read()); open(sys.argv[2],"w").write(s)
P
$R/.venv/bin/python $R/lab/c3/cases.py tok $d.src >/dev/null && echo "$p $(basename $f) $($T/bin/size $H/$p.cases $d.tok --check | tail -1 | cut -c12-)"; done
