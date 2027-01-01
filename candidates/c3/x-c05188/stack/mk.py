"""mk.py: stack layouts of swap and shop, from pieces. Prices: tools-b87ff1/check.sh"""
from pathlib import Path; H=Path(__file__).parent
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"; O1="(\\ k x [(case (case [#unConstrData x] #dropList) k) k])"
OUT="[#unListData (case t (\\ _ #headList))]"; MAP="[#unMapData [#headList [#dropList 8 t]]]"; PICK=f"(case {MAP} (\\ _ #chooseList))"
VAL=f"[#unValueData (case v {PICK})]"
X={"swap":f"(case f (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] {VAL}]]))",
   "swap848":f"(case f (\\ p g (case g (\\ n u [#lessThanEqualsInteger [#unIData [#headList u]] [#lookupCoin [#unBData p] [#unBData n] {VAL}]]))))",
   "shop":f"[#lessThanEqualsInteger [#unIData [#headList f]] [#lookupCoin $ $ {VAL}]]"}
F={}
for n,x in X.items():
    T=f"(case [#equalsData a m] false {x})"
    P=lambda b,o=O:f"[(\\ o [o [o (\\ _ t i {b})]]) {o}]"
    C=lambda b,j="_ _ _ ":f"(case [#tailList i] [o [o [o (\\ m f {j}{b})]]])"
    F[n+"-base"]=P(C(f"[(\\ s [(case {OUT} s) s]) [o (\\ a v r s (case {T} [(case r s) s] unit))]]"))
    # the datum opened inside the loop's start: the next output and the rest wait under the datum's fields, and it is opened again on a miss
    F[n+"-chain-in-loop"]=P(f"[(\\ s (case {OUT} [s s])) (\\ s "+C(f"[o (\\ a v r (case {T} (case r [s s]) unit))]")+")]")
    # the datum chain returns the search as a value: opened once
    F[n+"-chain-as-value"]=P(f"[(\\ s [(case {OUT} s) s]) "+C(f"[o (\\ a v r s (case {T} [(case r s) s] unit))]")+"]")
    # the test answers with the rest itself; a hit is the number 2, third branch. Refuses good ones: a case with three branches never takes a list
    F["UNSAFE-"+n+"-rest-as-answer"]=P(C(f"[(\\ s (case {OUT} [s s])) (\\ s [o (\\ a v r (case (case [#equalsData a m] r (case {x} r 2)) [s s] error unit))])]"))
    # the map's tail is the test's true: more than one entry is a miss for every output
    y=x.replace(PICK,"#").replace("(case v #)","[#headList v]")
    F[n+"-tail-as-true"]=P(C(f"[(\\ s (case {OUT} [s s])) (\\ s [o (\\ a v r (case (case [#equalsData a m] false (case {y} false [#tailList {MAP}])) (case r [s s]) unit))])]"))
    # the waiting equality has a name, the maker none
    F[n+"-waiting-equal"]=P(f"(case [#tailList i] [o [o [o (\\ m [(\\ e f _ _ _ [(\\ s (case {OUT} [s s])) (\\ s [o (\\ a v r (case {T.replace('[#equalsData a m]','[e a]')} (case r [s s]) unit))])]) [#equalsData m]])]]])")
    # opener that hands its action over first and skips one, so an opener inside an opener takes it unseen
    F[n+"-self-first"]=f"(\\ c [(\\ o [o [o (\\ _ _ t i (case [#tailList i] [o [o [o (\\ _ m f _ _ _ (case {OUT} [o (\\ z a v r (case {T} (case r [o z unit]) unit)) unit]))]] unit]))] unit c]) (\\ k _ x (case (case [#unConstrData x] #dropList) [k k]))])"
for n,s in F.items():
    assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
    (H/f"{n}.src").write_text(s+"\n")
