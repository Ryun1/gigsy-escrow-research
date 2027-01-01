"""attack.py FILE.hex..: each program against the organiser's on shapes the judge doesn't make, and the budget on long lists"""
import sys, random, json
from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine; from tx import *
ref_=engine.Program(str(R/"candidates/c3/swap/ours.hex")); ps=[(f,engine.Program(f)) for f in sys.argv[1:]]
rnd=random.Random(5); pol=[b"",bytes([1])*28,bytes([2])*28,bytes([3])*28]; names=[b"",b"token",b"\0",b"x"*32]
creds=[key(1),key(2),scr(OWN),scr(9)]; stakes=list(STAKES.values()); addrs=[C(0,c,s) for c in creds for s in stakes]
def val():
    return value(rnd.choice([1,5,10**6]),tuple({(p,n):(p,n,rnd.choice([1,4,5,6,2**63,2**90])) for p,n in [(rnd.choice(pol[1:]),rnd.choice(names)) for _ in range(rnd.randrange(5))]}.values()))
reds=[I(0),I(-5),B(b""),L(),M(),C(0),C(1,C(0,I(1))),L(I(1),L()),C(200,I(1))]
def ctx(info,red,datum,outs,nred,rd=None):
    own=ref(1); rm=[(info,red)]+[(C(1,ref(9+i)),red) for i in range(nred-1)]
    if rnd.random()<.5: rm=rm[::-1]
    inp=L(C(0,own,C(0,C(0,scr(OWN),NONE),value(2),C(2,datum),NONE)))
    tx=C(0,inp,L(),L(*outs),I(2),M(),L(),M(),C(0,C(0,C(0),C(1)),C(0,C(2),C(1))),L(),M(*rm),M(),B(b"\1"*32),M(),L(),NONE,NONE)
    return C(0,tx,red,info)
def case():
    mk=rnd.choice(addrs); near=[mk]*3+[C(0,mk.v[1][0],rnd.choice(stakes)),rnd.choice(addrs)]
    p,n=rnd.choice(pol),rnd.choice(names); am=rnd.choice([0,-1,-2**70,1,4,5,6,2**63,2**90,2**130]); d=C(0,mk,B(p),B(n),I(am))
    outs=[]
    for _ in range(rnd.randrange(6)):
        a=rnd.choice(near); v=val()
        if rnd.random()<.6 and p: v=value(3,((p,n,max(1,rnd.choice([am-1,am,am+1])) if am<2**100 else 7),))
        outs.append(C(0,a,v,rnd.choice([UNIT0,HASHED,C(2,d),C(2,I(1))]),rnd.choice([NONE,C(0,B(b"\5"*28))])))
    red=rnd.choice(reds); opt=C(0,d) if rnd.random()<.95 else NONE
    k=rnd.random(); cr=scr(OWN)
    info=C(1,ref(1),opt) if k<.85 else rnd.choice([C(0,B(b"\x5c"*28)),C(2,cr),C(3,I(0),C(rnd.randrange(11),cr,rnd.choice([d,opt,I(1)]))),C(4,C(rnd.randrange(2),cr)),C(5,I(0),C(0,I(1),addrs[0],C(6)))])
    return ctx(info,red,d,outs,rnd.choice([1]*5+[2,3])),am
N=12000; bad={f:0 for f,_ in ps}; yes=low=0
for i in range(N):
    c,am=case(); w=engine.run(ref_.f,c) is not None; yes+=w; low+=w and am<=0
    for f,p in ps:
        g=engine.run(p.f,c) is not None
        if g!=w:
            bad[f]+=1
            if bad[f]<3: print("DIFFERS",f,"reference",w,"ours",g,am)
print(N,"cases,",yes,"accepted by the reference,",low,"of them with amount 0 or less; wrong:",bad)
# budget: many outputs to the maker that are too small, the right one last
mk=addrs[1]; P=bytes([1])*28; d=C(0,mk,B(P),B(b"token"),I(50))
def big(k): return value(9,tuple((bytes([7])*28,b"n%03d"%i,1) for i in range(k)))
for nm,outs in (("200 small payments, then the right one",[C(0,mk,value(3,((P,b"token",49),)),UNIT0,NONE)]*200+[C(0,mk,value(3,((P,b"token",50),)),UNIT0,NONE)]),
 ("8 outputs to the maker with 200 tokens each, then the right one",[C(0,mk,big(200),UNIT0,NONE)]*8+[C(0,mk,value(3,((P,b"token",50),)),UNIT0,NONE)]),
 ("300 outputs to others, then the right one",[C(0,addrs[7],value(3),UNIT0,NONE)]*300+[C(0,mk,value(3,((P,b"token",50),)),UNIT0,NONE)])):
    c=ctx(C(1,ref(1),C(0,d)),I(0),d,outs,1)
    for f,p in [("reference",ref_)]+ps:
        r=engine.run(p.f,c); print(nm,"|",Path(f).name,"|","fails" if r is None else "mem %d cpu %d"%engine.units(r))
