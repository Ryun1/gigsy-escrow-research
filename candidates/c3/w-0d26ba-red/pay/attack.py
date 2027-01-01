"""attack.py [N] [SEED]: ours against the organiser's on contexts built directly as Data, every one possible on the ledger.
Order: hand-made grids, then N random near-good transactions per contract, then mutants, then budget.
Differences are printed; cases.txt gets a sample for scalus.mjs. Run from the repo with nice -n 10 .venv/bin/python."""
import sys, random, itertools, hashlib, time, re
from pathlib import Path
R=Path(__file__).resolve().parents[4]; HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(R/"lab/r2"))
import engine
from engine import D, Program, run, units, cbor, Over
T=R/"candidates/c3"; engine.LIMIT[0]=10**7*100*engine.MEM
SRC=dict(shop="best-5990.src",swap="best-6321.src",counter="best-7937.src")
C=lambda t,*f:D("C",(t,list(f))); I=lambda n:D("I",n); B=lambda b:D("B",b); L=lambda l:D("L",list(l)); M=lambda l:D("M",list(l))
NO=C(1); some=lambda x:C(0,x); h28=lambda s:hashlib.sha256(s.encode()).digest()[:28]; h32=lambda s:hashlib.sha256(s.encode()).digest()
OWN=h28("lock"); ref=lambda n,i=0:C(0,B(bytes([n])*32),I(i))
key=lambda n,*st:C(0,C(0,B(h28(n))),*(st or (NO,))); scr=lambda h,*st:C(0,C(1,B(h)),*(st or (NO,)))
SK=lambda n:some(C(0,C(0,B(h28(n))))); SS=lambda n:some(C(0,C(1,B(h28(n))))); PT=lambda a,b,c:some(C(1,I(a),I(b),I(c)))
ME=[key("mk"),key("mk",SK("s")),key("mk",SS("s")),key("mk",PT(5,1,0)),scr(h28("mk")),scr(OWN),scr(OWN,SK("s")),scr(h28("mk"),PT(5,1,0))]
NEAR=ME+[key("mk",SK("t")),key("mk",PT(5,1,1)),key("zz"),key("zz",SK("s"))]
# policies on the ledger are always 28 bytes; names 0 to 32
P0=bytes(28); P1=b"\x55"*28; P2=b"\x55"*27+b"\x56"; P3=b"\xff"*28; NM=[b"",b"\0",b"tok",b"toke",b"token",b"token\0",b"t"*32,b"\xff"*32]
def val(ada,toks=()):
    d={}
    for p,n,q in toks: d.setdefault(p,{})[n]=q
    return M([(B(b""),M([(B(b""),I(ada))]))]+[(B(p),M([(B(n),I(q)) for n,q in sorted(d[p].items())])) for p in sorted(d)])
def add(vs,sign=None):
    t={}
    for v,s in vs:
        for p,m in v.v:
            for n,q in m.v: t[p.v,n.v]=t.get((p.v,n.v),0)+s*q.v
    return t
out=lambda a,v,d=C(0),r=NO:C(0,a,v,d,r)
SPEND=lambda r,d:C(1,r,d)
CERTS=[C(0,C(1,B(OWN)),NO),C(1,C(1,B(OWN)),some(I(2000000))),C(2,C(1,B(OWN)),C(0,B(h28("pool")))),C(3,C(1,B(OWN)),C(2,B(h28("pool")),C(1)),I(2000000)),C(4,C(1,B(OWN)),I(500)),C(5,C(1,B(OWN))),C(6,C(1,B(OWN)),I(500)),C(9,C(1,B(OWN)),C(1,B(OWN))),C(10,C(1,B(OWN)))]
def others(rnd=None):
    """info, purpose and the fields that have to be there for everything that isn't a spend"""
    o=[(C(0,B(OWN)),dict(mint=M([(B(OWN),M([(B(b"token"),I(q))]))]))) for q in (1,-1)]
    o+=[(C(2,C(1,B(OWN))),dict(wd=M([(C(1,B(OWN)),I(k))]))) for k in (0,5)]
    o+=[(C(3,I(i),c),dict(certs=L([C(7,B(h28("p")),B(h32("v")))]*i+[c]))) for i in (0,1,2) for c in CERTS]
    gid=C(0,B(h32("act")),I(0))
    o+=[(C(4,C(t,C(1,B(OWN)))),dict(votes=M([(C(t,C(1,B(OWN))),M([(gid,C(1))]))]))) for t in (0,1)]
    for i in (0,1):
        for g in (C(0,NO,M([(I(0),I(44))]),some(B(OWN))),C(2,M([(C(1,B(OWN)),I(7))]),some(B(OWN)))):
            p=C(0,I(100000000000),C(1,B(OWN)),g); o.append((C(5,I(i),p),dict(props=L([p]*(i+1)))))
    return o
