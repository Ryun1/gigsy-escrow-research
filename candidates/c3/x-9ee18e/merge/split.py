#!/usr/bin/env python3
"""split.py   writes award.cases and refund.cases: the escrow's cases, where the right answer is 'ours says yes and every use is that path' and the one scored transaction is that path's"""
from pathlib import Path
H=Path(__file__).resolve().parent; L=(H.parents[3]/"lab/c3/work/escrow.cases").read_text().splitlines()
o,g,n=map(int,L[0].split()); O=L[1:1+o]; G=[l.split() for l in L[1+o:]]; assert len(G)==g
def tag(i): c=O[int(i)].split(); return O[int(c[3])].split()[:2]          # ctx = C 0 tx redeemer info
for name,t in (("award","0"),("refund","1")):
    R=[[str(int(x[0]=="1" and all(tag(i)==["C",t] for i in x[1:]))),*x[1:]] for x in G]
    s=[r for r in R[:n] if r[0]=="1"]; assert len(s)==1; rest=[r for i,r in enumerate(R) if r is not s[0]]
    (H/f"{name}.cases").write_text("\n".join([f"{o} {g} 1",*O,*[" ".join(r) for r in s+rest]])+"\n"); print(name,sum(r[0]=="1" for r in R),"right of",g)
