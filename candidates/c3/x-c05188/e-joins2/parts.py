"""parts.py: bits and run (award, refund) of the fixed parts, for joins.cpp; and turns joins.cpp's lines into programs (prog_of)."""
import sys, re; C="/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/"; sys.dont_write_bytecode=True
sys.path[:0]=[C+"e-one",C+"fractions"]
import shapes as S, price as P, uplc
from pathlib import Path
H=Path(__file__).resolve().parent; ctx=P.scored("escrow"); STEP=100*.0577+16000*.0000721
def runs(s):
    r=[P.price(s,[c]) for c in ctx]; return [x and x[1] for x in r]
def two(a,b): return S.prog(f"(case fs (\\ w ex {a}) {b})")
def cost(x,aw=True,rf=True):
    z=runs(two("unit","unit")); q=f"[(\\ _ unit) {x}]"; r=runs(two(q if aw else "unit",q if rf else "unit"))
    return [None if r[i] is None else r[i]-z[i]-2*STEP for i in (0,1)]
def real(x,names="ins tx cr red tag fs more own opt cre dl nil bnd closed _ g w ex W O m t kt x a b".split()):
    n=names; return P.real(uplc.conv(uplc.read(uplc.tokens(x)),list(n)))
if __name__=="__main__":
    print("step",STEP)
    for n,x in dict(SIG=S.SIG,START=S.START,STARTDATA=f"(case [#unConstrData bnd] {S.N})",CRED=S.CRED,KEY=S.KEY(),tag="tag",O="O").items():
        aw,rf=n not in("START","STARTDATA"),n not in("CRED","KEY"); r=cost(x,aw,rf); print(n,"bits",real(x),"run",[None if v is None else round(v,3) for v,k in zip(r,(aw,rf)) if k])
    for n in ("d6b",): print(n,runs(S.S[n]),P.price(S.S[n],ctx))
    b=S.prog("unit"); print("unit alone",runs(b),P.price(b,ctx))