OTHER=others()
def ctx(info,red,ins,outs,mint=M([]),certs=L([]),wd=M([]),vr=None,sig=(),reds=None,dats=(),votes=M([]),props=L([]),refins=(),fee=300000,extra=0):
    """ins: (ref, output). A wallet input is added so that ADA and tokens balance; if tokens are left over they go to a last output."""
    have=add([(o.v[1][1],1) for _,o in ins]+[(mint,1)]); want=add([(o.v[1][1],1) for o in outs]); need={k:want.get(k,0)-have.get(k,0) for k in set(have)|set(want)}
    need["" and 0 or (b"",b"")]=need.get((b"",b""),0)+fee
    spare={k:-q for k,q in need.items() if q<0 and k!=(b"",b"")}; ada=need[b"",b""]; 
    if spare or ada<0: 
        outs=outs+[out(key("change"),val(max(2000000,-ada),[(p,n,q) for (p,n),q in spare.items()]))]; ada=max(ada+2000000,0) if ada>=0 or -ada<2000000 else 0
    buy=[(p,n,q) for (p,n),q in need.items() if q>0 and (p,n)!=(b"",b"")]
    if ada or buy: ins=ins+[(ref(extra or 200,3),out(key("payer"),val(max(ada,1),buy)))]
    ins=sorted(ins,key=lambda x:(x[0].v[1][0].v,x[0].v[1][1].v))
    purp=C(1,info.v[1][0]) if info.v[0]==1 else info
    rs=[(purp,red)]+list(reds or ())
    vr=vr or C(0,C(0,C(0),C(1)),C(0,C(2),C(1)))
    tx=C(0,L([C(0,*i) for i in ins]),L([C(0,*i) for i in refins]),L(outs),I(fee),mint,certs,wd,vr,L([B(s) for s in sorted(sig)]),M(rs),M(dats),B(h32("tx")),votes,props,NO,NO)
    return C(0,tx,red,info)
def REDS(c_ins,outs,d,info):
    """redeemers: anything, pieces of the transaction included"""
    return [I(0),I(-1),I(1<<70),B(b""),B(OWN),C(0),C(1),C(1,I(1)),C(0,d),C(1000,d),L([]),L([d]),M([]),M([(d,d)]),d,info,L(outs),(outs[0] if outs else NO),L([C(0,*i) for i in c_ins]),C(0,I(0),L([])),M([(info,I(0))])]
