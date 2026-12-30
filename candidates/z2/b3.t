; B3: everything happens inside the input search's own test, once it reaches the lock; one run of the search holds the other two
O = (\ k x (case [#unConstrData x] (\ t f (case f k))))
S = (\ f r (case [#unListData r] [(\ p [p p]) (\ s h t (case [f h] (case t [s s]) h))]))
LTE = (\ i s [#lessThanEqualsInteger [#unIData s] [#unIData [#headList z]]])
FINAL = (case [(case tag (case g #equalsData) {LTE}) [S [#equalsData c] sg] [#headList ss]] true)
VAL = [O (\ a #headList) [#headList lo]]
PAY = [#constrData tag [#mkCons w [#mkCons {VAL} [#unListData (data 82d87980d87a80)]]]]
AW = (case t error (case [#tailList [#unMapData [#headList H]]] error [S [#equalsData {PAY}] (case T (\ a #headList))]))
X = (case l (\ w t {AW}) v)
DISP = (case [#unConstrData red] (\ tag l [O [O (\ e m n (case [#unConstrData e] (\ g ss {FINAL})))] {X}]))
BODY = (case [#dropList 6 T] (\ v G (case G (\ sg H {DISP}))))
MAIN = (let (O {O} S {S}) [O [O (\ in T r (case r (\ red p (case p [O (\ ref q u (case q [O [O (\ c z x y [(\ i unit) [S [O (\ a lo (case [#equalsData ref a] false {BODY}))] in]])]]))]))))]])
