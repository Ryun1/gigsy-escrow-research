; B1: A3's plan with two field readers, F = first field, N = second field
O = (\ k x (case [#unConstrData x] (\ t f (case f k))))
S = (\ f r (case [#unListData r] [(\ p [p p]) (\ s h t (case [f h] (case t [s s]) h))]))
N = [O (\ a #headList)]
F = [O (\ a b a)]
LTE = (\ i s [#lessThanEqualsInteger [#unIData s] [#unIData [N d]]])
FINAL = (case [(case tag (case g #equalsData) {LTE}) [S [#equalsData [F d]] sg] [#headList ss]] unit)
VAL = [N [N [S (\ i [#equalsData ref [F i]]) in]]]
PAY = [#constrData tag [#mkCons w [#mkCons {VAL} [#unListData (data 82d87980d87a80)]]]]
AW = (case t error (case [#tailList [#unMapData [#headList H]]] error [S [#equalsData {PAY}] (case T (\ a #headList))]))
X = (case l (\ w t {AW}) v)
DISP = (case [#unConstrData red] (\ tag l (case [#unConstrData [F [F {X}]]] (\ g ss {FINAL}))))
BODY = (case [#dropList 6 T] (\ v G (case G (\ sg H {DISP}))))
MAIN = (let (O {O} S {S} N {N} F {F}) [O [O (\ in T r (case r (\ red p (case p [O (\ ref q u (case q [O (\ d x y {BODY})]))]))))]])