XR=[(C(0,B(P1)),I(0)),(C(2,C(1,B(P1))),I(0)),(C(1,ref(9,9)),C(0)),(C(3,I(0),CERTS[0]),I(0)),(C(4,C(1,C(1,B(P1)))),C(0))]
ODAT=lambda d:[C(0),C(1,B(h32("x"))),C(1,B(hashlib.blake2b(cbor(d),digest_size=32).digest())),C(2,d),C(2,I(0)),C(2,C(0)),C(2,L([]))]
BIG=[0,1,-1,2,1<<32,1<<63,(1<<63)-1,1<<64,(1<<64)-1,(1<<64)+1,1<<127,(1<<127)-1,1<<128,(1<<128)+7,-(1<<64),-(1<<127),-(1<<128),1<<200]
def finish(r,d,outs,own_addr,own_val,first=None,style=None):
    """a transaction round these outputs, with r choosing the rest; mostly a plain spend"""
    n=r.choice((1,1,3,100,250)) ; me=ref(n,r.choice((0,0,2))); kind=style or r.choice(("inline","inline","hash","none*") if r.random()<.2 else ("inline",))
    own=out(own_addr,own_val,C(2,d) if kind=="inline" else C(1,B(hashlib.blake2b(cbor(d),digest_size=32).digest())) if kind=="hash" else r.choice((C(0),C(1,B(h32("lost"))))),some(B(P3)) if r.random()<.1 else NO)
    info=SPEND(me,NO if kind=="none*" else some(d)); kw={}; ins=[(me,own)]
    if r.random()<.35:   # other coins before and after ours, by wallets, one of them the same coin's neighbour
        for k in range(r.randrange(1,4)): ins.append((ref(r.choice((0,2,n,99,251)),r.choice((1,3,4+k))),out(r.choice(NEAR),val(r.randrange(10**6,10**9)),r.choice(ODAT(d)))))
        ins=list({cbor(a):(a,b) for a,b in ins[::-1]}.values())
    if r.random()<.12: kw["reds"]=r.sample(XR,r.choice((1,1,2)))
    if r.random()<.04:   # a second lock of this contract
        ins.append((ref(150,7),own)); kw["reds"]=[(C(1,ref(150,7)),I(0))]
    if r.random()<.1: kw["refins"]=[(ref(77),own),(ref(78),out(ME[0],val(5*10**9)))]
    if r.random()<.15: kw["mint"]=M([(B(P1),M([(B(b"token"),I(r.choice((1,-1,50,1<<62))))]))])     # a native-script policy needs no redeemer
    if r.random()<.05: kw["wd"]=M([(C(0,B(h28("mk"))),I(5))])
    if r.random()<.05: kw["certs"]=L([C(7,B(h28("p")),B(h32("v")))])
    if r.random()<.1: kw["sig"]=[h28("mk"),h28("zz")]
    if kind=="hash": kw["dats"]=[(B(hashlib.blake2b(cbor(d),digest_size=32).digest()),d)]
    if r.random()<.1: info,k2=r.choice(OTHER); kw={**kw,**k2,"reds":None}; ins=ins[1:]
    red=r.choice(REDS(ins,outs,d,info)) if r.random()<.4 else I(0)
    return ctx(info,red,ins,outs,**kw)
def pay(which,r,force=None):
    mk=r.choice(ME); swap=which=="swap"
    if swap:
        pol,name=r.choice([(P1,b"token")]*4+[(P1,x) for x in NM]+[(b"",b"")]*2+[(b"",b"token"),(P2,b"token"),(P0,b""),(P3,b"\xff"*32),(P1[:27],b"token"),(P1+b"\x55",b"token"),(b"\x55"*33,b"token"),(P1,b"token"+b"x"*28),(P1*3,b"token"),(P1,b"t"*200),(b"\0",b"")])
    else: pol=name=b""
    ada=not pol and not name
    amt=r.choice((50,2000000) if not ada else (2*10**6,5*10**7)) if r.random()<.7 else r.choice(BIG)
    if ada and r.random()<.03: amt=45*10**15
    d=C(0,mk,B(pol),B(name),I(amt)) if swap else C(0,mk,I(amt)); outs=[]
    for _ in range(r.choice((0,1,1,1,2,2,3,5,9)) if r.random()<.6 else 1):
        a=mk if r.random()<.65 else r.choice(NEAR); q=amt+r.choice((0,0,0,1,-1,-1,-2)); toks={}
        real=len(pol)==28 and len(name)<=32
        if real and 1<=q<1<<64 and r.random()<.85: toks[pol,name]=q
        for _ in range(r.choice((0,0,1,2,6))): toks.setdefault((r.choice((P0,P1,P1,P2,P3)),r.choice(NM)),r.choice((1,49,50,51,(1<<64)-1)))
        if real and r.random()<.15: toks.pop((pol,name),None)
        c=q if ada and 10**6<=q<=45*10**15 else r.choice((10**6,2*10**6,49,50,1<<32)); c=max(c,10**6)
        outs.append(out(a,val(c,[(p,n,x) for (p,n),x in toks.items()]),r.choice(ODAT(d)),some(B(r.choice((OWN,P3)))) if r.random()<.2 else NO))
    return finish(r,d,outs,scr(OWN,*([r.choice((SK("s"),SS("s"),PT(5,1,0)))] if r.random()<.2 else [])),val(2*10**6,[(P1,b"token",3)] if r.random()<.3 else []))
