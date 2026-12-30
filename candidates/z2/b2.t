; B2: the validity range is opened for awards too: its closure is the payment's None, and the winner's leftovers make NoDatum
O = (\ k x (case [#unConstrData x] (\ t f (case f k))))
S = (\ f r (case [#unListData r] [(\ p [p p]) (\ s h t (case [f h] (case t [s s]) h))]))
N = [O (\ a #headList)]
LTE = (\ i s [#lessThanEqualsInteger [#unIData s] [#unIData [#headList z]]])
FINAL = (case [(case tag (case g #equalsData) {LTE}) [S [#equalsData c] [#headList G]] [#headList ss]] unit)
VAL = [N [N [S [O (\ a b [#equalsData ref a])] in]]]
PAY = [#constrData tag [#mkCons w [#mkCons {VAL} [#mkCons [#constrData tag t] m]]]]
AW = (case [#tailList [#unMapData (case G (\ a #headList))]] error [O (\ a b j a) w [S [#equalsData {PAY}] (case T (\ a #headList))]])
X = (case l (\ w t {AW}) e)
DISP = (case [#unConstrData red] (\ tag l (case [#unConstrData {X}] (\ g ss {FINAL}))))
BODY = (case [#dropList 6 T] [O [O (\ e m n G {DISP})]])
MAIN = (let (O {O} S {S} N {N}) [O [O (\ in T r (case r (\ red p (case p [O (\ ref q u (case q [O [O (\ c z x y {BODY})]]))]))))]])
