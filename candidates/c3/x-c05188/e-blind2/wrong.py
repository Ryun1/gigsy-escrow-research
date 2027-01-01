"""which of the 17,418 transactions a program gets wrong, in the slow python machine: wrong.py FILE.src [how many to show]"""
import sys
R="/Users/xxxx/auto-research/gigsy-escrow-research/"; sys.path[:0]=[R+"lab/r2",R+"lab"]; sys.setrecursionlimit(100000)
import engine, uplc
from engine import *
D=type(engine.uncbor(bytes.fromhex("00")))
ls=open(R+"lab/c3/work/escrow.cases").read().split("\n"); n,g=map(int,ls[0].split()[:2]); N=[]
def mk(k,v): return D(k,v)
for l in ls[1:1+n]:
    w=l.split(" "); k=w[0]
    if k=="B": N.append(mk("B",bytes.fromhex(w[1])))
    elif k=="I": N.append(mk("I",int(w[1])))
    elif k=="C": N.append(mk("C",(int(w[1]),[N[int(a)] for a in w[2:] if a])))
    elif k=="L": N.append(mk("L",[N[int(a)] for a in w[1:] if a]))
    else: a=[N[int(a)] for a in w[1:] if a]; N.append(mk("M",list(zip(a[::2],a[1::2]))))
def show(x):
    k,v=x.k,x.v
    if k=="B": return v.hex()[:6]
    if k=="I": return str(v)
    if k=="L": return "["+" ".join(show(a) for a in v)+"]"
    if k=="M": return "{"+" ".join(show(a)+":"+show(b) for a,b in v)+"}"
    return f"C{v[0]}("+" ".join(show(a) for a in v[1])+")"
f=engine.comp(uplc.parse(open(sys.argv[1]).read())); m=0; most=int(sys.argv[2]) if len(sys.argv)>2 else 3
for i,l in enumerate(ls[1+n:1+n+g]):
    w=[int(a) for a in l.split()]; ok=True
    for c in w[1:]:
        try: ok=ok and engine.run(f,N[c]) is not None
        except engine.Over: ok="over"; break
    if ok!=bool(w[0]):
        m+=1
        if m<=most: print(i,"should",bool(w[0]),"does",ok,"\n  ","\n   ".join(show(N[c]) for c in w[1:]))
print(m,"wrong of",g)
