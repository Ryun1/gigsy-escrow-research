; split on the tag; the redeemer's field list waits: refund must find it empty, award opens it
(let (V (\ f d (case [#unConstrData d] (\ t fs (case fs f))))
      find (\ p d [(\ s (case [#unListData d] [s s])) (\ s h t (case [p h] (case t [s s]) (\ x x)))]))
[V [V (\ ins m r
(case r (\ red r2
(case r2 [V (\ own z x
(case z [V [V (\ creator dl x x
(case [#dropList 6 m] (\ range l
(case (case l [find [#equalsData creator]]) (\ reds y
(case {(case [#unConstrData red] (\ tag
 (case tag {
   (\ fs (case fs [V (\ cr x
   (case [#unConstrData cr] (\ ct k
   (case [#equalsData [#headList k] creator]
   [find {
     [V (\ r o (case [#equalsData own r] false
       (case o [V (\ x v x
         (case [#unMapData reds] (\ e
         [find {[#equalsData
       [#constrData ct [#mkCons [#headList fs] [#mkCons [#headList v]
          [#unListData (data 82d87980d87a80)} [#headList [#tailList m]}
     ins}
  {[V {[V [V (\ a x x x
     (case [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]] #nullList)} range}
 } error unit)
