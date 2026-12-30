; D5: one cursor J (fields of the record at the head of a list), no continuation helper; the input walk moves the cursor itself
<\ ctx
<let (J (\ l (case [#unConstrData [#headList l]] (\ t f f)))
      E (\ key raw (case [#unListData raw] [(\ q [q q]) (\ s h t (case [#equalsData key h] (case t [s s]) #headList))])))
<case [#unConstrData ctx] <\ _ c
<case [J c] <\ ins r1
<case [#tailList c] <\ red pr
<case [J pr] <\ own jl
<case [J [J jl]] <\ creator dl
[(\ reds
 <case [J [J [#dropList 6 r1]]] <\ bound none
 <case [#unConstrData red] <\ tag rf
 <case
  (case rf
  (\ winner extra
   (case [#equalsData creator [#headList (case [#unConstrData [#headList [J rf]]] #dropList)]]
      [(\ fee [#tailList [#unMapData reds]])
         (case [#tailList r1] [E [#constrData tag [#mkCons winner [#mkCons
            [#headList [#tailList [J [(\ q [q q]) (\ s l (case [J l] (\ ref o (case [#equalsData own ref] [s s [#tailList l]] o))))  [#unListData ins]]]]]
             [#mkCons [#constrData tag extra] none]]]]])]))
  (case [#lessThanEqualsInteger [#unIData [#headList (case [#unConstrData bound] (\ _ x x))]] [#unIData [#headList dl]]] tag))
  error unit
 )
 (case [#dropList 7 r1] [E creator])]
