"""mk.py: the walker layouts, from pieces. Writes NAME-*.src here; p.sh prices them."""
import re; from pathlib import Path; H=Path(__file__).parent
def put(n,s):
    st=[]
    for c in s:
        if c in "([": st.append(c)
        elif c in ")]": assert st and st.pop()=={")":"(","]":"["}[c],n
    assert not st,(n,st); (H/f"{n}.src").write_text(s+"\n")
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"; O4="(\\ k x [(case (case [#unConstrData x] #dropList) k) k])"
OP=lambda x:f"(case [#unConstrData {x}] #dropList)"
OUT="[#unListData (case t (\\ _ #headList))]"
V="[#unValueData (case v (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList)))]"
Q="[#lookupCoin [#unBData p] [#unBData [#headList g]] "+V+"]"
AM="[#unIData (case g (\\ _ #headList))]"
SW=lambda f,op="false",le=f"[#lessThanEqualsInteger {AM} {Q}]":f"(case [#equalsData a m] {op} (case {f} (\\ p g {le})))"
SH=lambda f,op="false":f"(case [#equalsData a m] {op} [#lessThanEqualsInteger [#unIData [#headList {f}]] [#lookupCoin $ $ {V}]])"
for n,T in (("swap",SW),("shop",SH)):
    ch=lambda b,pre="_ _ _":f"(case [#tailList l] [o [o [o (\\ m f {pre} {b})]]])"
    top=lambda b,o=O:f"[(\\ o [o [o (\\ _ t l {b})]]) {o}]"
    # C: the opener hands its own continuation back
    lo=lambda hit:f"(case {OUT} [o (\\ a v k r (case {T('f')} (case r [o k]) {hit}))])"
    put(f"{n}-back",f"[(\\ o [o [o (\\ _ t _ l (case [#tailList l] [o [o [o (\\ m f _ _ _ _ _ _ {lo('(\\ _ unit)')})]]]))]]) {O4}]")
    # one continuation for info, option and datum: it calls itself until fields are left over
    D1=(lambda b:f"(case [#tailList l] [o (\\ m f k (case f (\\ {b}) [o k m]))])")
    if n=="swap":
        tt=f"(case [#equalsData a m] false [#lessThanEqualsInteger {AM} {Q}])"
        put("swap-deeper",f"[(\\ o [o [o (\\ _ t _ l {D1('p g (case '+OUT+' [o (\\ a v k r (case '+tt+' (case r [o k]) (\\ _ _ unit)))])')})]]) {O4}]")
    else:
        tt=f"(case [#equalsData a m] false [#lessThanEqualsInteger [#unIData p] [#lookupCoin $ $ {V}]])"
        put("shop-deeper",f"[(\\ o [o [o (\\ _ t _ l {D1('p _ (case '+OUT+' [o (\\ a v k r (case '+tt+' (case r [o k]) (\\ _ _ unit)))])')})]]) {O4}]")
    # D: the miss is the routine itself, rest and self wait behind it
    put(f"{n}-miss1",top(ch(f"[(\\ s [s {OUT} s]) (\\ l s [(case l [o (\\ a v (case {T('f')} s (\\ _ _ unit)))]) s])]")))
    put(f"{n}-miss1b",top(ch(f"[(\\ s [s {OUT} s]) (\\ l s [(case l [o (\\ a v (case [#equalsData a m] s "+(T('f').split(' false ',1)[1][:-1]).join(["(case "," s (\\ _ _ unit))"])+"))]) s])]")))
    # one routine opens, tests and goes on: a test's true is a miss, its answer is unit, so an opening is a search that hits at once
    le=(f"[#lessThanInteger {Q} {AM}]") if n=="swap" else f"[#lessThanInteger [#lookupCoin $ $ {V}] [#unIData [#headList f]]]"
    te=f"(case [#equalsData a m] true "+(f"(case f (\\ p g {le}))" if n=="swap" else le)+")"
    S=f"(\\ s k x r (case (case {OP('x')} k) false (case r [s s k])))"      # answers false when it hits: a unit can't pick between two branches
    put(f"{n}-one",f"(\\ c [(\\ s [(\\ w (case (case {OP('c')} (\\ x l (case {OP('x')} (\\ _ t (case [#tailList l] [w [w [w (\\ m f (case {OUT} [w (\\ a v {te})]))]]]))))) unit)) [s s]]) {S}])")
    # one routine on lists, no function applied to itself: it opens the first record and hands on all its fields, then its continuation, then the rest. A miss is its own name
    W=f"(\\ k l (case l (\\ x [k {OP('x')} k])))"
    put(f"{n}-list",f"(\\ c [(\\ w [w (\\ h _ l (case h (\\ _ t [w [w [w (\\ d _ _ _ _ _ _ (case d (\\ m f [w (\\ e (case e (\\ a v (case {T('f')} w (\\ _ _ unit))))) {OUT}])))]] [#tailList l]]))) {OP('c')}]) {W}])")
    # the search as a helper that knows neither its own name nor its test: j2 LIST TEST, and a miss is j2
    put(f"{n}-help",f"[(\\ o [(\\ j [o [o (\\ _ t l {ch('[j '+OUT+' (\\ a v (case '+T('f')+' j (\\ _ _ unit)))]')})]]) (\\ l k [(case l [o k]) k])]) {O}]")
# counter-7775's search on the swap: only the address is named, the output's other fields and the rest of the list wait on the stack
B="[#unValueData (case b (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList)))]"
LE="(case f (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] "+B+"]]))"
CH=lambda b,pre="_ _ _":f"(case [#tailList l] [o [o [o (\\ m f {pre} {b})]]])"
TOP=lambda b:f"[(\\ o [o [o (\\ _ t l {b})]]) {O}]"
put("swap-stack",TOP(CH(f"[(\\ z [z z {OUT}]) (\\ z l (case l [o (\\ a (case [#equalsData a m] (\\ _ [z z]) (\\ b (case {LE} [z z] (\\ _ unit)))))]))]")))          # both misses leave the rest of the list under [z z]
put("swap-stackd",TOP(CH(f"[(\\ s [s {OUT} s]) (\\ l s [(case l [o (\\ a (case [#equalsData a m] (\\ _ s) (\\ b (case {LE} s (\\ _ _ unit)))))]) s])]")))      # self waits under the rest, a miss is s
put("swap-stackn",TOP(CH(f"[(\\ z [z z {OUT}]) (\\ z l (case l [o (\\ a (case [#equalsData a m] (\\ _ [z z]) (\\ b (case {LE} [z z] (\\ _ _ _ _ unit)))))]))]","")))  # the chain's three empty lists stay down too
put("swap-stackb",TOP(CH(f"[(\\ z [z z {OUT}]) (\\ z l (case l [o (\\ a b (case (case [#equalsData a m] false {LE}) [z z] (\\ _ unit)))]))]")))                    # one miss, b named

# time-lock: the search as such a helper; and the second-element opener doing the search's step
G="(\\ p [#unConstrData (case p (\\ _ #headList))])"
tl=lambda loop:f"(\\ c [(\\ g (case {OP('c')} (\\ x l (case (case [g (case [g l] (\\ _ g))] #dropList) (\\ w d {loop}))))) {G}])"
SG="[#unListData (case (case [#unConstrData x] (\\ _ [#dropList 7])) (\\ y (case [#lessThanInteger [#unIData (case [g [g [#unConstrData y]]] (\\ _ #headList))] [#unIData [#headList d]]] #headList)))]"
put("tl-help",tl(f"[(\\ j [j {SG} (\\ z (case [#equalsData z w] j (\\ _ _ unit)))]) (\\ l k [(case l k) k])]"))
put("tl-self",tl(f"[(\\ s [s {SG} s]) (\\ l s [(case l (\\ z (case [#equalsData z w] s (\\ _ _ unit)))) s])]"))
put("tl-list",tl(f"[(\\ s [s s {SG}]) (\\ s l (case l (\\ z (case [#equalsData z w] [s s] (\\ _ unit)))))]"))
