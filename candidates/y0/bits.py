import sys; from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0]=[str(R/"lab")]; sys.setrecursionlimit(100000)
import uplc
t=uplc.parse(Path(sys.argv[1]).read_text()); lim=int(sys.argv[2]) if len(sys.argv)>2 else 40
from collections import Counter
c=Counter(); n=Counter()
def show(t,env=()):
    k=t[0]
    if k=="var": return env[len(env)-1-t[1]]
    if k=="lam": 
        ns=[];
        while t[0]=="lam": ns.append(t[2]); env=env+(t[2],); t=t[1]
        return "(\\ "+" ".join(ns)+" "+show(t,env)+")"
    if k=="app": return f"[{show(t[1],env)} {show(t[2],env)}]"
    if k=="force": return show(t[1],env)
    if k=="builtin": return "#"+t[1]
    if k=="case": return "(case "+" ".join(show(b,env) for b in [t[1],*t[2]])+")"
    return "error" if k=="error" else str(t[2])
def walk(t,env=(),d=0):
    k=t[0]; b=uplc.bits(t,24)-24
    n[k]+=1
    kids={"lam":[1],"force":[1],"app":[1,2]}.get(k)
    ks=[t[i] for i in kids] if kids else ([t[1],*t[2]] if k=="case" else [])
    if b>=lim: print(f"{'  '*d}{b:5d} {k:4s} {show(t,env)[:110]}")
    e=env+(t[2],) if k=="lam" else env
    for x in ks: walk(x,e,d+1)
walk(t); print(n)
