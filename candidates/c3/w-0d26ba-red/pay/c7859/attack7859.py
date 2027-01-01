"""attack7859.py [N] [SEED]: counter best-7859.src against ours.hex. Rows of outputs, redeemer grids, N random, mutants, budget. cases.txt for scalus.mjs."""
import sys; from pathlib import Path
N=int(sys.argv[1]) if len(sys.argv)>1 else 6000; seed=sys.argv[2] if len(sys.argv)>2 else "a"; sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from attack import *; import tohex
HERE=Path(__file__).resolve().parent; F=T/"counter/best-7859.src"; TXT=re.sub(r"\s+"," ",F.read_text()).strip(); hx=tohex.tohex(F.read_text()); (HERE/"counter-7859.hex").write_text(hx)
print("sha256 of the hex text, no newline:",hashlib.sha256(hx.encode()).hexdigest(),len(hx)//2,"bytes with the CBOR head"); REFP=Program(T/"counter/ours.hex"); OURS=Program(HERE/"counter-7859.hex")
MAP="[#unMapData [#headList [#dropList 8 T]]]"; CL=f"(case {MAP} (\\ _ #chooseList))"; IF="(case D [#ifThenElse [#equalsData v val]])"; X=f"[J {CL} {IF}]"; HD="(\\ h _ h)"; EQ="[#equalsData a key] [z z]"; SUB=f"[#subtractInteger [#unIData {X}] [#unIData n]] error [G unit]"
CRED=lambda x:f"(case (case [#unConstrData {x}] (\\ _ f f)) (\\ h _ h))"
ADA=lambda x:f"(case [#unMapData {x}] (\\ p _ (case p (\\ _ b b))))"
MS=[("no redeemers check",CL,HD),("map pick made, its element unused",X,f"[(\\ y [J {HD} {IF}]) {X}]"),("one or two redeemers",CL,f"(case {MAP} (\\ _ q (case q (\\ _ #chooseList) [#chooseList nil])))"),
 ("no value check",IF,"[#headList D]"),("value pick made, its element unused",IF,f"[(\\ y [#headList D]) {IF}]"),("both picks unused",X,f"[J {HD} [#headList D]]"),("only the value's ADA compared","[#equalsData v val]",f"[#equalsData {ADA('v')} {ADA('val')}]"),
 ("n+1 or n+2","error [G unit])","error [G unit] [G unit])"),("n or n+1","error [G unit])","[G unit] [G unit])"),("n+1 or n+3","error [G unit])","error [G unit] error [G unit])"),
 ("a second output to us allowed","[G unit]","(\\ _ unit)"),("only the next output looked at for a second","[G unit]","(\\ l (case l (\\ x y [G unit [#mkCons x nil]]) unit))"),
 ("the first coin taken for ours","[W (case q (\\ _ #headList))","[W [J (\\ g V [#constrData 1 [#mkCons (case [#unListData ins] (\\ i _ [J (\\ h _ h) i])) V]]) (case q (\\ _ #headList))]"),
 ("both searches compare the first field only","[#equalsData a key]",f"[#equalsData {CRED('a')} {CRED('key')}]")]
MM=[]
def mut(name,s): (HERE/"m.src").write_text(s); MM.append([name,Program(HERE/"m.src"),0,0,0])
for name,a,b in MS:
    assert TXT.count(a)==1,(name,TXT.count(a)); mut(name,TXT.replace(a,b))
for k,pn in ((0,"mint"),(2,"withdrawal"),(3,"certificate"),(4,"vote"),(5,"proposal")):
    br=" ".join("unit" if i==k else "[P c]" for i in range(6)); mut("opens for any "+pn,f"[(\\ P (\\ c (case (case [#unConstrData (case (case [#unConstrData c] (\\ _ f f)) (\\ _ x (case x (\\ _ #headList))))] (\\ g _ g)) {br}))) {TXT}]")
W=open(HERE/"cases.txt","w"); tot={}; seen=set()
def go(c,g,keep=True):
    k=cbor(c)
    if k in seen: return
    seen.add(k); a,b=ans(REFP,c),ans(OURS,c); t=tot.setdefault(g,[0,0,0]); t[0]+=1; t[1]+=a[0]==1
    if a[0]!=b[0]: t[2]+=1; print("DIFFERENT",g,a,b,k.hex()[:3000])
    if keep or a[0]!=b[0]: W.write(f"counter {a[0]} {k.hex()}\n")
    for m in MM if "impossible" not in g else ():
        if m[2]<3 or not m[4] and m[3]<9000:
            m[3]+=1; x=ans(m[1],c)[0]
            if x!=a[0]:
                m[2]+=1
                if m[2]==1: m.append(g)
            elif x==1: m[4]+=1
def tx_(c,i,v): f=list(c.v[1][0].v[1]); f[i]=v; return C(0,C(0,*f),*c.v[1][1:])
reds=lambda c,l:tx_(c,9,M(l))
me=ref(100); tok=(P1,b"token",50); Q=2*10**6; mine=(C(1,me),I(0)); A=scr(OWN,SK("s")); V=val(Q,[tok,(P2,b"",7)]); d=I(4); N1=C(2,I(5))
own=lambda d=d,a=A,v=V,dt=None,r=NO:(me,out(a,v,dt or C(2,d),r)); G=out(A,V,N1)
def sp(outs,d=d,a=A,v=V,inp=None,**k):
    """the outputs exactly as given; the wallet input that pays is made by ctx, any change it adds is dropped"""
    return tx_(ctx(SPEND(me,some(d)),I(0),inp or [own(d,a,v)],list(outs),**k),2,L(outs))
badv=[val(Q+1,[tok,(P2,b"",7)]),val(Q-1,[tok,(P2,b"",7)]),val(Q,[tok]),val(Q,[(P1,b"token",49),(P2,b"",7)]),val(Q,[(P1,b"token",51),(P2,b"",7)]),val(Q,[(P1,b"tokeo",50),(P2,b"",7)]),val(Q,[tok,(P2,b"",7),(P3,b"",1)]),val(Q,[tok,(P2,b"\0",7)]),val(Q,[tok,(P3,b"",7)]),val(Q),val(Q,[tok,(P2,b"",7),(P1,b"",1)])]
badd=[C(0),C(1,B(h32("5"))),C(1,B(hashlib.blake2b(cbor(I(5)),digest_size=32).digest())),C(2,I(4)),C(2,I(6)),C(2,I(7)),C(2,I(-1)),C(2,I(-5)),C(2,B(b"\5")),C(2,B(b"")),C(2,L([])),C(2,L([I(5)])),C(2,C(0,I(5))),C(2,C(2,I(5))),C(2,C(0)),C(2,C(1)),C(2,M([])),C(2,M([(I(5),I(5))])),C(2,L([I(5),NO])),C(2,C(0,I(5),I(5)))]
badd+=[C(2,I(5+s*(1<<k))) for s in (1,-1) for k in (31,32,63,64,128,300)]
FAR=[scr(OWN),scr(OWN,SK("t")),scr(OWN,SS("s")),scr(OWN,PT(5,1,0)),C(0,C(0,B(OWN)),SK("s")),key("mk"),scr(P1,SK("s"))]; RS=[some(B(OWN)),some(B(P3))]
bv,bd,far=out(A,badv[2],N1),out(A,V,C(2,I(4))),out(FAR[0],V,N1); nd=out(A,V); pool=(G,bv,bd,nd,far)
rows=[list(x) for k in range(4) for x in itertools.product(pool,repeat=k)]; OP=[(i,I(0),kw) for i,kw in OTHER]+[(p,r,{}) for p,r in XR]
def two(c,g,l=XR,keep=True):
    for p,r in l: go(reds(c,[mine,(p,r)]),g,keep); go(reds(c,[(p,r),mine]),g,keep)
for x in rows:
    c=sp(x); go(c,"rows, one redeemer"); go(reds(c,[]),"rows, no redeemers (impossible)"); two(c,"rows, two redeemers"); go(reds(c,[XR[0],mine,XR[1]]),"rows, three"); go(reds(c,XR+[mine]),"rows, six")
# the new coin with every value, datum and reference script; with others elsewhere; with one and two redeemers
for v,dt,rs in itertools.product([V]+badv,[N1]+badd,[NO]+RS):
    if v is not V and dt is not N1 and rs is not NO: continue
    g=out(A,v,dt,rs); c=sp([g]); go(c,"value x datum x script"); go(reds(c,[mine,XR[0]]),"the same, two redeemers"); go(reds(c,[XR[2],mine]),"the same, two redeemers"); go(sp([far,g,far]),"the same, others round it",v is V)
    go(sp([g,G]),"a second output to us, after"); go(sp([G,g]),"a second output to us, before"); go(sp([G,far,far,g]),"a second output to us, later",v is V)
for x in ([G],[far,G],[G,far],[G,G],[bv],[bd],[nd],[]):
    for p,r,kw in OP:
        c=sp(x,**kw)
        for l in ([mine,(p,r)],[(p,r),mine],[(p,r),mine,XR[2]],[(p,d),(p,r),mine]): go(reds(c,l),"each purpose beside ours")
        go(reds(c,[(p,r)]),"one redeemer, not ours (impossible)")
    for n in (7,40): go(reds(sp(x),[(C(1,ref(9,i)),I(0)) for i in range(n)]+[mine]),"many redeemers"); go(reds(sp(x),[mine]+[(C(1,ref(109,i)),I(0)) for i in range(n)]),"many redeemers")
    for k in range(21): go(tx_(ctx(SPEND(me,some(d)),REDS([own()],[G],d,SPEND(me,some(d)))[k],[own()],x),2,L(x)),"any redeemer")
for a,b in itertools.product([A]+FAR[:4],[A]+FAR): go(sp([out(b,V,N1)],a=a),"address x address"); go(sp([out(b,V,N1),out(a,V,N1)],a=a),"address x address")
for n0 in BIG+[-2,3,255]:
    for k in [0,1,2,3,-1,1+(1<<31),1+(1<<32),1+(1<<63),1+(1<<64),1+(1<<128),1-(1<<32),1-(1<<64),1-(1<<63)]: c=sp([out(A,V,C(2,I(n0+k)))],d=I(n0)); go(c,"count + k"); go(reds(c,[mine,XR[0]]),"count + k, two redeemers")
for bd_ in (B(b"\4"),C(0,I(4)),L([I(4)]),M([]),C(0)): go(sp([G],d=bd_),"our datum not a number"); go(sp([out(A,V,C(2,bd_))],d=bd_),"our datum not a number")
for (inf,kw),k in itertools.product(OTHER,range(21)):
    r=REDS([own()],[G],d,inf)[k]
    for x in ([G],[]): go(ctx(inf,r,[(ref(3),out(key("w"),val(9*10**6),C(2,d)))],x,**kw),"other purposes, alone",k%4==0)
    go(ctx(inf,r,[own()],[G],reds=[(C(1,me),r)],**kw),"another purpose beside a spend",k<2)
for dt,inf in ((C(2,d),some(d)),(C(1,B(h32("d"))),some(d)),(C(1,B(h32("d"))),NO),(C(0),NO)):
    for rs in [NO]+RS: go(tx_(ctx(SPEND(me,inf),I(0),[own(dt=dt,r=rs)],[G]),2,L([G])),"datum of our coin")
for i,j,s in itertools.product((0,1,3),(0,1,2),(0,1,2)):   # other coins before ours, then the same transaction's other outputs: a wallet's, a lock's without and with its redeemer
    ins=[own()]+[(ref(1+k),out(key("w"),val(5*10**6),C(2,I(8)))) for k in range(i)]+[(ref(100,1+k),out(A if s else key("w"),badv[k],C(2,I(9)))) for k in range(j)]
    for x in ([G],[far,G],[G,out(A,badv[0],C(2,I(10)))]): c=sp(x,inp=ins); go(reds(c,[mine]+[(C(1,ref(100,1+k)),I(0)) for k in range(j)]) if s==2 else c,"several locks" if s==2 else "several of our coins, one redeemer (impossible)" if s and j else "place of our coin")
r=random.Random(f"7859 {seed}")
for i in range(N): go(count(r),"random",i<2500)
print("group: contexts, allowed, differences"); [print(f"  {g:50}",*t) for g,t in tot.items()]; print("total",*[sum(t[i] for t in tot.values()) for i in range(3)])
for m in MM: print(f"  mutant {m[0]:50}","caught, first by: "+m[5] if m[2] else "MISSED",f"| right ones it allows: {m[4]}, looked at {m[3]}")
print("budget, % of 16.5M mem and 10G cpu: organiser, ours"); f1=out(FAR[0],val(10**6)); many=[(P0,(i.to_bytes(1,"big") if i<256 else (i-256).to_bytes(2,"big")),1) for i in range(1250)]; BV=val(Q,many)
w=lambda n:[(C(0,B(bytes([1])+i.to_bytes(31,"big")),I(0)),out(key("w"),val(Q))) for i in range(n)]
for t,c in (("440 outputs elsewhere, ours last",sp([f1]*439+[G])),("440 outputs elsewhere, ours first",sp([G]+[f1]*439)),("440 inputs, ours last",sp([G],inp=w(439)+[own()])),("200 and 200",sp([f1]*200+[G],inp=w(200)+[own()])),("a value of 1,250 tokens",sp([f1]*100+[out(A,BV,N1)],v=BV))):
    W.write(f"counter 1 {cbor(c).hex()}\n"); print(f"  {t:42}",*[f"{s} {m/16.5e4:.1f} {u/1e8:.1f}  " for s,m,u in (ans(REFP,c),ans(OURS,c))])
