"""attackA.py PART PARTS N SEED: counter-A.hex against counter.ref.hex. Every PARTS-th context, from PART. cases.PART.txt is for scalus.mjs."""
import sys, json, time
PART,PARTS,NR=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); seed=sys.argv[4] if len(sys.argv)>4 else "a"
from attack import *
import tohex
HX=(HERE.parent/"counter-A.hex").read_text().strip(); SHA=hashlib.sha256(HX.encode()).hexdigest(); assert SHA=="a2178ffb5815fce5fa42971db18e95b2cdacd47a491bda816d50a098d7cf4c74"
SRC_=(HERE.parent/"counter-A.src").read_text(); assert tohex.tohex(SRC_).strip()==HX,"the notation isn't the hex"
TXT=re.sub(r"\s+"," ",SRC_).strip(); REFP=Program(R/"lab/c3/work/counter.ref.hex"); OURS=Program(HERE.parent/"counter-A.hex")
def ans(p,c):
    try: x=run(p.f,c)
    except Over: return "over",0,0
    if x is None: return 0,0,0
    m,u=units(x); return 1,m,u
RED="(case [#unMapData [#headList [#dropList 8 T]]] (\\ _ #chooseList))"; CL="(\\ _ #chooseList)"; END="error unit)"; HL="error #headList)"; GO="(\\ _ _ S)"; FST="(\\ _ #headList))]"; MISS_="(\\ _ [z z])"; EQ="[#equalsData key a]"; NN="[#unIData n]"
N1_="[#iData [#addInteger 1 [#unIData n]]]"; FL=lambda x:f"(case [#unConstrData {x}] (\\ _ f f))"; F0=lambda x:f"[#headList {FL(x)}]"; F1=lambda x:f"[#headList [#tailList {FL(x)}]]"; F2=lambda x:f"[#headList [#tailList [#tailList {FL(x)}]]]"
OUT="[#headList r]"; OA=F0(OUT); OV=F1(OUT); ADA=lambda x:f"(case [#unMapData {x}] (\\ p _ (case p (\\ _ b b))))"; TOK=lambda x:f"[#mapData [#tailList [#unMapData {x}]]]"
WR=lambda k,sel:f"(\\ g f [(\\ d (case [#chooseData d {k}] d {sel})) [#headList f]]))]"
GO2=lambda e:f"(\\ _ _ k l [S k {e}])"
REC=lambda same:"(\\ _ _ k l [(\\ s [s s l]) (\\ s l (case l (\\ o t (case [#equalsData "+F0("o")+" "+OA+"] [s s t] (case [#equalsData "+F1("o")+" "+OV+"] "+("error [s s t]" if same else "[s s t] error")+"))) [S k nil]))])"
IDX="[#chooseData "+F1("a")+" 0 0 0 1 0]"
OUTS="[#unListData (case T (\\ _ #headList))]"
MS=[("no redeemers check",RED,"(\\ v _ v)"),("one or two redeemers",CL,"(\\ _ t (case t (\\ _ u [#chooseList u]) [#chooseList t]))"),("one or three redeemers",CL,"(\\ _ t (case t (\\ _ u (case u (\\ _ w [#chooseList w]) error)) [#chooseList t]))"),
 ("one withdrawal, not redeemer","#dropList 8","#dropList 5"),("one mint policy, not redeemer","#dropList 8","#dropList 3"),("one datum, not redeemer","#dropList 8","#dropList 9"),("one voter, not redeemer","#dropList 8","#dropList 11"),
 ("no value check",HL,"#headList #headList)"),("only ADA compared","[#equalsData w (case V "+RED+")]",f"[#equalsData {ADA('w')} {ADA('(case V '+RED+')')}]"),("only tokens compared","[#equalsData w (case V "+RED+")]",f"[#equalsData {TOK('w')} {TOK('(case V '+RED+')')}]"),
 ("later outputs aren't looked at",GO,GO2("nil")),("the next output isn't looked at",GO,GO2("(case l (\\ _ b b) nil)")),("only the next output is looked at",GO,GO2("(case l (\\ a _ [#mkCons a nil]) nil)")),("a single last output isn't looked at",GO,GO2("(case l (\\ _ b (case b (\\ _ _ l) nil)) nil)")),
 ("a second match with another value allowed",GO,REC(False)),("a second match with the same value allowed",GO,REC(True)),
 ("n+1 or n+2",END,"error unit unit)"),("n or n+1",END,"unit unit)"),("n+1 or n+3",END,"error unit error unit)"),("n, not n+1",END,"unit error)"),
 ("n+1 or n-1",("(case [#subtractInteger",NN+"] "+END),("[(\\ d (case [#multiplyInteger d d] error unit)) [#subtractInteger",NN+"]]")),
 ("modulo 2^64",("(case [#subtractInteger",NN+"] "+END),("(case [#modInteger [#subtractInteger",NN+"] 18446744073709551616] "+END)),("modulo 2^32",("(case [#subtractInteger",NN+"] "+END),("(case [#modInteger [#subtractInteger",NN+"] 4294967296] "+END)),
 ("no datum accepted",FST,"(\\ _ f (case f (\\ h _ h) "+N1_+")))]"),("a datum hash accepted",FST,"(\\ g f (case g [#headList f] "+N1_+" [#headList f])))]"),
 ("a list round the number accepted",FST,WR("0 0 1 0 0","[#headList [#unListData d]]")),("a record round it accepted",FST,WR("1 0 0 0 0",F0("d"))),("a record's second field accepted",FST,WR("1 0 0 0 0",F1("d"))),("a map round it accepted",FST,WR("0 1 0 0 0","(case [#unMapData d] (\\ p _ (case p (\\ a _ a))))")),
 ("bytes for the number accepted",FST,WR("0 0 0 0 1",N1_)),
 ("a miss is an error",MISS_,"error"),("a miss ends the search",MISS_,"(\\ _ _ [z z nil])"),("a miss skips one more",MISS_,"(\\ _ t [z z (case t (\\ _ b b) nil)])"),
 ("first field only",EQ,f"[#equalsData {F0('key')} {F0('a')}]"),("second field only",EQ,f"[#equalsData {F1('key')} {F1('a')}]"),
 ("index ignored",EQ,f"(case {IDX} [#equalsData key a] [#equalsData {F0('key')} {F0('a')}])"),("staking part ignored",EQ,f"(case {IDX} [#equalsData {F0('key')} {F0('a')}] [#equalsData key a])"),("transaction id ignored",EQ,f"(case {IDX} [#equalsData key a] [#equalsData {F1('key')} {F1('a')}])"),("payment part ignored",EQ,f"(case {IDX} [#equalsData {F1('key')} {F1('a')}] [#equalsData key a])"),
 ("key or script credential alike",EQ,f"(case {IDX} (case [#equalsData {F1('key')} {F1('a')}] false [#equalsData {F0(F0('key'))} {F0(F0('a'))}]) [#equalsData key a])"),
 ("the count read from our coin, not the info",NN,"[#unIData "+F0(F2(OUT))+"]"),("a script on the new output refused",HL,"error (\\ l (case [#equalsData [#headList [#tailList l]] (data d87a80)] error [#headList l])))"),("a script on our coin refused",END,"error (case [#equalsData [#headList [#tailList [#tailList [#tailList "+FL(OUT)+"]]]] (data d87a80)] error unit))"),
 ("only the first input",'[#unListData ins]',"(case [#unListData ins] (\\ h _ [#mkCons h nil]))"),("first input isn't looked at unless alone","[#unListData ins]","[(\\ l (case l (\\ _ t (case t (\\ _ _ t) l)))) [#unListData ins]]"),
 ("nothing at our address accepted",OUTS,"[(\\ s [s s "+OUTS+"]) (\\ s l (case l (\\ o t (case [#equalsData "+F0("o")+" "+OA+"] [#mkCons o [s s t]] l)) [#mkCons [#constrData 0 [#mkCons "+OA+" [#mkCons "+OV+" [#mkCons [#constrData 2 [#mkCons "+N1_+" nil]] [#mkCons [#constrData 1 nil] nil]]]]] nil]))]"),
 ("negative counts refused",END,"error (case [#lessThanInteger "+NN+" 0] unit error))"),("counts from 2^64 refused",END,"error (case [#lessThanInteger "+NN+" 18446744073709551616] error unit))"),("redeemer has to be a number",END,"error (case [#chooseData [#headList q] 0 0 0 1 0] error unit))"),
 ("a mint refused",END,"error (case [#unMapData [#headList [#dropList 3 T]]] error unit))"),("a certificate refused",END,"error (case [#unListData [#headList [#dropList 4 T]]] error unit))"),("a treasury donation refused",END,"error (case [#equalsData [#headList [#dropList 14 T]] (data d87a80)] error unit))"),("a reference input refused",END,"error (case [#unListData [#headList T]] error unit))")]
