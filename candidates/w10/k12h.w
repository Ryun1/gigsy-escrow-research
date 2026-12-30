; K12h (as K12f, discarded value is a delayed error, 8 bits): bans 1 and 2 lifted: K chain, H search with a test function; the input search's test is the payment search, whose answer is the rest of the redeemers map
<let (K (\ k x (case [#unConstrData x] (\ t f (case f k))))
      H (\ f raw (case [#unListData raw] [(\ q [q q]) (\ s h t (case [f h] (case t [s s]) #headList))])))
[K [K <\ ins r1 r
<case r <\ red pr
<case pr {K <\ own jl n0
<case jl {K {K <\ creator dl n1 n2
<case [#dropList 6 r1] {K {K <\ bound none upper u
<case [#unMapData (case u [H [#equalsData creator]])] <\ e y
 <case [#unConstrData red] <\ tag rf
 {(\ x unit) (case rf
  (\ winner extra
   (case [#equalsData creator [K (\ cred st [#headList (case [#unConstrData cred] #dropList)]) winner]]
      [H [K (\ ref o (case [#equalsData own ref] false
           [(\ fee y)
         (case [#tailList r1] [H [#equalsData [#constrData tag [#mkCons winner [#mkCons [K (\ la #headList) [#headList o]] [#mkCons [#constrData tag extra] none]]]]]])
          ]))] ins]))
  (case [#lessThanEqualsInteger [#unIData [K (\ time n time) bound]] [#unIData [#headList dl]]] (case tag error (~ error))))
]]
