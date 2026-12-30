"""mk.py: writes the inverted designs i1..i9 from shared pieces"""
from pathlib import Path
H=Path(__file__).resolve().parent
C=dict(
DEFS="O (\\ k x (case (case [#unConstrData x] (\\ _ f f)) k)) F [O (\\ a _ a)] S (\\ t r (case [#unListData r] [(\\ p [p p]) (\\ s h u (case [t h] (case u [s s]) (\\ x x)))]))",
TOP="(let ({DEFS}) [O [O (\\ ins txr cr (case cr (\\ red more (case more [O (\\ own opt nil (case opt [O [O (\\ poster dl _ _ (case (case [#dropList 6 txr] (\\ range g (case (case g [S [#equalsData poster]]) (\\ rd _ {BODY})))) error unit))]]))]))))]])",
K="[#unListData (data 82d87980d87a80)]", NONE="(data d87a80)",
OUTS="(case txr (\\ _ #headList))",
START="[#unIData [F [F [F range]]]]", DL="[#unIData [#headList dl]]",
AFTER="[#lessThanInteger {DL} {START}]", LE="[#lessThanEqualsInteger {START} {DL}]",
W="w", KEY="[#headList (case [#unConstrData [F {W}]] #dropList)]",
NOTME="[#equalsData {KEY} poster]",
VAL="[#headList m]",
T="[O (\\ r res (case [#equalsData r own] false (case res [O (\\ _ m _ {ONE})])))]",
ONE="(case [#unMapData rd] (\\ _ [S {T2} {OUTS}]))",
FIND="[S {T} ins]",
WRAP="[#constrData 0 [#mkCons a nil]]",
)
P={}
# i1: the redeemer rebuilt from each output; the output's tail compared with value :: K; refund = redeemer equals None
P["i1"]=dict(W="a",BODY="(case [#equalsData red {NONE}] [{FIND} nil] {AFTER})",
 T2="[O (\\ a t (case [#equalsData red {WRAP}] false (case {NOTME} [#equalsData [#constrData 0 t] [#constrData 0 [#mkCons {VAL} {K}]]])))]")
# i2: both comparisons fused into one
P["i2"]=dict(P["i1"],T2="[O (\\ a t (case [#equalsData [#constrData 0 [#mkCons red [#mkCons {VAL} {K}]]] [#constrData 0 [#mkCons {WRAP} t]]] false (case {NOTME} true)))]")
# i3: base, but own reference read from the redeemers map's only key
BASE=dict(BODY="(case [#unConstrData red] (\\ tag fs (case fs (\\ w (case {NOTME} {FIND})) (case {LE} tag))))",
 T2="[#equalsData [#constrData tag [#mkCons w [#mkCons {VAL} {K}]]]]")
P["base"]=BASE
P["i3"]=dict(BASE,ONE="[S {T2} {OUTS}]",FIND="(case [#unMapData rd] (\\ pair none (case pair [O (\\ own _ _ (case none error [S {T} ins]))])))")
P["i3"]["FIND"]="(case [#unMapData rd] (\\ pair (case pair [O (\\ own _ _ [S {T} ins])])))"
# the hit eats the map's tail, so the redeemer's tail has to be tested as well: the payment's hit eats it
P["i3"]["ONE"]="[S {T2} {OUTS} e]"; P["i3"]["BODY"]="(case [#unConstrData red] (\\ tag fs (case fs (\\ w e (case {NOTME} {FIND})) (case {LE} tag))))"
# i4: own never opened: the purpose rebuilt from each input's reference and compared with the map's key
P["i4"]=dict(P["i3"],FIND="(case [#unMapData rd] (\\ pair (case pair (\\ key _ [S {T} ins]))))",
 T="[O (\\ r res (case [#equalsData key [#constrData 1 [#mkCons r nil]]] false (case res [O (\\ _ m _ {ONE})])))]")
# i5: redeemer opened only to choose; winner never named, whole output rebuilt from its own address
P["i5"]=dict(BASE,W="a",BODY="(case [#unConstrData red] (\\ tag fs (case fs (\\ _ {FIND}) (case {LE} tag))))",
 T2="(\\ o [O (\\ a _ (case [#equalsData red {WRAP}] false (case {NOTME} [#equalsData o [#constrData tag [#mkCons a [#mkCons {VAL} {K}]]]]))) o])")
# i6: as base, refund = redeemer equals None (K's second element would cost more than the constant)
P["i6"]=dict(BASE,BODY="(case [#equalsData red {NONE}] (case [#unConstrData red] (\\ tag fs (case fs (\\ w (case {NOTME} {FIND}))))) {AFTER})")
# i7: the poster's credential rebuilt and compared whole; the winner credential's tag proven by the payment, the redeemer's by a one-branch case
P["i7"]=dict(BASE,BODY="(case [#unConstrData red] (\\ tag fs (case fs (case tag (\\ w (case [#equalsData [F w] [#constrData 0 [#mkCons poster nil]]] (case [#unConstrData [F w]] (\\ t _ {FIND}))))) (case {LE} tag))))",
 T2="[#equalsData [#constrData t [#mkCons w [#mkCons {VAL} {K}]]]]")
# i8: outputs outside, inputs inside: each output is compared with the payment rebuilt from it and from the lock
P["i8"]=dict(BASE,BODY="(case [#unConstrData red] (\\ tag fs (case fs (\\ w (case {NOTME} (case [#unMapData rd] (\\ _ [S {T2} {OUTS}])))) (case {LE} tag))))",
 T2="(\\ o [S {T} ins nil])",T="[O (\\ r res (case [#equalsData r own] false (case res [O (\\ _ m _ [#equalsData o [#constrData tag [#mkCons w [#mkCons {VAL} {K}]]]])])))]")
if __name__=="__main__":
    for n,d in P.items():
        e={**C,**d}; s="{TOP}"
        while "{" in s:
            for k,v in e.items(): s=s.replace("{"+k+"}",v)
        (H/f"UNSAFE-{n}.src").write_text(s+"\n")