def count(r):
    own=scr(OWN,*([r.choice((SK("s"),SS("s"),PT(5,1,0)))] if r.random()<.3 else [])); n=r.choice((0,1,5,-1,-2)) if r.random()<.6 else r.choice(BIG); d=I(n)
    if r.random()<.02: d=r.choice((B(b""),C(0,I(1)),L([]),B(b"\1")))
    tk=[(r.choice((P0,P1,P2)),r.choice(NM),r.choice((1,5,(1<<64)-1))) for _ in range(r.choice((0,0,1,2,5)))]; a=r.choice((2*10**6,10**9)); v=val(a,tk); base={(p,x):q for p,x,q in tk}
    def nv():
        if r.random()<.75: return v
        t=dict(base); k=r.randrange(5)
        if k==0: return val(a+r.choice((1,-1)),[(p,x,q) for (p,x),q in t.items()])
        if k==1 and t: t.pop(r.choice(list(t)))
        if k==2: t[P3,b"extra"]=1
        if k==3 and t: z=r.choice(list(t)); t[z]=max(1,t[z]-1)
        if k==4 and t: z=r.choice(list(t)); q=t.pop(z); t[z[0],z[1][:-1]+b"q"]=q
        return val(a,[(p,x,q) for (p,x),q in t.items()])
    def nd():
        if r.random()<.75: return C(2,I(n+1))
        m=n+1
        return r.choice([C(2,I(n+k)) for k in (0,2,-1,1+(1<<32),1+(1<<64),1+(1<<63),-(1<<64)+1,1<<128)]+[C(2,I(-1)),C(2,I(-m)),C(0),C(1,B(h32("n"))),C(1,B(hashlib.blake2b(cbor(I(m)),digest_size=32).digest())),C(2,B(b"\1")),C(2,L([I(m)])),C(2,C(0,I(m))),C(2,C(2,I(m))),C(2,M([(I(m),I(m))])),C(2,C(1,I(m)))])
    near=[scr(OWN),scr(OWN,SK("s")),scr(OWN,SK("t")),scr(OWN,SS("s")),scr(OWN,PT(5,1,0)),scr(OWN,PT(5,1,1)),C(0,C(0,B(OWN)),NO)]+NEAR[:3]
    outs=[out(own,nv(),nd(),some(B(OWN)) if r.random()<.15 else NO)] if r.random()<.95 else []
    if r.random()<.08: outs.append(out(own,nv(),nd()))
    for _ in range(r.choice((0,0,1,2,6))):
        x=r.choice(near); outs.insert(r.randrange(len(outs)+1),out(x if cbor(x)!=cbor(own) else NEAR[-1],nv(),nd()))
    c=finish(r,d,outs,own,v); return c
GEN=dict(shop=lambda r:pay("shop",r),swap=lambda r:pay("swap",r),counter=count)
def ans(p,c):
    try: x=run(p.f,c)
    except Over: return 0,0,0
    if x is None: return 0,0,0
    m,u=units(x); return (1 if m<=16_500_000 and u<=10**10 else 2),m,u
