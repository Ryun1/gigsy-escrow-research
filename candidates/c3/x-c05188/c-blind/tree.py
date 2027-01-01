"""tree.py FILE.src [min]  every subtree: bits, steps run in it (first scored tx), and its share of the price"""
import sys
from prof import *
import uplc
f=sys.argv[1]; mn=float(sys.argv[2]) if len(sys.argv)>2 else 150
t=uplc.parse("\n".join(l for l in open(f) if l[0]!="#"))
cnt={}
src=open(uplc.__file__).read().replace('tick(k)\n            if k == "var"','tick(k); CNT[id(t)]=CNT.get(id(t),0)+1\n            if k == "var"')
ns={"__name__":"u","__file__":uplc.__file__,"CNT":cnt}; exec(compile(src,"u","exec"),ns)
ns["evaluate"](t,C[0])
def kids(t):
    k=t[0]
    if k in("lam","force","delay"): return [t[1]]
    if k=="app": return [t[1],t[2]]
    if k=="case": return [t[1],*t[2]]
    if k=="constr": return t[2]
    return []
def tot(t): return cnt.get(id(t),0)+sum(map(tot,kids(t)))
def show(t,env=(),d=0):
    b=uplc.bits(t,0); s=tot(t); p=b*5.5+s*6.92
    if p<mn: return
    k=t[0]; lab=k+(" "+t[2] if k=="lam" else " "+str(t[1]) if k in("builtin",) else " "+t[2] if k=="var" else "")
    print(f"{'  '*d}{lab}  {b}b {s}s = {p:.0f}")
    for x in kids(t): show(x,env,d+1)
show(t)
