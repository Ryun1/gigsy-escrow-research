"""Variants of the threaded contract. python gen.py -> writes c*.src"""
from pathlib import Path
D=Path(__file__).parent
F="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; G="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
def wrap(find, body, ada="[#lookupCoin $ $]"):
    return f"""(\\ ctx (let (f0 {F} f1 {G} find {find} ada {ada})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let (datum [f0 [f1 purpose]]) {body})))))))))))))))"""
OUTS="(case ins (\\ _ #tailList))"
VAL=lambda x: f"[ada [#unValueData [f1 {x}]]]"
KO=lambda fu: f"(\\ o (case [{fu} {VAL('o')}] datum [f0 o]))"
LTE="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
EQ="[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 o]]]]"
V={}
# c1: growing continuation, flag c picks whether the skipped input wraps it. K k v c raw _. UNSAFE: hit does not look at c (extra redeemer field)
find1=f"(\\ K k v c raw _ [(\\ w (case [#unListData raw] [w w K])) (\\ s K h t (case [#equalsData [k h] v] (case t [s s (case c (\\ o (case {EQ} [K o])) K)]) [K h]))])"
def chain(find, inp, sig, out, final="(\\ o (case [#equalsData [f0 [f0 [f0 o]]] p] unit))", refund=None):
    refund = refund or f"(case {LTE} (case fields error unit))"
    fu="funded"
    award=f"(case {OUTS} (case fields {out(final)}))"
    ks=f"(\\ p (case tag {award} {refund}))"
    kin=f"(\\ own (let (funded [#lessThanEqualsInteger {VAL('[f1 own]')}]) (case signers {sig(ks)})))"
    return wrap(find, f"(case ins {inp(kin)})")
V["UNSAFE-c1"]=chain(find1, lambda K:f"[find {K} f0 [f0 purpose] false]", lambda K:f"[find {K} (\\ x x) [f0 datum] true]", lambda K:f"[find {K} {KO('funded')}]")
# c2: same, hit looks at c so an extra field is refused
find2=find1.replace("[K h]))])","(case c [K h] [K h])))])")
V["c2"]=chain(find2, lambda K:f"[find {K} f0 [f0 purpose] false]", lambda K:f"[find {K} (\\ x x) [f0 datum] true]", lambda K:f"[find {K} {KO('funded')}]")
# c3: accessor instead of flag: skipped h and found o must differ under A (identity for signers and outputs)
find3="(\\ K A k v c raw _ [(\\ w (case [#unListData raw] [w w K])) (\\ s K h t (case [#equalsData [k h] v] (case t [s s (\\ o (case [#equalsData [A h] [A o]] [K o]))]) [K h]))])"
A="(\\ i [f0 [f0 [f1 i]]])"; I="(\\ x x)"
V["UNSAFE-c3"]=chain(find3, lambda K:f"[find {K} {A} f0 [f0 purpose] tag]", lambda K:f"[find {K} {I} {I} [f0 datum] tag]", lambda K:f"[find {K} {I} {KO('funded')}]")
# c4: hit hands head and tail; second search over the tail for the same credential; nil answers with K
find4="(\\ K k v c raw _ [(\\ w (case [#unListData raw] [w w] K)) (\\ s h t (case [#equalsData [k h] v] (case t [s s] K) [K h t]))])"
def c4():
    fu=f"[#lessThanEqualsInteger {VAL('[f1 own]')}]"
    own=f"(case ins [find (\\ i t [find i {A} [f0 [f0 [f1 i]]] t [#listData t] t]) f0 [f0 purpose] tag])"
    sel=f"(case (case tag {OUTS} {LTE}) (case fields [find (\\ o t o) {KO('funded')}] range))"
    return wrap(find4, f"(let (funded {fu.replace('own',own)}) (case [#equalsData [f0 [f0 [f0 {sel}]]] (case signers [find (\\ x t x) {I} [f0 datum] tag])] unit))")
