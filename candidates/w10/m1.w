; M1: no search helper at all. The signer walk's hit is the rest of the program; one walk over (outputs, inputs) together settles the lock's own input and the payment
<\ ctx
<let (F (\ x (case [#unConstrData x] (\ t f f)))
      J (\ l [F [#headList l]]))
<case [F ctx] <\ tx r
<case r <\ red pr
<case [J pr] <\ own jl
<case [J [J jl]] <\ creator dl
<case [F tx] <\ ins r1
<case [#dropList 6 r1] <\ range u
<case u <\ sg rr
<case [#unListData sg] {(\ q [q q]) <\ s h t (case [#equalsData creator h] (case t [s s])
<case [#unMapData [#headList rr]] <\ e y
<case [J [F range]] <\ bound none
<case [#unConstrData red] <\ tag rf
<case
  (case rf
  (\ winner extra
   (case [#equalsData creator [#headList (case [#unConstrData [#headList [F winner]]] #dropList)]]
      (case [#unListData ins] [(\ q [q q [#unListData [#headList [#tailList r1]]]]) (\ g os i it (case [F i] (\ ref o (case [#equalsData own ref] (case it [g g os])
          (case os (\ h ot (case [#equalsData [#constrData tag [#mkCons winner [#mkCons (case [J o] (\ la #headList)) [#mkCons [#constrData tag extra] none]]]] h]
             [g g ot i it] y)))))))])))
  (case [#lessThanEqualsInteger [#unIData [#headList [F bound]]] [#unIData [#headList dl]]] tag))
  error unit
)
