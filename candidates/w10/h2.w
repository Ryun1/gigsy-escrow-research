; H2 (ban 2 only lifted), from D7: F fields of a record, J fields of the record at the head of a list; E finds a key in a list and hands back the NEXT transaction field:
; the signer search yields the redeemers map, whose tail (empty for a lone run) is the award's verdict. Payment search inside the input walk.
<\ ctx
<let (F (\ x (case [#unConstrData x] (\ t f f)))
      J (\ l [F [#headList l]])
      H (\ f raw (case [#unListData raw] [(\ q [q q]) (\ s h t (case [f h] (case t [s s]) #headList))])))
<case [F ctx] <\ tx r
<case r <\ red pr
<case [J pr] <\ own jl
<case [J [J jl]] <\ creator dl
<case [F tx] <\ ins r1
<case [#dropList 6 r1] <\ range u
<case [#unMapData (case u [H [#equalsData creator]])] <\ e y
<case [J [F range]] <\ bound none
<case [#unConstrData red] <\ tag rf
<case rf
  (\ winner extra
   (case [#equalsData creator [#headList (case [#unConstrData [#headList [F winner]]] #dropList)]]
      [(\ x unit) [H (\ i (case [F i] (\ ref o (case [#equalsData own ref] false [(\ fee y) (case [#tailList r1] [H [#equalsData [#constrData tag [#mkCons winner [#mkCons (case [J o] (\ la #headList)) [#mkCons [#constrData tag extra] none]]]]]])])))) ins]]))
  (case [#lessThanEqualsInteger [#unIData [#headList [F bound]]] [#unIData [#headList dl]]] (case tag error unit))