V["UNSAFE-c4"]=c4()
# c5: direct style where the hit returns the element itself (flag only on the way up)
find5=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ o (case c (case {EQ} o) o)) (case t [s s])] h))])"
def direct(find, inp, sig, out, ownval="[f1 OWN]", depth=3, fill="range"):
    sel=f"(case (case tag {OUTS} {LTE}) (case fields {out}) )".replace(f"{out})", f"{out} {fill})")
    r=sel
    for _ in range(depth): r=f"[f0 {r}]"
    own=ownval.replace("OWN", f"(case ins {inp})")
    return wrap(find, f"(let (funded [#lessThanEqualsInteger {VAL(own)}]) (case [#equalsData {r} (case signers {sig})] unit))")
V["UNSAFE-c5"]=direct(find5,"[find f0 [f0 purpose] false]",f"[find {I} [f0 datum] true]",f"[find {KO('funded')}]")
V["c6"]=direct(find5.replace("[s s])] h))","[s s])] (case c h h)))"),"[find f0 [f0 purpose] false]",f"[find {I} [f0 datum] true]",f"[find {KO('funded')}]")
# c7: direct style, the hit applies a per-search function g (f1 for the lock, identity for signers, f0 for the paid address)
find7=find5.replace("(\\ k v c raw _","(\\ g k v c raw _").replace("[f1 o]]]])","o]]])").replace("[s s])] h)","[s s])] [g h])")
V["UNSAFE-c7"]=direct(find7,"[find f1 f0 [f0 purpose] false]",f"[find {I} {I} [f0 datum] true]",f"[find f0 {KO('funded')}]",ownval="OWN",depth=2,fill="purpose")
# c8: threaded, signers first, then the lock, then the payout; the refund is a second continuation of the lock search
def c8(find):
    fu="funded"
    final="(\\ o (case [#equalsData [f0 [f0 [f0 o]]] p] unit))"
    award=f"(\\ own (let (funded [#lessThanEqualsInteger {VAL('[f1 own]')}]) (case {OUTS} (case fields [find {final} {KO(fu)}]))))"
    refund=f"(\\ _ (case {LTE} (case fields error unit)))"
    return wrap(find,f"(case signers [find (\\ p (case ins [find (case tag {award} {refund}) f0 [f0 purpose] false])) {I} [f0 datum] true])")
V["c8"]=c8(find2); V["UNSAFE-c8"]=c8(find1)
# c9: tightest fully threaded form: refund and award share one continuation (as in the record), refund answers unit itself
find9=find1.replace("[K h]))])","[(case c K K) h]))])")
def c9(find, inline, lockargs="false", A_=""):
    fu=f"#lessThanEqualsInteger {VAL('[f1 own]')}" if inline else "funded"
    ks=f"(\\ p (case (case tag {OUTS} {LTE}) (case fields [find (\\ o (case [#equalsData [f0 [f0 [f0 o]]] p] unit)) {KO(fu)}] unit)))"
    sig=f"(case signers [find {ks} {I} [f0 datum] true])"
    kin=f"(\\ own {sig})" if inline else f"(\\ own (let (funded [#lessThanEqualsInteger {VAL('[f1 own]')}]) {sig}))"
    return wrap(find, f"(case ins [find {kin} f0 [f0 purpose] false])")
V["c9"]=c9(find9,False); V["c9i"]=c9(find9,True); V["UNSAFE-c9"]=c9(find1,False); V["UNSAFE-c9i"]=c9(find1,True)
for n in list(V): V[n+"r"]=V[n].replace(" datum [f0 o]"," red [f0 o]")   # marker red: a field can never equal the redeemer holding it
if __name__=="__main__":
    for n,s in V.items(): (D/(f"{n}.src" if n.startswith("UNSAFE") or n.endswith("r") else f"UNSAFE-{n}-datum.src")).write_text(s+"\n"); print(n)
