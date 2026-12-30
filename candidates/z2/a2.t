; A2: named "second field" opener ending in a bare headList; dispatch by the redeemer's tag, the third record's tag only checked in an award
O = (\ k x (case [#unConstrData x] (\ t f (case f k))))
S = (\ f r (case [#unListData r] [(\ p [p p]) (\ s h t (case [f h] (case t [s s]) h))]))
N = [O (\ a #headList)]
LTE = (\ i s [#lessThanEqualsInteger [#unIData s] [#unIData [#headList z]]])
FINAL = (case [(case tag (case g #equalsData) {LTE}) [S [#equalsData c] sg] [#headList ss]] unit)
VAL = [N [N [S [O (\ a b [#equalsData ref a])] in]]]
PAY = [#constrData tag [#mkCons w [#mkCons {VAL} [#unListData (data 82d87980d87a80)]]]]
AW = (case t error (case [#tailList [#unMapData [#headList H]]] error [S [#equalsData {PAY}] [#headList [#tailList T]]]))
X = (case l (\ w t {AW}) v)
DISP = (case [#unConstrData red] (\ tag l [O [O (\ e m n (case [#unConstrData e] (\ g ss {FINAL})))] {X}]))
BODY = (case [#dropList 6 T] (\ v G (case G (\ sg H {DISP}))))
MAIN = (let (O {O} S {S} N {N}) [O [O (\ in T r (case r (\ red p (case p [O (\ ref q u (case q [O [O (\ c z x y {BODY})]]))]))))]])
