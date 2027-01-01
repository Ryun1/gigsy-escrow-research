"""mk.py: writes the built shapes (each a change of road in a best file)."""
from pathlib import Path
H=Path(__file__).parent
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"
PICK="(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))"
TS=f"(case (case [#equalsData a m] false [#lessThanEqualsInteger [#unIData [#headList f]] [#lookupCoin $ $ [#unValueData (case v {PICK})]]])"
TW=f"(case (case [#equalsData a m] false (case f (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData (case v {PICK})]]])))"
TW4=f"(case (case [#equalsData a m] false [#lessThanEqualsInteger [#unIData n] [#lookupCoin [#unBData p] [#unBData q] [#unValueData (case v {PICK})]]])"
OUT="[#unListData (case t (\\ _ #headList))]"
F={}
for n,T in (("shop",TS),("swap",TW)):
    LOOP=f"[(\\ s [(case {OUT} s) s]) [o (\\ a v r s {T} [(case r s) s] unit))]]"
    F[n+"-base"]=f"[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o [o (\\ m f _ _ _ {LOOP})]]]))]]) {O}]"
    # purpose given as a value: one leftover list less
    F[n+"-given"]=f"[(\\ o [o [o (\\ _ t i [o [o [o (\\ m f _ _ {LOOP})]] (case i (\\ _ #headList))])]]) {O}]"
    # purpose pushed on the opened outputs: nothing. tx waits, datum first
    F[n+"-datum-first"]=f"[(\\ o [o (\\ x i (case [#tailList i] [o [o [o (\\ m f _ _ _ [o (\\ _ t {LOOP}) x])]]]))]) {O}]"
    # opener that eats the list left by the one before
    L2=LOOP.replace("[o (\\ a v r s","(\\ x r s [o (\\ a v").replace("s] unit))]]","s] unit)) x r])]")
    F[n+"-absorb"]=f"[(\\ o (\\ c (case (case [#unConstrData c] #dropList) (\\ x i (case [#tailList i] [o [o [o (\\ m f [o (\\ _ t {L2}) x x])]]]))))) (\\ k x _ (case (case [#unConstrData x] #dropList) k))]"
    # direct: head of a list -> its fields; everything is a list
    F[n+"-listhead"]=f"[(\\ h (\\ c (case [#unConstrData c] (\\ _ l (case [h [h [h [#tailList [#tailList l]]]]] (\\ m f (case [h l] (\\ _ t [(\\ s [s s {OUT}]) (\\ s l (case [h l] (\\ a v {T} [s s [#tailList l]] unit))))])))))))) (\\ l (case [#unConstrData [#headList l]] #dropList))]"
    # opener that goes down by itself while there is one field
    F[n+"-descend"]=f"[(\\ w [(\\ o [o [o (\\ _ t i (case [#tailList i] [o (\\ m f _ _ _ {LOOP})]))]]) [w w]]) (\\ w k x (case (case [#unConstrData x] #dropList) (\\ a r [#chooseList r [w w k] k a r])))]"
    # the road down as data: a list of field numbers, read by one loop. [red, purpose] is wrapped as context
    F[n+"-path"]=f"[(\\ w (\\ c (case [w w (data 8302000000) c] error))) unit]"
# all fields of the datum on the stack
LOOP=f"[(\\ s [(case {OUT} s) s]) [o (\\ a v r s {TW4} [(case r s) s] unit))]]"
SP="(\\ w k l (case l (\\ a r [w w [k a] r]) k))"
F["swap-spread"]=f"[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o (\\ d _ _ _ [(\\ w [w w (\\ m p q n {LOOP}) (case [#unConstrData d] #dropList)]) {SP}])]]))]]) {O}]"
F["swap-named"]=F["swap-base"].replace(TW,TW4).replace("(\\ m f _ _ _ ","(\\ m f _ _ _ (case f (\\ p g (case g (\\ q z (case z (\\ n _ ").replace("unit))]])]]]","unit))]]))))))])]]]")
for n in list(F):
    if n.endswith("-path") or n=="swap-named": del F[n]
for n,s in F.items(): (H/f"{n}.src").write_text(s+"\n")
