"""One pricing per spelling with the first empty string's padding set to its minimum of 1 bit (a lower bound on every let order)."""
import sys,itertools; sys.path[:0]=['candidates/ram-find','candidates/auto','lab']
import hs, math; from core import *
def low(vs):
    o=dict(zip(hs.OPT,vs)); r=hs.spell(o)
    if r is None: return None
    b0,D,dep=r; N=[]
    while len(N)<len(D): N+=[n for n in D if n not in N and all(d in N for d in dep[n])]
    b=b0
    for n in reversed(N): b=f"[(\\ {n} {b}) {D[n]}]"
    t=named(uplc.parse(b)); rt=runtime(comp(t))
    if rt is None: return ("FAIL",o)
    pads=[]; f=uplc.bits
    def g(x,at=24):
        if x[0]=='con' and x[1]=='bytes': pads.append(8-((at+10)%8))
        return f(x,at)
    uplc.bits=g
    try: n=uplc.bits(uplc.parse(b))
    finally: uplc.bits=f
    n=n-pads[0]+1; n-= pads[1]-6 if len(pads)>1 else 0
    return (award(n,rt),n,round(rt,1),{k:v for k,v in o.items() if v!=hs.OPT[k][0]})
R=[r for r in map(low,itertools.product(*hs.OPT.values())) if r]; F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:r[:2])
print(len(R),len(F),F[:1]); [print(*r) for r in R[:12]]; print("fewest bits"); [print(*r[1:]) for r in sorted(R,key=lambda r:(r[1],r[2]))[:8]]; print("fastest"); [print(*r[1:]) for r in sorted(R,key=lambda r:r[2])[:4]]