MUT=dict(shop=[
 ("no redeemers check","]]]] error [#tailList ri])","]]]] (\\ _ _ [#tailList ri]) [#tailList ri])"),
 ("price strictly less","[#lessThanInteger [#lookupCoin $ $ [#unValueData [#headList val]]] [#unIData [#headList rest]]]","[#lessThanEqualsInteger [#lookupCoin $ $ [#unValueData [#headList val]]] [#unIData [#headList rest]]]"),
 ("any address","(case [#equalsData addr seller] true","(case [#equalsData seller seller] true"),
 ("price ignored","[#lessThanInteger [#lookupCoin $ $ [#unValueData [#headList val]]] [#unIData [#headList rest]]]","false"),
 ("credential only","[#equalsData addr seller]","[#equalsData (case (case [#unConstrData addr] (\\ _ f f)) (\\ a _ a)) (case (case [#unConstrData seller] (\\ _ f f)) (\\ a _ a))]"),
 ("reference inputs' slot 7 for redeemers","[#dropList 8 t]","[#dropList 5 t]"),
 ("miss too small a payment: gives up","(\\ _ unit) [(case r s) s]","(\\ _ unit) (case [#equalsData addr seller] [(case r s) s] error)"),
 ("a hit skips the last output","(\\ _ unit) [(case r s) s]","(case r (\\ _ _ _ unit)) [(case r s) s]"),
 ("opener ignores tags","(case (case [#unConstrData x] #dropList) k)","(case (case [#unConstrData x] (\\ _ f f)) k)")],
 swap=[
 ("no redeemers check","]]] error unit)","]]] (\\ _ _ unit) unit)"),
 ("withdrawals, not redeemers","[#dropList 6]","[#dropList 3]"),
 ("any address","[#equalsData addr maker]","[#equalsData maker maker]"),
 ("more than, not at least","[#lessThanEqualsInteger [#unIData","[#lessThanInteger [#unIData"),
 ("name for policy","[#unBData pol] [#unBData name]","[#unBData pol] [#unBData pol]"),
 ("always ADA","[#unBData pol] [#unBData name]","$ $"),
 ("name ignored: empty","[#unBData pol] [#unBData name]","[#unBData pol] $"),
 ("first output only","(case r [s s])","(case r (\\ _ _ error))"),
 ("opener ignores tags","(case (case [#unConstrData x] #dropList) k)","(case (case [#unConstrData x] (\\ _ f f)) k)")],
 counter=[
 ("no redeemers check","(case [#tailList [#unMapData [#headList [#dropList 8 T]]]] error [W","(case false [W"),
 ("no value check","(case [#equalsData v val] error","(case [#equalsData v v] error"),
 ("n stays n","(case [#subtractInteger [#unIData m] [#unIData n]] error [G unit])","(case [#subtractInteger [#unIData m] [#unIData n]] [G unit])"),
 ("n or n+1","(case [#subtractInteger [#unIData m] [#unIData n]] error [G unit])","(case [#subtractInteger [#unIData m] [#unIData n]] [G unit] [G unit])"),
 ("n+1 or n+2","error [G unit])","error [G unit] [G unit])"),
 ("n-1","[#subtractInteger [#unIData m] [#unIData n]]","[#subtractInteger [#unIData n] [#unIData m]]"),
 ("two outputs allowed","[G unit]","(\\ _ unit)"),
 ("own coin = first coin","(case [#equalsData a key] [z z]","(case [#equalsData key key] [z z]"),
 ("datum compared with the coin's","(case D [J","(case v [J"),
 ("wrong value field","(\\ val _ v D","(\\ val _ D v")])
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 20000; seed=sys.argv[2] if len(sys.argv)>2 else "1"; W=open(HERE/"cases.txt","w")
    for n in SRC:
        t0=time.time(); ref_=Program(T/n/"ours.hex"); ours=Program(T/n/SRC[n]); r=random.Random(f"{n} {seed}"); yes=diff=0; wm=wc=rm=rc=0; cs=[]; kinds={}; seen=set()
        ms=[]; txt=(T/n/SRC[n]).read_text(); txt1=re.sub(r"\s+"," ",txt)
        for name,a,b in MUT[n]:
            assert txt1.count(a)>=1,(n,name); p=HERE/"m.src"; p.write_text(txt1.replace(a,b)); ms.append([name,Program(p),0,0,0])
        for i in range(N):
            c=GEN[n](r); k=cbor(c); 
            if k in seen: continue
            seen.add(k); a,m1,u1=ans(ref_,c); b,m2,u2=ans(ours,c); yes+=a==1; tag=c.v[1][2].v[0]; kinds[tag]=kinds.get(tag,0)+1
            wm=max(wm,m2); wc=max(wc,u2)
            if a and b: rm=max(rm,m2/m1); rc=max(rc,u2/u1)
            if a!=b:
                diff+=1; W.write(f"DIFF {n} {a} {k.hex()}\n")
                if diff<5: print("DIFFERENT",n,"organiser",a,"ours",b,c)
            elif i<1500: W.write(f"{n} {a} {k.hex()}\n")
            if i<N//2 or 1:
                for m in ms:
                    if m[2]<5 or not m[4] and i<2000: 
                        x=ans(m[1],c)[0]; m[3]+=1
                        if x!=a: m[2]+=1
                        elif a==1: m[4]+=1
        print(f"{n}: {len(seen)} different contexts, {yes} allowed, purposes {dict(sorted(kinds.items()))}, {diff} differences; worst of ours mem {wm} cpu {wc}, at most {rm:.2f}x the organiser's mem and {rc:.2f}x cpu; {time.time()-t0:.0f} s",flush=True)
        for m in ms: print("   mutant",m[0],f"(allows {m[4]} right ones)",f": caught after {m[3]}" if m[2] else ": MISSED",f"({m[2]})")
