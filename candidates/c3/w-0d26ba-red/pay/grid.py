"""grid.py: whole products rather than random picks, then the budget. Writes grid.txt for scalus.mjs."""
import sys; sys.argv=["x"]
from attack import *
W=open(HERE/"grid.txt","w"); PR={n:(Program(T/n/"ours.hex"),Program(T/n/SRC[n])) for n in SRC}; tot={}; 
def go(n,c,group,keep=True):
    a,b=ans(PR[n][0],c),ans(PR[n][1],c); t=tot.setdefault((n,group),[0,0,0]); t[0]+=1; t[1]+=a[0]==1; t[2]+=a[0]!=b[0]
    if a[0]!=b[0]: print("DIFFERENT",n,group,a,b)
    if keep: W.write(f"{n} {a[0]} {cbor(c).hex()}\n")
    return a,b
me=ref(100); tok=(P1,b"token",50)
def base(n,mk=ME[0],pol=P1,name=b"token",amt=50):
    if n=="shop": return C(0,mk,I(2*10**6)),out(mk,val(2*10**6))
    if n=="swap": return C(0,mk,B(pol),B(name),I(amt)),out(mk,val(2*10**6,[tok]))
    return I(4),out(scr(OWN),val(2*10**6,[tok]),C(2,I(5)))
own=lambda d,v=val(2*10**6,[tok]),a=scr(OWN),r=NO:(me,out(a,v,C(2,d),r))
for n in SRC:
    d,g=base(n)
    # every purpose with every redeemer, the good output there, with and without our coin's look-alike among the inputs and the redeemer beside a spend
    for (info,kw),k in itertools.product(OTHER,range(21)):
        red=REDS([own(d)],[g],d,info)[k]
        for outs in ([g],[g,g],[]): go(n,ctx(info,red,[(ref(3),out(key("w"),val(9*10**6),C(2,d)))],list(outs),**kw),"other purposes, alone")
        go(n,ctx(info,red,[own(d)],[g],reds=[(C(1,me),red)],**kw),"another purpose beside a spend",k<3)
        kx={**kw}; go(n,ctx(SPEND(me,some(d)),red,[own(d)],[g],reds=[(info,red)],**kx),"the spend beside another purpose",k<3)
    for k in range(21):
        for nout in ([g],[]): go(n,ctx(SPEND(me,some(d)),REDS([own(d)],[g],d,SPEND(me,some(d)))[k],[own(d)],list(nout)),"a spend, any redeemer")
    # datum on our coin: inline, by hash, a hash nobody explains, none
    for dt,inf in ((C(2,d),some(d)),(C(1,B(h32("d"))),some(d)),(C(1,B(h32("d"))),NO),(C(0),NO)):
        for rs in (NO,some(B(OWN))): go(n,ctx(SPEND(me,inf),I(0),[(me,out(scr(OWN),val(2*10**6,[tok]),dt,rs))],[g]),"datum of our coin")
    # our coin anywhere among the inputs, same transaction id with another index too
    for where in itertools.product((0,1,2),(0,1,2),(0,1)):
        ins=[own(d)]+[(ref(1+k),out(key("w"),val(5*10**6))) for k in range(where[0])]+[(ref(100,1+k),out(scr(OWN) if where[2] else key("w"),val(5*10**6),C(2,I(9)))) for k in range(where[1])]
        rd=[(C(1,ref(100,1+k)),I(0)) for k in range(where[1])] if where[2] else []
        go(n,ctx(SPEND(me,some(d)),I(0),ins,[g],reds=rd),"place of our coin")
for n in ("shop","swap"):
    for mk,a,q,dt,rs in itertools.product(ME,NEAR,(-1,0,1),range(7),(NO,some(B(P3)))):
        d,_=base(n,mk); v=val(2*10**6+q) if n=="shop" else val(2*10**6,[(P1,b"token",50+q)]); o=out(a,v,ODAT(d)[dt],rs)
        if q==0 or dt==0: go(n,ctx(SPEND(me,some(d)),I(0),[own(d)],[o]),"address x address",dt<1)
    mk=ME[1]; d,_=base(n,mk); lo=out(mk,val(10**6,[(P1,b"token",49)])); hi=out(mk,val(2*10**6,[tok])); no=out(ME[0],val(10**10,[(P1,b"token",10**9)]))
    for k in range(6):
        for x in itertools.product((lo,hi,no),repeat=k): go(n,ctx(SPEND(me,some(d)),I(0),[own(d)],list(x)),"rows of outputs")
    half=out(mk,val(10**6,[(P1,b"token",25)])); go(n,ctx(SPEND(me,some(d)),I(0),[own(d)],[half,half]),"two halves")
