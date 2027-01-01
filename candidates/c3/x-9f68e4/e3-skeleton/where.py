"""where.py FILE.src: the bits before the constant and after it, by part of the program text, so it shows what could change sides"""
import sys, price, uplc
from pathlib import Path
t=uplc.parse(Path(sys.argv[1]).read_text()); import prof
def has(t):
    return t[0]=="con" and t[1]=="data" or any(has(x) for x in t[1:] if isinstance(x,tuple) and x and isinstance(x[0],str)) or any(has(x) for x in (t[2] if len(t)>2 and isinstance(t[2],list) else []) )
def size(t): return uplc.bits(t,0)
at=[24]
def go(t,names):
    if not has(t): return
    k=t[0]
    if k=="con": print(f"-- the constant, reached at bit {at[0]} = {at[0]%8} mod 8, padding {8-at[0]%8}"); return
    kids=[t[1]] if k in("lam","force","delay") else [t[1],t[2]] if k=="app" else [t[1],*t[2]]
    head=4; at[0]+=head; before=[];after=[]; hit=False
    for i,x in enumerate(kids):
        if k=="case" and i>0:
            if hit: pass
            else: at[0]+=1
        if has(x): hit=True; pre=list(before); go(x,names)
        elif not hit: s=size(x); at[0]+=s; before.append((s,prof.named(x)[:70] if x[0]!="var" else "a name"))
        else: after.append((size(x),"a name" if x[0]=="var" else "part"))
    tail=(1 if k=="case" else 0)+sum(1 for i in range(len(after)) if k=="case")
    if before or after: print(f"{k:5} before {[b[0] for b in before]} after {[a[0] for a in after]}{' and '+str(tail)+' closing' if tail else ''} | mod 8: {[b[0]%8 for b in before]} {[a[0]%8 for a in after]}")
go(t,[])
