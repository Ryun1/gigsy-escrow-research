#!/bin/bash
# price each file (balances trailing parens first), and count wrong answers
cd /Users/xxxx/auto-research/gigsy-escrow-research
for f in "$@"; do F=candidates/c3/counter/w-0d26ba/$f; python3 - $F <<'P'
import sys,re
p=sys.argv[1]; s=open(p).read(); t=re.sub(r";[^\n]*","",s); d=sum(t.count(c) for c in "([")-sum(t.count(c) for c in ")]")
s=s.rstrip()
if d>0: s+=")"*d
while d<0 and s.endswith(")"): s=s[:-1]; d+=1
open(p,"w").write(s+"\n")
P
.venv/bin/python lab/r2/tohex.py $F >/dev/null && .venv/bin/python lab/c3/c3.py price lab/c3/work/counter.json ${F%.src}.hex | tail -1; lab/c3/moves.sh counter $F --check 2>&1 | tail -1; done
