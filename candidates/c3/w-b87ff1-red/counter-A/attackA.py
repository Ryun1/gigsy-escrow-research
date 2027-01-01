"""attackA.py N SEED CASES: counter-A against ours.hex. The groups of ../w-0d26ba-red/pay/c7775/attack7775.py, then "new:" rows for this design, 35 mutants, budget. CASES is the file for scalus.mjs: big, keep it out of the repo."""
import sys; from pathlib import Path
N=int(sys.argv[1]) if len(sys.argv)>1 else 6000; seed=sys.argv[2] if len(sys.argv)>2 else "a"; CASES=sys.argv[3]; sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'w-0d26ba-red/pay'))
from attack import *; import tohex
HERE=Path(__file__).resolve().parent; F=HERE/"counter-A.src"; TXT=re.sub(r"\s+"," ",F.read_text()).strip(); hx=tohex.tohex(F.read_text()); (HERE/"counter-A.hex").write_text(hx)
print("sha256 of the hex text, no newline:",hashlib.sha256(hx.encode()).hexdigest(),len(hx)//2,"bytes with the CBOR head"); REFP=Program(T/"counter/ours.hex"); OURS=Program(HERE/"counter-A.hex")
MAP="[#unMapData [#headList [#dropList 8 T]]]"; PICK=f"(case {MAP} (\\ _ #chooseList))"; X=f"(case V {PICK})"; OKV=f"[#equalsData w {X}] error #headList)"; K0="(\\ _ _ S)"; SRCH="[S (\\ _ _ S) [#unListData (case T (\\ _ #headList))]]"; OUTS="[#unListData (case T (\\ _ #headList))]"
MISS="(\\ _ [z z])"; EQ="[#equalsData key a]"; END="[#unIData n]] error unit)"; FST="(\\ _ #headList))] [#unIData n]]"; SUB="(case [#subtractInteger"; ME_="(case [#tailList q] W)"; N1_="[#iData [#addInteger 1 [#unIData n]]]"
CRED=lambda x:f"(case (case [#unConstrData {x}] (\\ _ f f)) (\\ h _ h))"; ADA=lambda x:f"(case [#unMapData {x}] (\\ p _ (case p (\\ _ b b))))"; FL=lambda x:f"(case [#unConstrData {x}] (\\ _ f f))"
OWN_=FL("[#headList r]"); OA=f"[#headList {OWN_}]"; OV=f"(case [#tailList {OWN_}] {PICK})"; HERE_=f"[#equalsData [#headList {FL('o')}] {OA}]"; VO="[#headList [#tailList FO]]".replace("FO",FL("o"))
# another search altogether: x is what was found so far (nil: nothing), HIT says what a match does
def own_search(hit,fin=f"(case [#equalsData [#headList [#tailList x]] {OV}] error [#headList [#tailList [#tailList x]]])"): return f"[(\\ s [s s {OUTS} nil]) (\\ s l x (case l (\\ o t (case {HERE_} [s s t x] {hit})) {fin}))]"
SET=f"[s s t {FL('o')}]"; IFSET=lambda y:f"(case x (\\ _ _ {y}) {SET})"
GOOD=f"[#constrData 0 [#mkCons {OA} [#mkCons [#headList [#tailList {OWN_}]] [#mkCons [#constrData 2 [#mkCons {N1_} nil]] [#mkCons [#constrData 1 nil] nil]]]]]"
MS=[("CONTROL another search, all checks kept",SRCH,own_search(IFSET("error"))),
 ("no redeemers check",PICK,f"(case {MAP} (\\ _ q h t h))"),("one or two redeemers",PICK,f"(case {MAP} (\\ _ q (case q (\\ _ y [#chooseList y]) [#chooseList nil])))"),("one or three redeemers",PICK,f"(case {MAP} (\\ _ q (case q (\\ _ y (case y (\\ _ u [#chooseList u]) error)) [#chooseList nil])))"),("redeemers not looked at",PICK,"(\\ h t h)"),
 ("pick made from the datums",MAP,"[#unMapData [#headList [#dropList 9 T]]]"),("pick made from the withdrawals",MAP,"[#unMapData [#headList [#dropList 5 T]]]"),("pick made from the mint",MAP,"[#unMapData [#headList [#dropList 3 T]]]"),
 ("no value check at all","(case "+OKV,"#headList"),("no value check, redeemers kept",OKV,f"[#equalsData {X} {X}] error #headList)"),("only the value's ADA",OKV,f"[#equalsData {ADA('w')} {ADA(X)}] error #headList)"),("a different value opens too",OKV,OKV.replace("error #headList","#headList #headList")),("only a different value opens",OKV,OKV.replace("error #headList","#headList error")),
 ("value compared with the new datum's place","(\\ w (case "+OKV,f"(\\ w d [(case [#equalsData [#headList d] {X}] error #headList) d]"),("value compared with our datum's place",X,"[#headList [#tailList V]]"),("our value read from the next input",("(\\ n _ _ r _ ","(case r W)])]"),("(\\ n _ _ r r2 ","(case r2 (\\ c _ (case [J (\\ _ y y) c] W)) (case r W))])]")),
 ("the new datum read from the script's place",OKV,OKV.replace("#headList)","(\\ d [#headList [#tailList d]]))")),("the first match wins",K0,"(\\ _ _ x t [S x nil])"),("the last match wins",SRCH,own_search(SET)),
 ("a second match with the same value allowed",SRCH,own_search(IFSET(f"(case [#equalsData {VO} [#headList [#tailList x]]] error [s s t x])"))),("a second match with another value allowed",SRCH,own_search(IFSET(f"(case [#equalsData {VO} [#headList [#tailList x]]] [s s t x] error)"))),
 ("a second match, the same output whole, allowed",SRCH,own_search(IFSET(f"(case [#equalsData o [#constrData 0 x]] error [s s t x])"))),("a second match without a datum allowed",SRCH,own_search(IFSET(f"(case [#equalsData [#headList [#tailList [#tailList {FL('o')}]]] (data d87980)] error [s s t x])"))),("a second match with a script allowed",SRCH,own_search(IFSET(f"(case [#equalsData [#headList [#tailList [#tailList [#tailList {FL('o')}]]]] (data d87a80)] [s s t x] error)"))),
 ("a match with another value isn't counted",SRCH,own_search(f"(case [#equalsData {VO} {OV}] [s s t x] {IFSET('error')})")),("three matches allowed, not two",K0,"(\\ _ _ x t [S (\\ _ _ y u [S (\\ _ _ y2 u2 [S x u2]) u]) t])" if 0 else "(\\ _ _ x t [(\\ s [s s t 0]) (\\ s l c (case l (\\ o m (case HH [s s m c] [s s m [#addInteger 1 c]])) (case c [S x nil] error [S x nil])))])".replace("HH",f"[#equalsData [#headList {FL('o')}] {OA}]")),
 ("the next output isn't looked at",K0,"(\\ _ _ x t (case t (\\ _ u [S x u]) [S x t]))"),("only the next output looked at",K0,"(\\ _ _ x t (case t (\\ g _ [S x [#mkCons g nil]]) [S x t]))"),("the last output isn't looked at",K0,"(\\ _ _ x t [S x [(\\ s [s s t]) (\\ s l (case l (\\ g m (case m (\\ _ _ [#mkCons g [s s m]]) nil)) nil))]])"),
 ("no output at our address accepted",OUTS,f"[(\\ s [s s {OUTS}]) (\\ s l (case l (\\ o t (case {HERE_} [#mkCons o [s s t]] l)) [#mkCons {GOOD} nil]))]"),
 ("n+1 or n+2",END,"[#unIData n]] error unit unit)"),("n or n+1",END,"[#unIData n]] unit unit)"),("n+1 or n+3",END,"[#unIData n]] error unit error unit)"),("n+1 or n-1",(SUB,END),("[(\\ d (case [#multiplyInteger d d] error unit)) [#subtractInteger","[#unIData n]]]")),
 ("n+1 modulo 2^64",(SUB,END),("(case [#modInteger [#subtractInteger","[#unIData n]] 18446744073709551616] error unit)")),("n+1 modulo 2^32",(SUB,END),("(case [#modInteger [#subtractInteger","[#unIData n]] 4294967296] error unit)")),
 ("no datum accepted",FST,f"(\\ g f (case g {N1_} [#headList f] [#headList f])))] [#unIData n]]"),("any datum hash accepted",FST,f"(\\ g f (case g [#headList f] {N1_} [#headList f])))] [#unIData n]]"),("a list round the number accepted",FST,"(\\ g f [(\\ d (case [#chooseData d 0 0 1 0 0] d (case [#unListData d] (\\ h _ h)))) [#headList f]]))] [#unIData n]]"),
 ("a reference script refused",OKV,OKV.replace("#headList)","(\\ d (case [#equalsData [#headList [#tailList d]] (data d87a80)] error [#headList d])))")),
 ("a miss is an error",MISS,"error"),("a miss ends the search",MISS,"(\\ _ _ [z z nil])"),("a miss drops the next one too",MISS,"(\\ _ l (case l (\\ _ t [z z t]) [z z l]))"),
 ("the first coin taken for ours",ME_,"(case [#tailList q] (\\ i _ [W [J (\\ g V [#constrData 1 [#mkCons (case [#unListData ins] (\\ c _ [J (\\ h _ h) c])) V]]) i] nil]))"),("both searches compare the first field only",EQ,f"[#equalsData {CRED('key')} {CRED('a')}]")]
MM=[]
def mut(name,s): (HERE/"m.src").write_text(s); MM.append([name,Program(HERE/"m.src"),0,0,0])
for name,a,b in MS:
    s=TXT
    for x,y in ([(a,b)] if isinstance(a,str) else list(zip(a,b))): assert s.count(x)==1,(name,x,s.count(x)); s=s.replace(x,y)
    try: mut(name,s)
    except Exception as e: sys.exit(f'{name}: {e!r}')
for k,pn in ((0,"mint"),(2,"withdrawal"),(3,"certificate"),(4,"vote"),(5,"proposal")):
    br=" ".join("unit" if i==k else "[P c]" for i in range(6)); mut("opens for any "+pn,f"[(\\ P (\\ c (case (case [#unConstrData (case (case [#unConstrData c] (\\ _ f f)) (\\ _ x (case x (\\ _ #headList))))] (\\ g _ g)) {br}))) {TXT}]")
W=open(CASES,"w"); RAT=[0,0]; tot={}; seen=set()
def go(c,g,keep=True):
    k=cbor(c)
    if k in seen: return
    seen.add(k); a,b=ans(REFP,c),ans(OURS,c); t=tot.setdefault(g,[0,0,0]); t[0]+=1; t[1]+=a[0]==1
    if a[0]==1 and b[0]:
        if b[1]>a[1] or b[2]>a[2]: print("DEARER",g,a,b)
        RAT[0]=max(RAT[0],b[1]/a[1]); RAT[1]=max(RAT[1],b[2]/a[2])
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
# what stays on the stack: misses of every kind before and after ours, and a second output to us next to it, later or last
MISS=[out(a,v,dt,rs) for a,v in ((scr(OWN),V),(key("w"),val(Q)),(key("w",SK("s")),val(Q,[tok])),(key("w",PT(5,1,0)),val(Q))) for dt in (C(0),C(1,B(h32("m"))),C(2,I(5)),C(2,L([I(5)])),C(2,C(1)),C(2,M([]))) for rs in (NO,RS[0])]
for a in (A,scr(OWN),scr(OWN,SS("s")),scr(OWN,PT(5,1,0))):
    good=[out(a,V,N1,rs) for rs in [NO]+RS]; ms=[m for m in MISS if cbor(m.v[1][0])!=cbor(a)]
    for i,j in itertools.product((0,1,2,3,10,40),repeat=2):
        for t in range(3):
            g=good[t]; pre=[ms[(7*t+5*k+i)%len(ms)] for k in range(i)]; post=[ms[(3*t+k+j)%len(ms)] for k in range(j)]; x=pre+[g]+post; c=sp(x,a=a); go(c,"stack: misses before and after"); two(c,"stack: the same, two redeemers",XR[t:t+1],i+j<9)
            go(sp(pre+post,a=a),"stack: only misses",i+j<9)
            for z in (g,out(a,badv[2],N1),out(a,V),out(a,V,badd[1]),out(a,V,C(2,I(4))),out(a,val(Q),C(0),RS[0])):
                for at in sorted({i,i+1,len(x),0,(i+1+len(x))//2}): go(sp(x[:at]+[z]+x[at:],a=a),"stack: a second output to us",i+j<9)
for m in MISS:
    for x in ([m],[m,G],[G,m],[m,m,G,m,m]): go(sp(x),"stack: each miss")
for x in itertools.product(pool,repeat=4): go(sp(list(x)),"stack: rows of four",False)
kinds=[(dt,rs) for dt in (C(0),C(1,B(h32("m"))),C(2,I(5)),C(2,d)) for rs in (NO,RS[0])]
for i,j,same,(dt,rs) in itertools.product((0,1,2,6),(0,1,2,6),(0,1,2),kinds):
    # coins before and after ours: other ids, or ours with a lower or higher index; same == 2 puts them at our address
    o1=out(A if same==2 else key("w"),V,dt,rs); mid=(ref(100,10),own()[1]); ins=[((ref(1+k) if not same else ref(100,k)),o1) for k in range(i)]+[mid]+[((ref(101+k) if not same else ref(100,11+k)),o1) for k in range(j)]
    c0=ctx(SPEND(mid[0],some(d)),I(0),ins,[G]); lock=same==2 and i+j>0
    for x in ([G],[far,G],[G,far],[far],[G,G],[bv]):
        c=tx_(c0,2,L(x)); go(c,"stack: coins at our address, one redeemer (impossible)" if lock else "stack: other coins",len(x)==1)
        go(reds(c,[(C(1,q),I(0)) for q,_ in ins] if lock else [XR[0],mine]),"stack: other coins, more redeemers",len(x)==1)
for x in ([G],[],[G,G]):
    c=sp(x)
    for ii in ([],[(ref(3),own()[1])],[(ref(100,1),own()[1]),(ref(3),out(key("w"),V))]): go(tx_(c,0,L([C(0,*q) for q in ii])),"stack: our coin isn't there (impossible)")
    for inf in (C(1,me),C(1,me,NO),C(1,me,some(d),I(0)),C(1,me,C(0)),C(0,me),C(0,me,some(d)),C(1)): go(C(0,*c.v[1][:2],inf),"stack: an info with other fields (impossible)" if cbor(inf)!=cbor(C(1,me,NO)) else "stack: no datum")
# new: rows of up to five with matches anywhere, one to three redeemers
bvS=out(A,badv[0],C(2,L([I(5)])),RS[0]); GS=out(A,V,N1,RS[0]); odd=out(A,V,C(2,C(0,I(5))),RS[1]); fl=out(FAR[1],V,C(2,I(5)),RS[0]); p2=(G,GS,bvS,odd,nd,far,fl)
for k in (1,2,3,4):
    for x in itertools.product(p2,repeat=k): c=sp(list(x)); go(c,"new: rows of matches",k<4); k<4 and go(reds(c,[mine,XR[2]]),"new: rows, two redeemers",k<3); k<3 and go(reds(c,[XR[0],mine,XR[2]]),"new: rows, three redeemers")
for at in itertools.combinations(range(9),2):
    for z in (G,GS,bvS,odd,nd,out(A,V,C(1,B(h32("5"))))): x=[far]*9; x[at[0]]=G; x[at[1]]=z; go(sp(x),"new: two matches in nine"); x=[far]*9; x[at[0]]=z; x[at[1]]=G; go(sp(x),"new: two matches in nine")
for at in itertools.combinations(range(7),3): x=[fl]*7; [x.__setitem__(i,G) for i in at]; go(sp(x),"new: three matches")
# every odd datum with one, two, three redeemers, with and without a script, in first, middle and last place
for dt,rs,pre,post in itertools.product([N1]+badd,[NO]+RS,(0,2),(0,2)):
    c=sp([far]*pre+[out(A,V,dt,rs)]+[fl]*post); go(c,"new: datum x script x place"); go(reds(c,[mine,XR[1]]),"new: the same, two"); go(reds(c,[XR[1],mine,XR[4]]),"new: the same, three")
for k in (64,65,1000,20000,100000):
    for s in (1,-1):
        for z in (0,1,2): go(sp([out(A,V,C(2,I(s*(1<<k)+z)))],d=I(s*(1<<k))),"new: huge numbers")
# new for A: rows where every match has its own value, datum and script, and neighbours at our address with their own values
ma=[out(A,v,dt,rs) for v,dt,rs in ((V,N1,NO),(V,N1,RS[1]),(V,C(0),NO),(V,C(2,I(4)),RS[0]),(badv[3],N1,NO),(badv[3],C(0),RS[0]),(badv[0],C(2,I(6)),NO),(V,C(1,B(h32("5"))),NO))]
for k in (2,3):
    for x in itertools.product(ma,repeat=k): go(sp(list(x)),"A: two or three matches, all kinds"); k<3 and go(sp([far,x[0],fl,far,x[1],far]),"A: two matches, all kinds, spread")
for x in ma: go(sp([x]*4),"A: four equal matches"); go(sp([far,x]*4),"A: four equal matches")
for i,j,vi in itertools.product((0,1,2),(0,1,2),range(3)):
    nb=[badv[2],badv[0],V][vi]; ins=[(ref(100,k),out(A,nb,C(2,I(7+k)))) for k in range(i)]+[(ref(100,10),own()[1])]+[(ref(100,11+k),out(A,nb,C(2,I(7+k)))) for k in range(j)]; m2=(C(1,ref(100,10)),I(0))
    c0=ctx(SPEND(ref(100,10),some(d)),I(0),ins,[G])
    for x in ([G],[out(A,nb,N1)],[out(A,nb,C(2,I(8)))],[G,out(A,nb,C(2,I(8)))],[out(A,nb,C(2,I(8))),G],[],[far]):
        c=tx_(c0,2,L(x)); go(c,"A: neighbours at our address, one redeemer (impossible)" if i+j else "A: neighbours, none"); go(reds(c,[(C(1,q),I(0)) for q,_ in ins]),"A: neighbours at our address")
    ins=[(q,o if q.v[1][1].v==10 else out(key("w"),o.v[1][1],o.v[1][2])) for q,o in ins]; c0=ctx(SPEND(ref(100,10),some(d)),I(0),ins,[G])
    for x in ([G],[out(A,nb,N1)],[out(A,nb,C(2,I(8)))],[G,out(key("w"),nb)],[out(key("w"),nb,N1),G]): go(tx_(c0,2,L(x)),"A: wallets' neighbours with other values")
for dt in ([(B(h32("x")),I(3))],[(B(h32("x")),I(3)),(B(h32("y")),I(4))]):
    for x in ([G],[bv],[G,G]):
        for l in ([mine],[mine,XR[0]],[XR[1],mine]): go(tx_(tx_(sp(x),10,M(dt)),9,M(l)),"A: datums beside one or two redeemers"); go(tx_(tx_(sp(x),6,M([(C(0,B(h28("s"))),I(1))]*len(dt[:1]))),9,M(l)),"A: a withdrawal beside one or two redeemers")
r=random.Random(f"multi {seed}"); al=[G,GS,bvS,odd,nd,bv,bd,far,fl]+MISS 
for i in range(N//3):
    x=[r.choice(al) for _ in range(r.choice((0,1,2,3,5,8)))]; r.random()<.7 and x.insert(r.randrange(len(x)+1),r.choice((G,GS))); 
    if r.random()<.5: x=[o for o in x if cbor(o.v[1][0])!=cbor(A)]; x.insert(r.randrange(len(x)+1),r.choice((G,GS,G,GS,bv,odd)))
    q=[mine]+r.sample(XR,r.choice((0,0,0,1,2))); r.shuffle(q); ins=[own()]+[(ref(r.choice((1,2,100,150)),r.randrange(1,40)),out(key("w"),val(Q),r.choice((C(0),C(2,d))))) for _ in range(r.choice((0,0,1,3)))]
    ins=list({cbor(a):(a,b) for a,b in ins[::-1]}.values()); go(reds(sp(x,inp=ins),q),"new: random rows",i<2500)
r=random.Random(f"7859 {seed}")
for i in range(N): go(count(r),"random",i<2500)
print("group: contexts, allowed, differences"); [print(f"  {g:50}",*t) for g,t in tot.items()]; print("total",*[sum(t[i] for t in tot.values()) for i in range(3)])
for m in MM: print(f"  mutant {m[0]:50}","caught, first by: "+m[5] if m[2] else "MISSED",f"| right ones it allows: {m[4]}, looked at {m[3]}")
print("at most, of the organiser's mem and cpu, over the allowed:",*RAT); print("budget, % of 16.5M mem and 10G cpu: organiser, ours"); f1=out(FAR[0],val(10**6)); many=[(P0,(i.to_bytes(1,"big") if i<256 else (i-256).to_bytes(2,"big")),1) for i in range(1250)]; BV=val(Q,many)
w=lambda n:[(C(0,B(bytes([1])+i.to_bytes(31,"big")),I(0)),out(key("w"),val(Q))) for i in range(n)]
for t,c in (("440 outputs elsewhere, ours last",sp([f1]*439+[G])),("440 outputs elsewhere, ours first",sp([G]+[f1]*439)),("300 elsewhere with a datum and a script, ours last",sp([out(FAR[0],val(10**6),C(2,I(1)),RS[0])]*300+[G])),("100 inputs of 100 tokens",sp([G],inp=[(q,out(key("w"),val(Q,many[:100]))) for q,_ in w(100)]+[own()])),("440 inputs, ours last",sp([G],inp=w(439)+[own()])),("200 and 200",sp([f1]*200+[G],inp=w(200)+[own()])),("a value of 1,250 tokens",sp([f1]*100+[out(A,BV,N1)],v=BV))):
    W.write(f"counter 1 {cbor(c).hex()}\n"); print(f"  {t:42}",*[f"{s} {m/16.5e4:.1f} {u/1e8:.1f}  " for s,m,u in (ans(REFP,c),ans(OURS,c))])
