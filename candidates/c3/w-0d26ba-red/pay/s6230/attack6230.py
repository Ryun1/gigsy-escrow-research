"""attack6230.py [N] [SEED]: swap best-6230.src against ours.hex. Redeemer grids, first-round grids, N random, mutants, budget. cases.txt for scalus.mjs."""
import sys; from pathlib import Path
N=int(sys.argv[1]) if len(sys.argv)>1 else 6000; seed=sys.argv[2] if len(sys.argv)>2 else "a"; sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from attack import *; import tohex
HERE=Path(__file__).resolve().parent; F=T/"swap/best-6230.src"; TXT=re.sub(r"\s+"," ",F.read_text()).strip(); hx=tohex.tohex(F.read_text()); (HERE/"swap-6230.hex").write_text(hx)
print("sha256 of the hex text, no newline:",hashlib.sha256(hx.encode()).hexdigest(),len(hx)//2,"bytes with the CBOR head"); REFP=Program(T/"swap/ours.hex"); OURS=Program(HERE/"swap-6230.hex")
GUARD="(case v (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList)))"; ADR="[#equalsData a m] false"; CRED=lambda x:f"(case (case [#unConstrData {x}] (\\ _ f f)) (\\ h _ h))"
MS=[("no redeemers check",GUARD,"[#headList v]"),
 ("guard computed, picked element unused",GUARD,f"[(\\ z [#headList v]) {GUARD}]"),
 ("one or two redeemers",GUARD,"(case v (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ q (case q (\\ _ #chooseList) [#chooseList nil]))))"),
 ("guard only when there is a later output",GUARD,f"(case r (\\ _ _ {GUARD}) [#headList v])"),
 ("guard only on the last output",GUARD,f"(case r (\\ _ _ [#headList v]) {GUARD})"),
 ("hit before the guard when the amount is 0 or less","(case f (\\ p g [#lessThanEqualsInteger","(case f (\\ p g (case [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] 0] [#lessThanEqualsInteger"),
 ("any address",ADR,"[#equalsData m m] false"),("credential only",ADR,f"[#equalsData {CRED('a')} {CRED('m')}] false"),
 ("more than, not at least","[#lessThanEqualsInteger","[#lessThanInteger"),("name for policy","[#unBData p] [#unBData [#headList g]]","[#unBData p] [#unBData p]"),
 ("always ADA","[#unBData p] [#unBData [#headList g]]","$ $"),("empty name","[#unBData p] [#unBData [#headList g]]","[#unBData p] $"),
 ("first output only","(case r [s s]) unit","error unit"),("another address gives up",ADR,"[#equalsData a m] error"),
 ("last output only","(case r [s s]) unit","(case r [s s]) (case r (\\ x y [s s x y]) unit)"),
 ("first output skipped","[#unListData (case t (\\ _ #headList))] [s s]","[#tailList [#unListData (case t (\\ _ #headList))]] [s s]"),
 ("opener ignores tags","(case (case [#unConstrData x] #dropList) k)","(case (case [#unConstrData x] (\\ _ f f)) k)")]
MM=[]
for name,a,b in MS:
    assert TXT.count(a)==1,(name,TXT.count(a)); s=TXT.replace(a,b)
    if name.startswith("hit before"):
        e=f"[#unValueData {GUARD}]]]"; assert s.count(e)==1; s=s.replace(e,e+" true)")
    (HERE/"m.src").write_text(s); MM.append([name,Program(HERE/"m.src"),0,0,0])
for k,pn in ((0,"mint"),(2,"withdrawal"),(3,"certificate"),(4,"vote"),(5,"proposal")):
    br=" ".join("unit" if i==k else f"[P c]" for i in range(6)); s=f"[(\\ P (\\ c (case (case [#unConstrData (case (case [#unConstrData c] (\\ _ f f)) (\\ _ x (case x (\\ _ #headList))))] (\\ g _ g)) {br}))) {TXT}]"
    (HERE/"m.src").write_text(s); MM.append(["opens for any "+pn,Program(HERE/"m.src"),0,0,0])
W=open(HERE/"cases.txt","w"); tot={}; seen=set()
def go(c,g,keep=True):
    k=cbor(c)
    if k in seen: return
    seen.add(k); a,b=ans(REFP,c),ans(OURS,c); t=tot.setdefault(g,[0,0,0]); t[0]+=1; t[1]+=a[0]==1
    if a[0]!=b[0]: t[2]+=1; print("DIFFERENT",g,a,b,k.hex()[:3000])
    if keep or a[0]!=b[0]: W.write(f"swap {a[0]} {k.hex()}\n")
    for m in MM if 'impossible' not in g else ():
        if m[2]<3 or not m[4] and m[3]<9000:
            m[3]+=1; x=ans(m[1],c)[0]
            if x!=a[0]:
                m[2]+=1
                if m[2]==1: m.append(g)
            elif x==1: m[4]+=1
    return a,b
def reds(c,l): tx=c.v[1][0]; f=list(tx.v[1]); f[9]=M(l); return C(0,C(0,*f),*c.v[1][1:])
me=ref(100); tok=(P1,b"token",50); mk=ME[1]; mine=(C(1,me),I(0)); D0=lambda p=P1,n=b"token",q=50,m=mk:C(0,m,B(p),B(n),I(q)); own=lambda d,a=scr(OWN),r=NO:(me,out(a,val(2*10**6,[tok]),C(2,d),r))
hi=out(mk,val(2*10**6,[tok])); lo=out(mk,val(10**6,[(P1,b"token",49)])); nt=out(mk,val(10**6)); no=out(ME[0],val(10**10,[(P1,b"token",10**9)])); d=D0()
sp=lambda d,outs,**k:ctx(SPEND(me,some(d)),I(0),[own(d)],list(outs),**k)
rows=[list(x) for k in range(4) for x in itertools.product((hi,lo,nt,no),repeat=k)]
# 1, 2: rows of outputs with 0 to 40 redeemers, ours first, in the middle, last
OP=[(i,I(0),kw) for i,kw in OTHER]+[(p,r,{}) for p,r in XR]
for x in rows:
    go(sp(d,x),"rows, one redeemer"); c=sp(d,x); go(reds(c,[]),"rows, no redeemers (impossible)")
    for p,r in XR: go(reds(c,[mine,(p,r)]),"rows, two redeemers"); go(reds(c,[(p,r),mine]),"rows, two redeemers")
    go(reds(c,[XR[0],mine,XR[1]]),"rows, three"); go(reds(c,XR+[mine]),"rows, six"); 
for x in ([hi],[lo,hi],[hi,lo],[hi,hi],[no,hi,no],[lo],[]):
    for p,r,kw in OP:
        c=sp(d,x,**kw)
        for l in ([mine,(p,r)],[(p,r),mine],[(p,r),mine,XR[2]],[(p,d),(p,r),mine]): go(reds(c,l),"each purpose beside ours")
        go(reds(c,[(p,r)]),"one redeemer, not ours (impossible)")
    for n in (7,40): go(reds(sp(d,x),[(C(1,ref(9,i)),I(0)) for i in range(n)]+[mine]),"many redeemers")
    for q in (0,-1,1):
        for p,r in XR: go(reds(sp(D0(q=q),x),[(p,r),mine]),"two redeemers, amount 0, -1, 1")
    for k in range(21): go(ctx(SPEND(me,some(d)),REDS([own(d)],[hi],d,SPEND(me,some(d)))[k],[own(d)],x),"any redeemer")
# 3: amounts, tokens, what follows the value
for q in BIG+[49,50,51]:
    for p,n in itertools.product((b"",b"\0",P0,P1,P2,P3,P1[:27],P1+b"\x55",P1+b"\x55"*5),NM+[b"t"*33,b"token"+b"x"*40]):
        for tk in ([],[tok],[(a,b,k+1) for k,(a,b) in enumerate(itertools.product((P0,P1,P2,P3),NM))]):
            e=D0(p,n,q); g=out(mk,val(2*10**6,tk)); go(sp(e,[g]),"amounts, policies, names",q in (0,-1,1,50,1<<64,1<<128,2)); 
            if q in (0,-1,1,50): go(reds(sp(e,[g]),[mine,XR[0]]),"the same, two redeemers",q==0)
for q in (0,1,2*10**6,2*10**6+1,-5): 
    for x in ([nt,hi],[nt],[hi]): go(sp(D0(b"",b"",q),x),"ADA asked")
for dt,rs in itertools.product(ODAT(d)+[C(2,hi.v[1][1]),C(2,val(9**9,[(P1,b"token",99)])),C(2,L([hi.v[1][1]])),C(2,M([]))],(NO,some(B(P3)),some(B(OWN)))):
    for v,a in itertools.product((49,50),(mk,ME[0])):
        g=out(a,val(2*10**6,[(P1,b"token",v)]),dt,rs)
        for x in ([g],[g,hi],[lo,g]): go(sp(d,x),"what follows the value"); go(reds(sp(d,x),[mine,XR[1]]),"the same, two redeemers"); go(reds(sp(d,x),[XR[1],mine]),"the same, two redeemers")
# 4: the first round again
for a,b,rs in itertools.product(ME,NEAR,(NO,some(B(P3)))):
    for q in (49,50,51): go(sp(D0(m=a),[out(b,val(2*10**6,[(P1,b"token",q)]),C(0),rs)]),"address x address")
for (inf,kw),k in itertools.product(OTHER,range(21)):
    r=REDS([own(d)],[hi],d,inf)[k]
    for x in ([hi],[]): go(ctx(inf,r,[(ref(3),out(key("w"),val(9*10**6),C(2,d)))],x,**kw),"other purposes, alone",k%4==0)
    go(ctx(inf,r,[own(d)],[hi],reds=[(C(1,me),r)],**kw),"another purpose beside a spend",k<2)
for dt,inf in ((C(2,d),some(d)),(C(1,B(h32("d"))),some(d)),(C(1,B(h32("d"))),NO),(C(0),NO)):
    for rs in (NO,some(B(OWN))): go(ctx(SPEND(me,inf),I(0),[(me,out(scr(OWN),val(2*10**6,[tok]),dt,rs))],[hi]),"datum of our coin")
for i,j,s in itertools.product((0,1,2),(0,1,2),(0,1)):
    ins=[own(d)]+[(ref(1+k),out(key("w"),val(5*10**6))) for k in range(i)]+[(ref(100,1+k),out(scr(OWN) if s else key("w"),val(5*10**6),C(2,d))) for k in range(j)]
    go(ctx(SPEND(me,some(d)),I(0),ins,[hi],reds=[(C(1,ref(100,1+k)),I(0)) for k in range(j)] if s else []),"place of our coin, two locks")
r=random.Random(f"6230 {seed}")
for i in range(N): go(pay("swap",r),"random",i<2500)
print("group: contexts, allowed, differences"); [print(f"  {g:34}",*t) for g,t in tot.items()]; print("total",*[sum(t[i] for t in tot.values()) for i in range(3)])
for m in MM: print(f"  mutant {m[0]:50}","caught, first by: "+m[5] if m[2] else "MISSED",f"| right ones it allows: {m[4]}, looked at {m[3]}")
print("impossible on the ledger, notes: an output with 1, 2, 3, 5 fields")
for k in (1,2,3,5): c=sp(d,[hi]); t=list(c.v[1][0].v[1]); t[2]=L([C(0,*(hi.v[1]+[I(0)])[:k])]); c=C(0,C(0,*t),*c.v[1][1:]); print("  fields",k,"one redeemer",ans(REFP,c)[0],ans(OURS,c)[0],"two",ans(REFP,reds(c,[mine,XR[0]]))[0],ans(OURS,reds(c,[mine,XR[0]]))[0])
print("budget, % of 16.5M mem and 10G cpu: organiser, ours"); last=(P3,b"token",50); d=D0(P3); ok=out(mk,val(5*10**6,[last]))
many=lambda k:[(P0,(i.to_bytes(1,"big") if i<256 else (i-256).to_bytes(2,"big")),1) for i in range(k)]; pols=lambda k:[(i.to_bytes(2,"big")*14,b"",1) for i in range(1,k+1)]; o=lambda *t:out(mk,val(10**6,list(t)))
for t,x in (("440 to the maker, ADA only, last right",[o()]*439+[ok]),("440 elsewhere, last right",[out(key("zz"),val(10**6))]*439+[ok]),("225 of one token",[o((P0,b"",1))]*224+[ok]),("3 values of 1,250 tokens",[o(*many(1250))]*2+[out(mk,val(5*10**6,many(1250)+[last]))]),("3 values of 145 policies",[o(*pols(145))]*2+[ok]),("60 values of 60 tokens",[o(*many(60))]*59+[ok])):
    c=sp(d,x); W.write(f"swap 1 {cbor(c).hex()}\n"); print(f"  {t:42}",*[f"{s} {m/16.5e4:.1f} {u/1e8:.1f}  " for s,m,u in (ans(REFP,c),ans(OURS,c))])
