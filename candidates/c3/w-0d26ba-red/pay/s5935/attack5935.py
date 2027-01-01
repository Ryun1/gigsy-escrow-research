"""attack5935.py [N] [SEED]: shop p0.src (5,935) against ours.hex. ../s5946/attack5946.py with longer rows and two more mutants; cases.txt for scalus.mjs."""
import sys; from pathlib import Path
N=int(sys.argv[1]) if len(sys.argv)>1 else 6000; seed=sys.argv[2] if len(sys.argv)>2 else "a"; sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from attack import *; import tohex
HERE=Path(__file__).resolve().parent; F=T/"x-f4d10f/shop-new/p0.src"; TXT=re.sub(r"\s+"," ",F.read_text()).strip(); hx=tohex.tohex(F.read_text()); (HERE/"shop-5935.hex").write_text(hx)
print("sha256 of the hex text, no newline:",hashlib.sha256(hx.encode()).hexdigest(),len(hx)//2,"bytes with the CBOR head"); REFP=Program(T/"shop/ours.hex"); OURS=Program(HERE/"shop-5935.hex")
GUARD="(case val (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList)))"; ADR="[#equalsData addr seller] false"; CRED=lambda x:f"(case (case [#unConstrData {x}] (\\ _ f f)) (\\ h _ h))"
OLD=re.sub(r"\s+"," ",(T/"shop/best-5946.src").read_text()).strip(); NEW=OLD
for a,b in (("[(\\ s (case [#unListData (case t (\\ _ #headList))] [s s])) (\\ s [o (\\ addr val r (","[(\\ s [(case [#unListData (case t (\\ _ #headList))] s) s]) [o (\\ addr val r s ("),("(case r [s s]) unit))])]","[(case r s) s] unit))]]")): assert NEW.count(a)==1; NEW=NEW.replace(a,b)
print("5,946 with only the loop's own argument moved is p0.src, letter for letter:",NEW==TXT)
PR="[#unIData [#headList rest]]"; NX="[(case r s) s] unit"
MS=[("no redeemers check",GUARD,"[#headList val]"),
 ("guard computed, picked element unused",GUARD,f"[(\\ z [#headList val]) {GUARD}]"),
 ("one or two redeemers",GUARD,"(case val (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ q (case q (\\ _ #chooseList) [#chooseList nil]))))"),
 ("guard only when there is a later output",GUARD,f"(case r (\\ _ _ {GUARD}) [#headList val])"),
 ("guard only on the last output",GUARD,f"(case r (\\ _ _ [#headList val]) {GUARD})"),
 ("price 0 or less: no look at the value","[#lessThanEqualsInteger "+PR+" [#lookupCoin $ $ [#unValueData "+GUARD+"]]]",f"(case [#lessThanEqualsInteger {PR} 0] [#lessThanEqualsInteger {PR} [#lookupCoin $ $ [#unValueData {GUARD}]]] true)"),
 ("any address",ADR,"[#equalsData seller seller] false"),("credential only",ADR,f"[#equalsData {CRED('addr')} {CRED('seller')}] false"),
 ("more than, not at least","[#lessThanEqualsInteger","[#lessThanInteger"),
 ("price one lower",PR,f"[#subtractInteger {PR} 1]"),("price ignored",PR,"0"),
 ("first output only",NX,"error unit"),("no hit at all opens",NX,"[(case r s (\\ _ unit)) s] unit"),("a hit leaves a function",NX,"[(case r s) s] (\\ _ unit)"),("another address gives up",ADR,"[#equalsData addr seller] error"),
 ("too little gives up",f"(case {ADR[:-6]} false [#less",f"(case {ADR[:-6]} false [#less"),
 ("last output only",NX,"[(case r s) s] (case r (\\ x y [s x y s]) unit)"),
 ("first output skipped","[#unListData (case t (\\ _ #headList))] s)","[#tailList [#unListData (case t (\\ _ #headList))]] s)"),
 ("opener ignores tags","(case (case [#unConstrData x] #dropList) k)","(case (case [#unConstrData x] (\\ _ f f)) k)")]
MM=[]
for name,a,b in MS:
    if name=="too little gives up": a,b=NX,"(case [#equalsData addr seller] [(case r s) s] error) unit"
    assert TXT.count(a)==1,(name,TXT.count(a)); (HERE/"m.src").write_text(TXT.replace(a,b)); MM.append([name,Program(HERE/"m.src"),0,0,0])
for k,pn in ((0,"mint"),(2,"withdrawal"),(3,"certificate"),(4,"vote"),(5,"proposal")):
    br=" ".join("unit" if i==k else "[P c]" for i in range(6)); s=f"[(\\ P (\\ c (case (case [#unConstrData (case (case [#unConstrData c] (\\ _ f f)) (\\ _ x (case x (\\ _ #headList))))] (\\ g _ g)) {br}))) {TXT}]"
    (HERE/"m.src").write_text(s); MM.append(["opens for any "+pn,Program(HERE/"m.src"),0,0,0])
W=open(HERE/"cases.txt","w"); tot={}; seen=set()
def go(c,g,keep=True):
    k=cbor(c)
    if k in seen: return
    seen.add(k); a,b=ans(REFP,c),ans(OURS,c); t=tot.setdefault(g,[0,0,0]); t[0]+=1; t[1]+=a[0]==1
    if a[0]!=b[0]: t[2]+=1; print("DIFFERENT",g,a,b,k.hex()[:3000])
    if keep or a[0]!=b[0]: W.write(f"shop {a[0]} {k.hex()}\n")
    for m in MM if "impossible" not in g else ():
        if m[2]<3 or not m[4] and m[3]<9000:
            m[3]+=1; x=ans(m[1],c)[0]
            if x!=a[0]:
                m[2]+=1
                if m[2]==1: m.append(g)
            elif x==1: m[4]+=1
def tx_(c,i,v): f=list(c.v[1][0].v[1]); f[i]=v; return C(0,C(0,*f),*c.v[1][1:])
reds=lambda c,l:tx_(c,9,M(l))
me=ref(100); tok=(P1,b"token",50); mk=ME[1]; Q=2*10**6; mine=(C(1,me),I(0)); D0=lambda q=Q,m=mk:C(0,m,I(q)); own=lambda d,a=scr(OWN),r=NO:(me,out(a,val(Q,[tok]),C(2,d),r)); d=D0()
hi=out(mk,val(Q)); lo=out(mk,val(Q-1)); nt=out(mk,val(10**6,[(P1,b"token",10**9),(P0,b"",10**9)])); no=out(ME[0],val(10**10)); sp=lambda d,outs,**k:ctx(SPEND(me,some(d)),I(0),[own(d)],list(outs),**k)
rows=[list(x) for k in range(4) for x in itertools.product((hi,lo,nt,no),repeat=k)]; OP=[(i,I(0),kw) for i,kw in OTHER]+[(p,r,{}) for p,r in XR]
for x in rows:
    c=sp(d,x); go(c,"rows, one redeemer"); go(reds(c,[]),"rows, no redeemers (impossible)")
    for p,r in XR: go(reds(c,[mine,(p,r)]),"rows, two redeemers"); go(reds(c,[(p,r),mine]),"rows, two redeemers")
    go(reds(c,[XR[0],mine,XR[1]]),"rows, three"); go(reds(c,XR+[mine]),"rows, six")
for x in rows[1:]:   # our coin holds 1 ADA and no token, so no change output follows: the last one here is really the last
    c=ctx(SPEND(me,some(d)),I(0),[(me,out(scr(OWN),val(10**6),C(2,d)))],x); assert len(c.v[1][0].v[1][2].v)==len(x); go(c,"rows without change, one redeemer")
    for p,r in XR: go(reds(c,[mine,(p,r)]),"rows without change, two"); go(reds(c,[(p,r),mine]),"rows without change, two")
for n in (1,2,12,60):   # one hit at every place among misses, or none
    for at in list(range(0,n,1 if n<20 else 13))+[n-1,None]:
        for miss in (lo,nt,no):
            x=[miss]*n
            if at is not None: x[at]=hi
            c=tx_(sp(d,[hi]),2,L(x)); go(c,"long rows, one hit or none"); go(reds(c,[XR[0],mine]),"the same, two redeemers")
for x in ([hi],[lo,hi],[hi,lo],[hi,hi],[no,hi,no],[lo],[]):
    for p,r,kw in OP:
        c=sp(d,x,**kw)
        for l in ([mine,(p,r)],[(p,r),mine],[(p,r),mine,XR[2]],[(p,d),(p,r),mine]): go(reds(c,l),"each purpose beside ours")
        go(reds(c,[(p,r)]),"one redeemer, not ours (impossible)")
    for n in (7,40): go(reds(sp(d,x),[(C(1,ref(9,i)),I(0)) for i in range(n)]+[mine]),"many redeemers")
    for q in (0,-1,1):
        for p,r in XR: go(reds(sp(D0(q),x),[(p,r),mine]),"two redeemers, price 0, -1, 1")
    for k in range(21): go(ctx(SPEND(me,some(d)),REDS([own(d)],[hi],d,SPEND(me,some(d)))[k],[own(d)],x),"any redeemer")
TK=([],[tok],[(P0,b"",5)],[(a,b,k+1) for k,(a,b) in enumerate(itertools.product((P0,P1,P2,P3),NM))],[(P1,x,(1<<64)-1) for x in NM])
for q in BIG+[10**6,Q,5*10**7,45*10**15]:
    for off,tk in itertools.product((-2,-1,0,1,10**6),TK):
        a=q+off
        if not 10**6<=a<=45*10**15: a=Q+off
        for m,n in ((mk,mk),(mk,ME[0]),(ME[5],ME[5])): e=D0(q,m); g=out(n,val(a,tk)); go(sp(e,[g]),"price x ADA x tokens"); go(reds(sp(e,[g]),[mine,XR[0]]),"the same, two redeemers",off==0)
half=out(mk,val(10**6)); go(sp(d,[half,half]),"two halves")
for dt,rs in itertools.product(ODAT(d)+[C(2,hi.v[1][1]),C(2,val(9**9)),C(2,L([hi.v[1][1]])),C(2,M([]))],(NO,some(B(P3)),some(B(OWN)))):
    for v,a in itertools.product((Q-1,Q),(mk,ME[0])):
        g=out(a,val(v),dt,rs)
        for x in ([g],[g,hi],[lo,g]): go(sp(d,x),"what follows the value"); go(reds(sp(d,x),[mine,XR[1]]),"the same, two redeemers"); go(reds(sp(d,x),[XR[1],mine]),"the same, two redeemers")
for a,b,rs in itertools.product(ME,NEAR,(NO,some(B(P3)))):
    for q in (-1,0,1): go(sp(D0(m=a),[out(b,val(Q+q),C(0),rs)]),"address x address")
for (inf,kw),k in itertools.product(OTHER,range(21)):
    r=REDS([own(d)],[hi],d,inf)[k]
    for x in ([hi],[]): go(ctx(inf,r,[(ref(3),out(key("w"),val(9*10**6),C(2,d)))],x,**kw),"other purposes, alone",k%4==0)
    go(ctx(inf,r,[own(d)],[hi],reds=[(C(1,me),r)],**kw),"another purpose beside a spend",k<2)
for dt,inf in ((C(2,d),some(d)),(C(1,B(h32("d"))),some(d)),(C(1,B(h32("d"))),NO),(C(0),NO)):
    for rs in (NO,some(B(OWN))): go(ctx(SPEND(me,inf),I(0),[(me,out(scr(OWN),val(Q,[tok]),dt,rs))],[hi]),"datum of our coin")
for i,j,s in itertools.product((0,1,2),(0,1,2),(0,1)):
    ins=[own(d)]+[(ref(1+k),out(key("w"),val(5*10**6))) for k in range(i)]+[(ref(100,1+k),out(scr(OWN) if s else key("w"),val(5*10**6),C(2,d))) for k in range(j)]
    go(ctx(SPEND(me,some(d)),I(0),ins,[hi],reds=[(C(1,ref(100,1+k)),I(0)) for k in range(j)] if s else []),"place of our coin, two locks")
r=random.Random(f"5946 {seed}")
for i in range(N): go(pay("shop",r),"random",i<2500)
print("group: contexts, allowed, differences"); [print(f"  {g:36}",*t) for g,t in tot.items()]; print("total",*[sum(t[i] for t in tot.values()) for i in range(3)])
for m in MM: print(f"  mutant {m[0]:50}","caught, first by: "+m[5] if m[2] else "MISSED",f"| right ones it allows: {m[4]}, looked at {m[3]}")
print("impossible on the ledger, notes")
for k in (1,2,3,5): c=tx_(sp(d,[hi]),2,L([C(0,*(hi.v[1]+[I(0)])[:k])])); print("  output fields",k,"one redeemer",ans(REFP,c)[0],ans(OURS,c)[0],"two",ans(REFP,reds(c,[mine,XR[0]]))[0],ans(OURS,reds(c,[mine,XR[0]]))[0])
for t,v in (("no ADA entry, a token",val(5,[tok]).v[1:]),("empty value",[]),("ADA 0",val(0).v)):
    for q in (Q,0): c=tx_(sp(D0(q),[hi]),2,L([out(mk,M(v))])); print(f"  {t}, price {q}: organiser {ans(REFP,c)[0]} ours {ans(OURS,c)[0]}")
for t,dd in (("tag 1",C(1,mk,I(Q))),("tag 1, a field in front",C(1,C(0),mk,I(Q))),("a field too many",C(0,mk,I(Q),I(0)))): c=sp(dd,[hi]); print(f"  datum with {t}: organiser {ans(REFP,c)[0]} ours {ans(OURS,c)[0]}")
print("budget, % of 16.5M mem and 10G cpu: organiser, ours"); Z=5*10**6; d=D0(Z); ok=out(mk,val(Z)); o=lambda t=():out(mk,val(10**6,list(t)))
many=lambda k:[(P0,(i.to_bytes(1,"big") if i<256 else (i-256).to_bytes(2,"big")),1) for i in range(k)]; pols=lambda k:[(i.to_bytes(2,"big")*14,b"",1) for i in range(1,k+1)]
for t,x in (("440 to the seller, last enough",[o()]*439+[ok]),("440 elsewhere, last right",[out(key("zz"),val(10**6))]*439+[ok]),("225 of one token",[o([(P0,b"",1)])]*224+[ok]),("3 values of 1,250 tokens",[o(many(1250))]*2+[out(mk,val(Z,many(1250)))]),("3 values of 145 policies",[o(pols(145))]*2+[ok]),("60 values of 60 tokens",[o(many(60))]*59+[ok])):
    c=sp(d,x); W.write(f"shop 1 {cbor(c).hex()}\n"); print(f"  {t:42}",*[f"{s} {m/16.5e4:.1f} {u/1e8:.1f}  " for s,m,u in (ans(REFP,c),ans(OURS,c))])
