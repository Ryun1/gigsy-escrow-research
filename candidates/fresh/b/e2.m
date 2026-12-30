; c4 with the redeemers map's tail as the answer of the payment search
(let (V (\ f d (case [#unConstrData d] (\ t fs (case fs f))))
      find (\ p d [(\ s (case [#unListData d] [s s])) (\ s h t (case [p h] (case t [s s]) (\ x x)))]))
[V [V (\ ins m r
(case r (\ red r2
(case r2 [V (\ own z x
(case z [V [V (\ creator dl nil x
(case [#dropList 6 m] [V [V (\ bound closed x l
(case (case l [find [#equalsData creator]]) (\ reds y
(case {(case [#unConstrData red] (\ tag fs
 (case fs {
   (\ w [V {(\ cr x
   (case [#unConstrData cr] (\ ct k
   (case [#equalsData [#headList k] creator]
   [find {
     [V (\ r o (case [#equalsData own r] (constr 0)
       (case o [V (\ x v x
         (case [#unMapData reds] (\ e
         [find {[#equalsData
       [#constrData tag [#mkCons w [#mkCons [#headList v]
          [#mkCons [#constrData ct nil] closed} [#headList [#tailList m]}
     ins} w}
  {[V {(\ a x
     (case [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]] tag)} bound}
 } error unit)
