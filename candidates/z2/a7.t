; A7: A6 on the whole field list of the transaction, so all three searches are case branches
O = (\ k x (case [#unConstrData x] (\ t f (case f k))))
S = (\ f r j (case [#unListData r] [(\ p [p p]) (\ s h t (case [f h] (case t [s s]) h))]))
N = [O (\ a #headList)]
LTE = (\ i s [#lessThanEqualsInteger [#unIData s] [#unIData [#headList z]]])
FINAL = (case [(case tag (case g #equalsData) {LTE}) (case G [S [#equalsData c]]) [#headList ss]] unit)
VAL = [(\ N [N [N (case T [S [O (\ a b [#equalsData ref a])]])]]) {N}]
PAY = [#constrData tag [#mkCons w [#mkCons {VAL} [#unListData (data 82d87980d87a80)]]]]
AW = (case t error (case [#tailList [#unMapData (case G (\ a #headList))]] error (case (case T (\ a #tailList)) [S [#equalsData {PAY}]])))
X = (case l (\ w t {AW}) v)
DISP = (case [#unConstrData red] (\ tag l [O [O (\ e m n (case [#unConstrData e] (\ g ss {FINAL})))] {X}]))
BODY = (case [#dropList 7 T] (\ v G {DISP}))
MAIN = (let (O {O} S {S}) [O (\ tx r (case [#unConstrData tx] (\ o T (case r (\ red p (case p [O (\ ref q u (case q [O [O (\ c z x y {BODY})]]))]))))))])
