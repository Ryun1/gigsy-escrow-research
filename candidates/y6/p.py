"""p.py F..: real bits without padding, pad before each data constant, spare at the end"""
import sys; from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0]=[str(R/"lab")]; sys.setrecursionlimit(100000)
import uplc
pads=[]
o=uplc.varint
def rb(t,at=24):
    k=t[0]
    if k=="con" and t[1] in("data","bytes"):
        a=at+10; e=uplc.bits(t,at); pads.append((a//8+1)*8-a); return e
    if k in("lam","force","delay"): return rb(t[1],at+4)
    if k=="app": return rb(t[2],rb(t[1],at+4))
    if k in("case","constr"):
        at=rb(t[1],at+4) if k=="case" else at+4+o(t[1])
        for b in t[2]: at=rb(b,at+1)
        return at+1
    return uplc.bits(t,at)
for f in sys.argv[1:]:
    pads.clear(); t=uplc.parse(Path(f).read_text()); n=rb(t); sp=8-n%8
    print(f, "total",n,"real",n-sum(pads),"pads",pads,"spare",sp,"waste",sum(pads)+sp,"bytes",uplc.size(t))
