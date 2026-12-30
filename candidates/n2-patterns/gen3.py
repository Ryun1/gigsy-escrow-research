"""op k x = k first rest, everything swept. [op [op K]] ctx = K inputs ins rem."""
import sys; sys.path[:0]=["../../lab","../auto"]; import cost,uplc
from gen2 import sweep,F0,F1D
OPS={"snd":"(\\ k x (case [#sndPair [#unConstrData x]] k))","case":"(\\ k x (case [#unConstrData x] (\\ _ l (case l k))))"}
OPT=dict(op=("case","snd"),f0=("d","op"),f1=("op","d"),out=("op","f"),pur=("op","f"),dat=("let","op","cr","cr2"),ada=(0,1,2,3,4,5,6,"d1","d2","d3"),miss=("unit","n"),order=("ofg","fog"),fpos=(0,1),lov=(0,1))
def prog(o):
    if str(o["ada"])[0]=="d" and o["ada"]!="d3" and o["fpos"]==1 and 0: return None
    EQ="[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]"
    M={"unit":f"(case (case c {EQ} unit) z)","n":f"(case c (case {EQ} z) z)"}[o["miss"]]
    F="(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z "+M+") (case t [s s])] (case c [f1 h] v)))])"
    V=lambda e:f"[ada [#unValueData {e}]]"
    if o["lov"]:
        O={"op":None,"f":"(\\ o (case [funded [ada o]] red [f0 o]))"}[o["out"]]; own=lambda e:f"[ada {e}]"
        if O is None: return None
        ADA="[op (\\ _ q [#lookupCoin $ $ [#unValueData [#headList q]]])]"
        if o["ada"] in (0,"d1"): return None
    else:
        O={"op":f"[op (\\ a q (case [funded {V('[#headList q]')}] red a))]","f":f"(\\ o (case [funded {V('[f1 o]')}] red [f0 o]))"}[o["out"]]; own=lambda e:V(f"[f1 {e}]"); ADA="[#lookupCoin $ $]"
    if o["dat"][0]=="c" and o["pur"]=="f": return None
    P=o["pur"]=="op"; ref,some,fb=("ref","[#headList r]","ref") if P else ("[f0 purpose]","[f1 purpose]","purpose")
    at=lambda i,b,e="":(lambda s:f"(let ({s}) {b})" if s else b)(e+(f" ada {ADA}" if o["ada"]==i else "")+((" find "+F) if o["fpos"] and i==1 else ""))
    L=("[f0 datum]","[f1 datum]") if o["dat"] in ("let","cr") else ("pk","[#headList dr]")
    A=f"[f0 (case (case tag [#tailList ins] [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData {L[1]}]]) (case fields [find {O}] {fb}))]"
    B=f"[#constrData tag [#mkCons (case signers [find (\\ x x) {L[0]} true]) nil]]"
    b=f"(let (funded [#lessThanEqualsInteger {own(f'[find f0 {ref} false inputs unit]')}]) (case [#equalsData {A} {B}] unit))"
    b=at(6,b); b={"let":f"(let (datum [f0 {some}]) {b})","op":f"[op (\\ pk dr {b}) [f0 {some}]]","cr":f"(case r [op (\\ datum _ _ {b})])","cr2":f"(case r [op [op (\\ pk dr _ _ {b})]])"}[o["dat"]]; b=at(5,b)
    b=f"(case [#dropList 6 ins] (\\ range signers {b}))"
    b=at(4,b); b=f"(case [#unConstrData red] (\\ tag fields {b}))"; b=at(3,b)
    b=f"(case more [op (\\ ref r nil {b})])" if P else f"(case more (\\ purpose nil {b}))"
    b=at(2,b); b=f"[op [op (\\ inputs ins rem (case rem (\\ red more {b})))]]"
    b=at(1,b)
    d={"o":"op "+OPS[o["op"]],"f":"f0 "+(F0 if o["f0"]=="d" else "[op (\\ a _ a)]"),"g":"f1 "+("[op (\\ _ #headList)]" if o["f1"]=="op" else F1D)}
    if o["f0"]=="op" and o["order"]=="fog": return None
    ds=[d[c] for c in o["order"]]
    if o["ada"]==0: ds.insert(0,"ada "+ADA)
    if o["ada"] in("d1","d2","d3"): ds.insert(int(o["ada"][1]),"ada "+ADA)
    if not o["fpos"]: ds.append("find "+F)
    return f"(let ({' '.join(ds)}) {b})"
if __name__=="__main__": g=sweep(prog,OPT,"g3.src",20)
