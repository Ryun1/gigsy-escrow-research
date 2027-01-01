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
    (HERE/f"mx.src").write_text(s); MM.append([name,Program(HERE/f"mx.src"),0,0,0])
for name,a,b in MS:
    s=TXT
    for x,y in ([(a,b)] if isinstance(a,str) else list(zip(a,b))):
        if x is FST: x,y="]]] "+x,"]]] "+y
        assert s.count(x)==1,(name,x,s.count(x)); s=s.replace(x,y)
    try: mut(name,s)
    except Exception as e: sys.exit(f"{name}: {e!r}")
for k,pn in ((0,"mint"),(2,"withdrawal"),(3,"certificate"),(4,"vote"),(5,"proposal")):
    br=" ".join("unit" if i==k else "[P c]" for i in range(6)); mut("opens for any "+pn,f"[(\\ P (\\ c (case (case [#unConstrData (case (case [#unConstrData c] (\\ _ f f)) (\\ _ x (case x (\\ _ #headList))))] (\\ g _ g)) {br}))) {TXT}]")
W=open(HERE/f"cases.extra.txt","w"); RAT=[0,0]; tot={}; seen=set(); CNT=[0]; DEAR={}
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
gid=C(0,B(me.v[1][0].v),I(0)); gid2=C(0,B(h32("act")),I(1))
PROPS=[C(1,some(gid2),C(0,I(11),I(0))),C(6),C(3,some(gid2)),C(4,NO,L([]),M([]),C(0,I(1),I(2))),C(5,NO,C(0,NO)),C(0,some(gid2),M([(I(0),I(44))]),some(B(OWN))),C(2,M([(C(1,B(OWN)),I(7))]),some(B(OWN)))]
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
FAR+=[A,scr(OWN)]; r=random.Random(f"extra {seed}"); t0=time.time()
for i in range(NR):
    a=r.choice((A,A,scr(OWN),scr(OWN,SS("s")),scr(OWN,PT(5,1,0)))); n=r.choice((4,4,0,-1,-2)+tuple(BIG)); D0=I(n); v=r.choice([V,V]+badv); far_=[x for x in FAR if cbor(x)!=cbor(a)]
    def o(p):
        """an output to us, each part right with chance p"""
        return out(a if r.random()<p else r.choice(far_),v if r.random()<p else r.choice([V]+badv),C(2,I(n+1)) if r.random()<p else r.choice(badd+[C(2,I(n)),C(2,I(n+2)),C(2,C(0,I(n+1))),C(2,L([I(n+1)]))]),r.choice((NO,NO,some(B(OWN)))))
    x=[out(r.choice(far_),r.choice([V,v]),r.choice([C(2,I(n+1)),C(0)])) for _ in range(r.choice((0,0,1,2,4)))]
    for p in r.choice(((1,),(1,),(1,),(.8,),(.8,),(1,.7),(.7,1),(.7,.7,.7),())): x.insert(r.randrange(len(x)+1),o(p))
    dt,inf=r.choice([(C(2,D0),some(D0))]*5+[(C(1,B(h32("d"))),some(D0)),(C(1,B(h32("d"))),NO),(C(0),NO)]); m=ref(100,r.choice((0,1,5)))
    ins=[(m,out(a,v,dt,r.choice((NO,NO,some(B(P3))))))]+[(r.choice((ref(r.choice((1,99,101,250)),r.choice((m.v[1][1].v,r.randrange(9)))),ref(100,r.randrange(9)))),out(r.choice(far_+[key("w")]),v,r.choice((C(0),C(2,D0),C(2,I(n+1)))))) for _ in range(r.choice((0,0,1,2,5)))]
    ins=list({cbor(p):(p,q) for p,q in ins[::-1]}.values()); info=C(1,m,inf); red=r.choice(REDS(ins,x,D0,info)) if r.random()<.4 else I(0)
    c=tx_(ctx(info,red,ins,x),2,L(x)); c=setf(c,{k:r.choice(w[1]) for k,w in FV.items() if r.random()<.3}); q=[(C(1,m),red)]
    if r.random()<.12: q+=r.sample(XR,r.choice((1,1,2))); r.shuffle(q)
    go(reds(c,q),"extra")
print(tot,"mutants caught",sum(m[2]>0 for m in MM),"of",len(MM),[m[0] for m in MM if not m[2]],RAT,DEAR,f"{time.time()-t0:.0f} s")
