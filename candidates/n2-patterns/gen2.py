"""op2 k x = k first second rest (two-field opener). [op2 [op2 K]] ctx = K inputs refins ins red more."""
import sys, itertools; sys.path[:0]=["../../lab","../auto"]; import cost,uplc
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1D="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
W="(\\ a r (case r [k a]))"
OPS={"snd":f"(\\ k x (case [#sndPair [#unConstrData x]] {W}))","case":f"(\\ k x (case [#unConstrData x] (\\ _ l (case l {W}))))"}
OPT=dict(op=("case","snd"),f1=("op","d"),out=("op","f"),pur=("op","f"),dat=("let","op1"),ada=(0,1,2,3,4,5,6,7),adaf=("p",),miss=("unit","n"),swap=(0,1),order=("ofg","fog","fgo"),fpos=(0,1))
def prog(o):
    EQ="[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]"
    M={"unit":f"(case (case c {EQ} unit) z)","n":f"(case c (case {EQ} z) z)"}[o["miss"]]
    F="(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z "+M+") (case t [s s])] (case c [f1 h] v)))])"
    O={"op":"[op (\\ a q _ (case [funded [ada [#unValueData q]]] red a))]","f":"(\\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o]))"}[o["out"]]
    P=o["pur"]=="op"; ref,some,fb=("ref","some","ref") if P else ("[f0 purpose]","[f1 purpose]","purpose")
    at=lambda i,b,e="":(lambda s:f"(let ({s}) {b})" if s else b)(e+(" ada [#lookupCoin $ $]" if o["ada"]==i else "")+((" find "+F) if o["fpos"] and i==1 else ""))
    L="[f0 datum]","[f1 datum]"
    A=f"[f0 (case (case tag ins [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData {L[1]}]]) (case fields [find {O}] {fb}))]"
    B=f"[#constrData tag [#mkCons (case signers [find (\\ x x) {L[0]} true]) nil]]"
    if o["swap"]: A,B=B,A
    b=f"(case [#equalsData {A} {B}] unit)"
    b=at(7,b,f"funded [#lessThanEqualsInteger [ada [#unValueData [f1 [find f0 {ref} false inputs ins]]]]]") if o["ada"]==7 and 0 else f"(let (funded [#lessThanEqualsInteger [ada [#unValueData [f1 [find f0 {ref} false inputs ins]]]]]) {b})"
    b=at(6,b); b=f"(let (datum [f0 {some}]) {b})"; b=at(5,b)
    b=f"(case [#dropList 5 (case ins (\\ _ #tailList))] X)" if 0 else f"(case [#dropList 5 ins] (\\ range signers {b}))"
    b=at(4,b); b=f"(case [#unConstrData red] (\\ tag fields {b}))"; b=at(3,b)
    b=f"(case more [op (\\ ref some _ nil {b})])" if P else f"(case more (\\ purpose nil {b}))"
    b=at(2,b); b=f"[op [op (\\ inputs refins ins red more {b})]]"
    b=at(1,b)
    d={"o":"op "+OPS[o["op"]],"f":"f0 "+F0,"g":"f1 "+("[op (\\ _ b _ b)]" if o["f1"]=="op" else F1D)}
    if o["f1"]=="op" and o["order"]=="fgo": return None
    ds=" ".join(d[c] for c in o["order"])
    if o["ada"]==0: ds="ada [#lookupCoin $ $] "+ds
    if not o["fpos"]: ds+=" find "+F
    return f"(let ({ds}) {b})"
def sweep(prog,OPT,name,n=12):
    out=[]; seen=set()
    for c in itertools.product(*OPT.values()):
        o=dict(zip(OPT,c)); s=prog(o)
        if s is None or s in seen: continue
        seen.add(s)
        try: r=cost.score(uplc.parse(s))
        except uplc.Fail: out.append((9e9,"FAIL",o)); continue
        out.append((r["award"],r["bytes"],r["bits"],round(r["steps"],1),o,s))
    good=sorted((x for x in out if x[1]!="FAIL"),key=lambda x:x[0]); print(len(good),"priced",len(out)-len(good),"fail")
    for x in good[:n]: print(*x[:4],{k:v for k,v in x[4].items()})
    print("smallest",*min(good,key=lambda x:(x[2],x[0]))[:5]); open(name,"w").write(good[0][5]+"\n"); return good
if __name__=="__main__": OPT["ada"]=(0,1,2,3,4,5,6); OPT["dat"]=("let",); sweep(prog,OPT,"g2.src")
