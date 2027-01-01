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
