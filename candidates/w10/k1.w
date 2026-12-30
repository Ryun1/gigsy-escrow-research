; K1: ban 1 lifted only: K opens a record and hands head and tail on, chained
<\ ctx
<let (K (\ k x (case [#unConstrData x] (\ t f (case f k))))
      E (\ key raw (case [#unListData raw] [(\ q [q q]) (\ s h t (case [#equalsData key h] (case t [s s]) #headList))])))
[K [K (\ ins r1 r
<case r <\ red pr
<case pr {K <\ own jl n0
<case jl {K {K <\ creator dl n1 n2
<case [#dropList 6 r1] {K {K <\ bound none upper u
[(\ reds
 <case [#unConstrData red] <\ tag rf
 <case
  (case rf
  (\ winner extra
   (case [#equalsData creator [K (\ cred st [#headList (case [#unConstrData cred] #dropList)]) winner]]
      [(\ fee [#tailList [#unMapData reds]])
      (case [#unListData ins] [(\ q [q q]) (\ s i t [K (\ ref o (case [#equalsData own ref] (case t [s s])
         (case [#tailList r1] [E [#constrData tag [#mkCons winner [#mkCons (case o [K (\ la v n [#headList v])]) [#mkCons [#constrData tag extra] none]]]]])
          )) i] )])]))
  (case [#lessThanEqualsInteger [#unIData [K (\ time n time) bound]] [#unIData [#headList dl]]] tag))
  error unit
 )
 (case u [E creator])] )] ctx]
