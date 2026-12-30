"""lay.py FILE..: every order and grouping of the outer definitions of a program, by exact price"""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
import cost
def show_(t): return show(t)
def fv(t,b=frozenset()):
    k=t[0]
    if k=="v": return set() if t[1] in b else {t[1]}
    if k=="l": return fv(t[2],b|{t[1]})
    if k=="a": return fv(t[1],b)|fv(t[2],b)
    if k in("f","z"): return fv(t[1],b)
    if k in("c",): return fv(t[1],b).union(*[fv(x,b) for x in t[2]])
    if k=="s": return set().union(*[fv(x,b) for x in t[2]])
    return set()
def peel(t):
    D=[]
    while t[0]=="a":
        args=[]; f=t
        while f[0]=="a": args.append(f[2]); f=f[1]
        args.reverse(); names=[]
        while f[0]=="l" and len(names)<len(args): names.append(f[1]); f=f[2]
        if len(names)<len(args): break
        D+=list(zip(names,args)); t=f
    return D,t
for p in sys.argv[1:]:
    t=named(cost.load(p)); D,body=peel(t); d=dict(D); N=[n for n,_ in D]; dep={n:fv(d[n])&set(N) for n in N}; rt=runtime(comp(t)); print(p,bitsof(t),round(rt,1),round(award(bitsof(t),rt),1),"defs",len(N)); print(show(t)); R=[]
    for q in itertools.permutations(N):
        if any(q.index(x)>q.index(n) for n in N for x in dep[n]): continue
        for cuts in itertools.product((0,1),repeat=len(N)-1):
            gs=[[q[0]]]; good=True
            for n,c in zip(q[1:],cuts):
                if c:
                    if dep[n]&set(gs[-1]): good=False; break
                    gs[-1].append(n)
                else: gs.append([n])
            if not good: continue
            for rev in itertools.product((0,1),repeat=1):
                b=body
                for g in reversed(gs):
                    for n in reversed(g): b=("l",n,b)
                    for n in g: b=("a",b,d[n])
                R.append((bitsof(b),q,cuts,b))
    R.sort(key=lambda r:r[0]); b=R[0][3]; rt=runtime(comp(b)); print("best",R[0][:3],round(rt,1),round(award(R[0][0],rt),1),"of",len(R))
    open(p.replace('n2-cleanroom','lead-b').replace('.src','.lay.src'),'w').write(show(b)+"\n")
