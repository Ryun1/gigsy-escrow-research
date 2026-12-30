"""repeated closed contexts with one hole: what would a new one-argument helper save (bits)?"""
import sys
sys.path[:0]=['lab']
import uplc as U
from collections import Counter
from pathlib import Path
t=U.parse(Path(sys.argv[1]).read_text())
def named(t,env):
    k=t[0]
    if k=="var": return ("v",env[-1-t[1]])
    if k=="lam": n=t[2]+"'"+str(len(env)); return ("lam",named(t[1],env+[n]),n)
    if k in("force","delay"): return (k,named(t[1],env))
    if k=="app": return (k,named(t[1],env),named(t[2],env))
    if k=="case": return (k,)+tuple(named(x,env) for x in [t[1],*t[2]])
    return tuple(t[:3])
G=set()
def fv(t,b=()):
    if t[0]=="v": return set() if t[1] in b else {t[1]}
    if t[0]=="lam": return fv(t[1],b+(t[2],))
    r=set()
    for x in t[1:]:
        if isinstance(x,tuple) and x and x[0] in("v","lam","force","delay","app","case","con","builtin","error"): r|=fv(x,b)
    return r
def bits(t):
    k=t[0]
    if k=="v": return 12
    if k=="hole": return 0
    if k=="lam": return 4+bits(t[1])
    if k in("force","delay"): return 4+bits(t[1])
    if k=="app": return 4+bits(t[1])+bits(t[2])
    if k=="case": return 5+bits(t[1])+sum(1+bits(x) for x in t[2:])
    if k=="builtin": return 11
    if k=="error": return 4
    return {"int":18,"unit":10,"bool":11,"data":90,"bytes":27}[t[1]]
def canon(t,m=()):
    if t[0]=="v": return ("v",m.index(t[1])) if t[1] in m else t
    if t[0]=="lam": return ("lam",canon(t[1],(t[2],)+m))
    if t[0] in("force","delay","app","case"): return (t[0],)+tuple(canon(x,m) for x in t[1:])
    return t
def ctxs(t):
    yield ("hole",)
    if t[0]=="lam":
        for c in ctxs(t[1]): yield ("lam",c,t[2])
    elif t[0] in("force","delay","app","case"):
        for i in range(1,len(t)):
            for c in ctxs(t[i]): yield t[:i]+(c,)+t[i+1:]
root=named(t,[]); C=Counter(); B={}
def subs(t):
    yield t
    if t[0]=="lam": yield from subs(t[1])
    elif t[0] in("force","delay","app","case"):
        for x in t[1:]: yield from subs(x)
top={n for n in fv(("app",)+()) }
for s in subs(root):
    if bits(s)>300: continue
    for c in ctxs(s):
        f=fv(c)
        if any(x[0] not in "PCSDKNF" for x in f): continue
        k=canon(c); C[k]+=1; B[k]=bits(c)
r=[]
for k,n in C.items():
    if n>1:
        b=B[k]; r.append((n*(b-16)-(b+24),n,b,k))
r.sort(key=lambda x:-x[0])
for x in r[:12]: print(x)
