"""why.py FILE..: the kit transactions a program gets wrong, sorted by what is odd about them"""
import gc, pickle, sys
from collections import Counter
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(20000)
import engine
gc.disable(); G=pickle.loads((R/"candidates/x0/fast/kitcases.pkl").read_bytes())
def look(c):
    tx,red,pur=c.v[1][:3]; o=[]
    if pur.v[0]!=1: o.append(f"purpose {pur.v[0]}")
    rng=tx.v[1][7]; b=rng.v[1][0].v[1][0]; s=b.v[1][0].v if b.v[1] else None
    if s is None: o.append("no start")
    if red.v[0]!=1: o.append(f"redeemer tag {red.v[0]}")
    if red.v[1]: o.append("redeemer has fields")
    if pur.v[0]==1 and pur.v[1][1].v[1]:
        d=pur.v[1][1].v[1][0]
        if d.k!="C": o.append("datum "+d.k)
        else:
            f=d.v[1]
            if d.v[0]: o.append("datum tag")
            if len(f)>2: o.append("extra datum field")
            if len(f)>1 and f[1].k=="I" and f[1].v<0: o.append("negative deadline")
            if len(f)>1 and f[1].k=="I" and s is not None and f[1].v==s: o.append("start = deadline")
            if len(f)<2: o.append("no deadline")
    return ", ".join(o) or "nothing odd"
for f in sys.argv[1:]:
    p=engine.Program(f); C=Counter()
    for want,runs in G:
        y=p.answer(runs)==1
        if y!=bool(want): C[("lets out: " if y else "refuses: ")+" | ".join(sorted({look(c) for c in runs}))]+=1
    print(f); [print("  ",n,k) for k,n in C.most_common(25)]
