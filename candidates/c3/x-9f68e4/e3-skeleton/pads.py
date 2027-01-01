"""pads.py FILE.src: every combination of swaps that keep the meaning and the run cost (the two sides of an #equalsData), with bits, padding and price"""
import sys, itertools, price, uplc
from pathlib import Path
src=Path(sys.argv[1]).read_text(); t=uplc.parse(src)
def spots(t,path=()):
    if t[0]=="app" and t[1][0]=="app" and t[1][1]==("builtin","equalsData"): yield path
    kids=[(1,)] if t[0] in("lam","force","delay") else [(1,),(2,)] if t[0]=="app" else [(1,)]+[(2,i) for i in range(len(t[2]))] if t[0]=="case" else [(2,i) for i in range(len(t[2]))] if t[0]=="constr" else []
    for k in kids:
        x=t
        for i in k: x=x[i]
        yield from spots(x,path+k)
def get(t,p):
    for i in p: t=t[i]
    return t
def put(t,p,v):
    if not p: return v
    l=list(t); l[p[0]]=put(l[p[0]],p[1:],v); return tuple(l) if isinstance(t,tuple) else l
sp=sorted(spots(t),key=len,reverse=True); print(len(sp),"comparisons with two sides,",uplc.bits(t),"bits as given"); out=set()
for n in range(len(sp)+1):
    for c in itertools.combinations(sp,n):
        u=t
        for p in c: x=get(u,p); u=put(u,p,("app",("app",x[1][1],x[2]),x[1][2]))
        out.add((uplc.bits(u),44*uplc.size(u),len(c)))
for x in sorted(out): print("bits",x[0],"bytes cost",x[1],"swaps",x[2])
