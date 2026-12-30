; K12f: bans 1 and 2 lifted: K chain, H search with a test function; the input search's test is the payment search, whose answer is the rest of the redeemers map
<let (K (\ k x (case [#unConstrData x] (\ t f (case f k))))
      H (\ f raw (case [#unListData raw] [(\ q [q q]) (\ s h t (case [f h] (case t [s s]) #headList))])))
[K [K <\ ins r1 r
<case r <\ red pr
<case pr {K <\ own jl n0
<case jl {K {K <\ creator dl n1 n2
<case [#dropList 6 r1] <\ range u
<case [#unMapData (case u [H [#equalsData creator]])] <\ e y
 <case [#unConstrData red] <\ tag rf
 <case rf
  (\ winner extra
   (case [#equalsData creator [K (\ cred st [#headList (case [#unConstrData cred] #dropList)]) winner]]
      [(\ x unit) [H [K (\ ref o (case [#equalsData own ref] false
           [(\ fee y)
         (case [#tailList r1] [H [#equalsData [#constrData tag [#mkCons winner [#mkCons [K (\ la #headList) [#headList o]] [#mkCons [#constrData tag extra] [#mkCons [#constrData 1 extra] extra]]]]]]])
          ]))] ins]]))
  (case [#lessThanEqualsInteger [#unIData [K [K [K (\ time n none upper time)]] range]] [#unIData [#headList dl]]] (case tag error unit))
]]
