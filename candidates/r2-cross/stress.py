"""stress.py F.hex..: hand-made transactions: certificate, vote and proposal purposes, strange tags, long lists; answers and cost against the reference."""
import sys,itertools; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine,gen; from tx import *
cfg=gen.load_config("round2"); ref=gen.reference(cfg); ps=[(f,engine.Program(f)) for f in sys.argv[1:]]
engine.LIMIT[0]=10**8*engine.MEM
def run(p,c):
    try: r=p.run(c); return r
    except Exception as e: return type(e).__name__
print([x for x in dir(engine.Program) if x[0]!="_"])
def ans(p,runs): return p.answer(runs)
P=h28(1); W=addr("builder"); DAT=C(0,P,I(DEADLINE)); own=ref_=None
from tx import ref as rf
bad=n=0; yes=0
def test(name,runs):
    global bad,n,yes
    n+=1; w=ref.answer(runs)==1; yes+=w
    for f,p in ps:
        g=p.answer(runs)
        if (g==1)!=w: bad+=1; print("DIFF",name,f,w,g)
def ctx(t,red,info): return C(0,t,red,info)
def fields(ins,outs,lo,sig,reds): return C(0,L(*ins),L(),L(*outs),I(1),M(),L(),M(),rng(lo,None),L(*sig),M(*reds),M(),B(b"\1"*32),M(),L(),NONE,NONE)
SH=h28(OWN); SC=scr(OWN)
certs=[C(k,*f) for k in range(11) for f in ([SC],[SC,NONE],[SC,C(0,I(2))],[SC,C(0,P)],[SC,C(0,P),I(5)],[P,I(5)],[C(0,P,I(5))],[C(0,P,I(5)),C(0,P,I(5))],[SC,I(5)],[C(0,P),I(5)])]
infos=[C(3,I(0),c) for c in certs]+[C(3,c,c) for c in certs]+[C(4,C(k,SC)) for k in range(3)]+[C(5,I(0),C(0,I(1),SC,C(k,NONE,C(0,P,I(1))))) for k in range(7)]+[C(2,SC),C(0,SH),C(0,B(b""))]
infos+=[C(k,rf(5),C(j,DAT)) for k in range(7) for j in range(3)]+[C(1,rf(5)),C(1,rf(5),NONE)]
mine=C(0,rf(5),C(0,C(0,SC,NONE),value(100*ADA),C(2,DAT),NONE)); pay=out("builder",100*ADA)
big=[0,1,2,3,6,7,127,128,255,2**31,2**32,2**63-1,2**63,2**64-1]
reds=[C(k,*f) for k in big for f in ([],[W],[W,W],[W,I(0)],[C(1)],[W,C(1)],[L()],[W,L()],[DAT],[mine],[pay])]+[I(0),I(1),L(),L(W),M(),M((I(0),W)),B(b""),DAT,W,mine,pay,rng(1,None)]
for info,red,lo,sig in itertools.product(infos,reds,(None,DEADLINE,DEADLINE+1),((P,),(SH,),(P,SH))):
    own=info.v[1][0]; pur=C(info.v[0],own)
    test("purpose",[ctx(fields([mine],[pay],lo,sig,[(pur,red)]),red,info)])
print(n,"purpose and redeemer cases,",yes,"allowed,",bad,"differences"); n=yes=0
# datums a poster could store: any tag, extra or missing fields, wrong types
fs=[P,I(DEADLINE),I(-1),I(0),I(-2**70),I(2**70),B(b""),L(),L(P),M(),C(0,P),C(0,P,I(5)),C(1),W]
dats=[C(k,*f) for k in (0,1,2,7,200) for m in range(4) for f in itertools.product(fs[:8] if m==3 else fs,repeat=m)]+fs
for d in dats:
    i=C(0,rf(5),C(0,C(0,SC,NONE),value(100*ADA),C(2,d),NONE)); info=C(1,rf(5),C(0,d))
    for red,lo in ((C(0,W),None),(C(1),DEADLINE+1),(C(1),-1),(C(0),DEADLINE+1),(C(2),2**71)):
        test("datum",[ctx(fields([i],[pay],lo,(P,),[(C(1,rf(5)),red)]),red,info)])
print(n,"datum cases,",yes,"allowed,",bad,"differences")
# cost of each extra signer, input, output, redeemer: ours must never outgrow the reference
def cost(p,c):
    s=engine.score(p,[[c]]); return (s["mem"],s["cpu"]) if s else None
info=C(1,rf(5),C(0,DAT)); A=C(0,W)
def inp(k): return C(0,C(0,B(k.to_bytes(32,"big")),I(0)),out("poster",ADA))
big_v=tuple((bytes([k])*28,b"x"*30,1) for k in range(1,40))
def case(ns=0,ni=0,no=0,nr=0,v=()):
    m=C(0,rf(5),C(0,C(0,SC,NONE),value(100*ADA,v),C(2,DAT),NONE)); y=out("builder",100*ADA,v)
    red=C(1) if nr else A
    return ctx(fields([inp(k) for k in range(ni)]+[m],[out("builder",ADA+k,v) for k in range(no)]+[y],DEADLINE+1,[B(k.to_bytes(28,"big")) for k in range(ns)]+[P],[(C(1,rf(5)),red)]+[(C(1,inp(k).v[1][0]),red) for k in range(nr)]),red,info)
for nm,k in (("base",{}),("100 signers",dict(ns=100)),("100 inputs",dict(ni=100)),("100 outputs",dict(no=100)),("100 outputs, 39 tokens",dict(no=100,v=big_v)),("refund, 50 redeemers",dict(nr=50))):
    print(nm,"reference",cost(ref,case(**k)),*[cost(p,case(**k)) for _,p in ps])
