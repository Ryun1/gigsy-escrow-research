; D7: F fields of a record, J fields of the record at the head of a list; E finds a key in a list and hands back the NEXT transaction field:
; the signer search yields the redeemers map, whose tail (empty for a lone run) is the award's verdict. Payment search inside the input walk.
<\ ctx
<let (F (\ x (case [#unConstrData x] (\ t f f)))
      J (\ l [F [#headList l]])
      E (\ key raw (case [#unListData raw] [(\ q [q q]) (\ s h t (case [#equalsData key h] (case t [s s]) #headList))])))
<case [F ctx] <\ tx r
<case r <\ red pr
<case [J pr] <\ own jl
<case [J [J jl]] <\ creator dl
<case [F tx] <\ ins r1
<case [#dropList 6 r1] <\ range u
<case [#unMapData (case u [E creator])] <\ e y
<case [#unConstrData red] <\ tag rf
<case
  (case rf
  (\ winner extra
   (case [#equalsData creator [#headList (case [#unConstrData [#headList [F winner]]] #dropList)]]
      (case [#unListData ins] [(\ q [q q]) (\ s i t (case [F i] (\ ref o (case [#equalsData own ref] (case t [s s])
         [(\ fee y) (case [#tailList r1] [E [#constrData tag [#mkCons winner [#mkCons (case [J o] (\ la #headList)) [#mkCons [#constrData tag extra] [#mkCons [#constrData 1 extra] extra]]]]]])]
          ))))])))
  (case [#lessThanEqualsInteger [#unIData [#headList [J [J [F range]]]]] [#unIData [#headList dl]]] tag))
  error unit