MM=[]
def mut(name,s):
    (HERE/f"m{PART}.src").write_text(s); MM.append([name,Program(HERE/f"m{PART}.src"),0,0,0])
for name,a,b in MS:
    s=TXT
    for x,y in ([(a,b)] if isinstance(a,str) else list(zip(a,b))):
        if x is FST: x,y="]]] "+x,"]]] "+y
        assert s.count(x)==1,(name,x,s.count(x)); s=s.replace(x,y)
    try: mut(name,s)
    except Exception as e: sys.exit(f"{name}: {e!r}")
for k,pn in ((0,"mint"),(2,"withdrawal"),(3,"certificate"),(4,"vote"),(5,"proposal")):
    br=" ".join("unit" if i==k else "[P c]" for i in range(6)); mut("opens for any "+pn,f"[(\\ P (\\ c (case (case [#unConstrData (case (case [#unConstrData c] (\\ _ f f)) (\\ _ x (case x (\\ _ #headList))))] (\\ g _ g)) {br}))) {TXT}]")
W=open(HERE/f"cases.{PART}.txt","w"); RAT=[0,0]; tot={}; seen=set(); CNT=[0]; DEAR={}
def go(c,g,keep=True):
    CNT[0]+=1
    if CNT[0]%PARTS!=PART: return
    k=cbor(c)
    if k in seen: return
    seen.add(k); a,b=ans(REFP,c),ans(OURS,c); t=tot.setdefault(g,[0,0,0]); t[0]+=1; t[1]+=a[0]==1
    if a[0]==1 and b[0]==1:
        if b[1]>a[1] or b[2]>a[2]: DEAR.setdefault(g,(a,b,k.hex()[:2000]))
        RAT[0]=max(RAT[0],b[1]/a[1]); RAT[1]=max(RAT[1],b[2]/a[2])
    if a[0]!=b[0]:
        t[2]+=1
        if t[2]<3: print("DIFFERENT",g,a,b,k.hex()[:3000])
    if keep or a[0]!=b[0]: W.write(f"counter {a[0]} {k.hex()}\n")
    for m in MM if "impossible" not in g else ():
        if m[2]<3 or not m[4] and m[3]<3000:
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
r=random.Random(f"multi {seed}"); al=[G,GS,bvS,odd,nd,bv,bd,far,fl]+MISS 
for i in range(NR//3):
    x=[r.choice(al) for _ in range(r.choice((0,1,2,3,5,8)))]; r.random()<.7 and x.insert(r.randrange(len(x)+1),r.choice((G,GS))); 
    if r.random()<.5: x=[o for o in x if cbor(o.v[1][0])!=cbor(A)]; x.insert(r.randrange(len(x)+1),r.choice((G,GS,G,GS,bv,odd)))
    q=[mine]+r.sample(XR,r.choice((0,0,0,1,2))); r.shuffle(q); ins=[own()]+[(ref(r.choice((1,2,100,150)),r.randrange(1,40)),out(key("w"),val(Q),r.choice((C(0),C(2,d))))) for _ in range(r.choice((0,0,1,3)))]
    ins=list({cbor(a):(a,b) for a,b in ins[::-1]}.values()); go(reds(sp(x,inp=ins),q),"new: random rows",i<2500)
r=random.Random(f"7859 {seed}")
for i in range(NR): go(count(r),"random",i<2500)
# ---- new groups
ALLC=CERTS+[C(0,C(1,B(OWN)),some(I(2000000))),C(1,C(1,B(OWN)),NO),C(2,C(1,B(OWN)),C(1,C(0,C(1,B(OWN))))),C(2,C(1,B(OWN)),C(1,C(1))),C(2,C(1,B(OWN)),C(1,C(2))),C(2,C(1,B(OWN)),C(2,B(h28("pool")),C(0,C(1,B(OWN))))),C(3,C(1,B(OWN)),C(0,B(h28("pool"))),I(1)),C(9,C(1,B(OWN)),C(0,B(OWN)))]
gid=C(0,B(me.v[1][0].v),I(0)); gid2=C(0,B(h32("act")),I(1))
PROPS=[C(1,some(gid2),C(0,I(11),I(0))),C(6),C(3,some(gid2)),C(4,NO,L([]),M([]),C(0,I(1),I(2))),C(5,NO,C(0,NO)),C(0,some(gid2),M([(I(0),I(44))]),some(B(OWN))),C(2,M([(C(1,B(OWN)),I(7))]),some(B(OWN)))]
MORE=[(C(3,I(i),c),dict(certs=L([C(7,B(h28("p")),B(h32("v")))]*i+[c]))) for i in (0,1) for c in ALLC]
MORE+=[(C(4,C(t,C(1,B(OWN)))),dict(votes=M([(C(t,C(1,B(OWN))),M([(gg,C(v)) for gg in (gid,gid2)]))]))) for t in (0,1) for v in (0,1,2)]
for i in (0,1):
    for g_ in PROPS[-2:]: p=C(0,I(100000000000),C(1,B(OWN)),g_); MORE.append((C(5,I(i),p),dict(props=L([p]*(i+1)))))
like=[own()[1],G,out(scr(OWN),val(Q),C(2,d))]
for inf,kw in MORE+OTHER:
    for red in (I(0),d,some(d),inf,C(1,me,some(d)),L([G]),me):
        for o in like:
            for x in ([G],[G,G],[]): go(ctx(inf,red,[(ref(3),o)],x,**kw),"new: other purposes, a lock's look",x is not [])
            go(ctx(inf,red,[(C(0,B(OWN+b"\0"*4),I(0)),o)],[G],**kw),"new: other purposes, input id like our hash")
# every field of the transaction before and after the outputs
vote=lambda ds:M([(C(1,C(0,B(h28("v")))),M([(gid2,C(1))])),(C(2,B(h28("pool"))),M([(gid,C(0)),(gid2,C(2))]))])
p0=C(0,I(100000000000),C(0,B(h28("w"))),C(6)); T1=lambda n:C(0,C(0,C(1,I(n)),C(1)),C(0,C(1,I(n+1000)),C(0)))
FV=dict(refins=(1,[L([]),L([C(0,ref(77),own()[1])]),L([C(0,ref(77),G),C(0,ref(100,1),own()[1])]),L([C(0,ref(k),G) for k in range(1,9)])]),fee=(3,[I(0),I(170000),I(1<<62)]),
 mint=(4,[M([]),M([(B(P1),M([(B(b"token"),I(1))]))]),M([(B(P0),M([(B(b""),I(-5))])),(B(P1),M([(B(b"token"),I(-1)),(B(b"u"),I(1<<62))]))])]),
 certs=(5,[L([]),L([C(0,C(0,B(h28("w"))),NO)]),L([C(7,B(h28("p")),B(h32("v"))),C(8,B(h28("p")),I(600)),C(4,C(0,B(h28("w"))),I(500))])]),
 wd=(6,[M([]),M([(C(0,B(h28("w"))),I(0))]),M([(C(0,B(h28("w"))),I(5)),(C(0,B(h28("x"))),I(7))])]),
 vr=(7,[C(0,C(0,C(0),C(1)),C(0,C(2),C(1))),T1(1800000000000),C(0,C(0,C(0),C(1)),C(0,C(1,I(5)),C(0))),C(0,C(0,C(1,I(5)),C(1)),C(0,C(2),C(1)))]),
 sig=(8,[L([]),L([B(OWN)]),L([B(bytes([k])*28) for k in range(9)])]),
 dats=(10,[M([]),M([(B(hashlib.blake2b(cbor(I(5)),digest_size=32).digest()),I(5))]),M([(B(hashlib.blake2b(cbor(x),digest_size=32).digest()),x) for x in (I(4),I(5),G)])]),
 tid=(11,[B(h32("tx")),B(bytes(32))]),votes=(12,[M([]),vote(0),M([(C(1,C(0,B(h28("v")))),M([(gid,C(1))]))])]),props=(13,[L([]),L([p0]),L([p0,C(0,I(1),C(0,B(h28("x"))),PROPS[0])])]),
 tre=(14,[NO,some(I(0)),some(I(1<<50))]),don=(15,[NO,some(I(1)),some(I(5*10**9))]))
idx={k:v[0] for k,v in FV.items()}
def setf(c,ch):
    f=list(c.v[1][0].v[1])
    for k,v in ch.items(): f[idx[k]]=v
    return C(0,C(0,*f),*c.v[1][1:])
ROWS=[[G],[far,G],[G,far],[G,G],[bv],[bd],[nd],[],[G,bd],[bd,G]]
for x in ROWS:
    c=sp(x)
    for k,(_,vs) in FV.items():
        for v in vs:
            for l in ([mine],[mine,XR[0]],[XR[2],mine]): go(reds(setf(c,{k:v}),l),"new: one field")
    for (k1,(_,v1)),(k2,(_,v2)) in itertools.combinations(FV.items(),2):
        for a_,b_ in itertools.product(v1[1:],v2[1:]): go(setf(c,{k1:a_,k2:b_}),"new: two fields",len(x)==1)
r=random.Random(f"fields {seed}")
for i in range(NR//2): c=sp(r.choice(ROWS)); c=setf(c,{k:r.choice(v[1]) for k,v in FV.items()}); go(reds(c,r.choice(([mine],[mine],[mine,r.choice(XR)]))),"new: all fields",i<1500)
# the new coin's datum: records with the number at any place, nested, more than one number
for n0 in (4,0,-1,-2,(1<<64)-1):
    n=I(n0+1); O=I(n0); z=B(b"")
    for dd in [C(t,*f) for t in (0,1,2,6,7,127,128,1000) for f in ([n],[z,n],[O,n],[n,O],[n,n],[C(2,n)])]+[L([n]),L([O,n]),L([n,O]),L([L([n])]),M([(n,z)]),M([(z,n)]),M([(n,n)]),M([(O,n)]),B((n0+1&255).to_bytes(1,"big")),B(b"\0"*32),B(cbor(n)),n,O]:
        for rs in (NO,RS[0]): g=out(A,V,C(2,dd),rs); go(sp([g],d=O),"new: shaped datums"); go(sp([far,g],d=O),"new: shaped datums"); go(sp([out(A,V,C(2,n)),g],d=O),"new: shaped datums"); go(sp([g,out(A,V,C(2,n))],d=O),"new: shaped datums"); go(sp([g],d=dd),"new: shaped datums, both")
# our address under every form; every value shape
VS=[val(Q),val(1),val((1<<63)-1),val(Q,[(P0,b"",1)]),val(Q,[(P1,x,k+1) for k,x in enumerate(NM)]),val(Q,[(p,x,(1<<63)-1) for p in (P0,P1,P2,P3) for x in NM])]
for a_ in [scr(OWN),A,scr(OWN,SK("w")),scr(OWN,PT(5,1,0)),scr(OWN,PT(0,0,0))]:
    for v,w_ in itertools.product(VS,VS):
        go(sp([out(a_,w_,N1)],a=a_,v=v),"new: value x value x address"); go(sp([out(a_,v,N1),out(a_,w_,N1)],a=a_,v=v),"new: value x value x address"); go(sp([out(a_,w_,N1),out(a_,v,N1)],a=a_,v=v),"new: value x value x address")
print("sha256",SHA,"part",PART,"of",PARTS,"seed",seed); print("group: contexts, allowed, differences"); [print(f"  {g:60}",*t) for g,t in tot.items()]
pos=[t for g,t in tot.items() if "impossible" not in g]; print("total possible",*[sum(t[i] for t in pos) for i in range(3)],"| impossible",*[sum(t[i] for g,t in tot.items() if "impossible" in g) for i in range(3)])
for m in MM: print(f"  mutant {m[0]:50}","caught, first by: "+m[5] if m[2] else "MISSED",f"| right ones it allows: {m[4]}, looked at {m[3]}")
print("mutants",len(MM),"caught",sum(m[2]>0 for m in MM)); print("most of the reference's mem and cpu:",*RAT); [print("DEARER",g,*x) for g,x in DEAR.items()]