for amt in BIG+[49,50,51,2*10**6,2*10**6+1]:
    d=C(0,ME[0],I(amt))
    for c in (10**6,2*10**6,45*10**15): go("shop",ctx(SPEND(me,some(d)),I(0),[own(d)],[out(ME[0],val(c))]),"amounts")
    for pol,name in itertools.product((b"",b"\0",P0,P1,P2,P3,P1[:27],P1+b"\x55",P1+b"\x55"*4,P1+b"\x55"*5,P1*3),NM+[b"t"*33,b"t"*31,b"token"+b"x"*40,b"t"*2000]):
        d=C(0,ME[0],B(pol),B(name),I(amt))
        for toks in ([],[(P1,b"token",50)],[(p,x,k+1) for k,(p,x) in enumerate(itertools.product((P0,P1,P2,P3),NM))],[(P1,x,(1<<64)-1) for x in NM[:5]]): go("swap",ctx(SPEND(me,some(d)),I(0),[own(d)],[out(ME[0],val(2*10**6,toks))]),"amounts x policies x names",amt in (0,1,50,1<<64,1<<128,-1) and len(name)<40)
for n0 in BIG+[-2,3,255]:
    for k in [0,1,2,-1,1+(1<<31),1+(1<<32),1+(1<<63),1+(1<<64),1+(1<<128),1-(1<<32),1-(1<<64)]:
        d=I(n0); a=scr(OWN,SK("s")); v=val(2*10**6,[tok]); go("counter",ctx(SPEND(me,some(d)),I(0),[own(d,v,a)],[out(a,v,C(2,I(n0+k)))]),"count + k")
a=scr(OWN,SK("s")); v=val(2*10**6,[tok]); G=out(a,v,C(2,I(5))); d=I(4)
bad=[out(a,v,C(2,I(4))),out(a,v),out(a,val(2*10**6),C(2,I(5))),out(a,v,C(1,B(h32("5"))))]; far=[out(x,v,C(2,I(5))) for x in (scr(OWN),scr(OWN,SK("t")),scr(OWN,SS("s")),scr(OWN,PT(5,1,0)),C(0,C(0,B(OWN)),SK("s")))]
for k in range(4):
    for x in itertools.product([G]+bad+far,repeat=k): go("counter",ctx(SPEND(me,some(d)),I(0),[own(d,v,a)],list(x)),"rows of outputs",k<3)
print("group: contexts, allowed by the organiser, differences"); [print(f"  {n:8}{g:34}",*t) for (n,g),t in tot.items()]; print("total",sum(t[0] for t in tot.values()),"differences",sum(t[2] for t in tot.values()))
# ---- budget: outputs of 37 bytes ([address, coin]), a value of at most 5,000 bytes, a transaction of 16,384
print("\nbudget (share of 16.5M mem, 10G cpu): organiser, ours")
def show(n,t,c):
    r=[(f"{m/16.5e4:5.1f}% {u/1e8:5.1f}%"+("" if s else " refuses")+(" OVER" if s==2 else "")) for s,m,u in go(n,c,"budget")]; print(f"  {n:8}{t:52}",*r,sep="  ",flush=True)
many=lambda k,p=P0:[(p,(i.to_bytes(1,"big") if i<256 else (i-256).to_bytes(2,"big")),1) for i in range(k)]
pols=lambda k:[(i.to_bytes(2,"big")*14,b"",1) for i in range(1,k+1)]
last=(P3,b"token",50)
for n in ("shop","swap"):
    d=C(0,ME[0],I(5*10**6)) if n=="shop" else C(0,ME[0],B(P3),B(b"token"),I(50)); ok=out(ME[0],val(5*10**6,[last])); s=lambda outs:ctx(SPEND(me,some(d)),I(0),[own(d)],outs)
    show(n,"440 outputs of ADA to the right address, last enough",s([out(ME[0],val(10**6))]*439+[ok]))
    show(n,"225 outputs of one token there",s([out(ME[0],val(10**6,[(P0,b"",1)]))]*224+[ok]))
    show(n,"3 values of 1,250 tokens (5,000 bytes each)",s([out(ME[0],val(10**6,many(1250)))]*2+[out(ME[0],val(5*10**6,many(1250)+[last]))]))
    show(n,"3 values of 145 policies",s([out(ME[0],val(10**6,pols(145)))]*2+[out(ME[0],val(5*10**6,pols(145)+[last]))]))
    show(n,"60 values of 60 tokens",s([out(ME[0],val(10**6,many(60)))]*59+[ok]))
    show(n,"one value of 4,000 tokens (more than the ledger takes)",s([out(ME[0],val(5*10**6,many(4000)+[last]))]))
d=I(4); a=scr(OWN)
for t,v,no,ni in (("440 outputs elsewhere, ours last",val(2*10**6),439,0),("440 inputs, ours last",val(2*10**6),0,440),("200 and 200",val(2*10**6),200,200),("a value of 1,250 tokens, twice",val(2*10**6,many(1250)),100,60)):
    ins=[(C(0,B(bytes([1])+i.to_bytes(31,"big")),I(0)),out(key("w"),val(2*10**6))) for i in range(ni)]+[(me,out(a,v,C(2,d)))]
    show("counter",t,ctx(SPEND(me,some(d)),I(0),ins,[out(scr(OWN,SK("s")),val(10**6))]*no+[out(a,v,C(2,I(5)))]))
