; c2, but the redeemer's own tail is the award's answer (must be empty), and the
; redeemer's tag is the refund's answer (must be 1)
(let (V (\ f d (case [#unConstrData d] (\ t fs (case fs f))))
      find (\ p d [(\ s (case [#unListData d] [s s])) (\ s h t (case [p h] (case t [s s]) (\ x x)))]))
[V [V (\ ins m r
(case r (\ red r2
(case r2 [V (\ own z x
(case z [V [V (\ creator dl x x
(case [#dropList 6 m] (\ range l
(case (case l [find [#equalsData creator]]) (\ reds y
(case {(case [#unConstrData red] (\ tag fs
 (case fs {
   [V (\ cr x
   (case [#tailList [#unMapData reds]] error
   (case [#unConstrData cr] (\ ct k
   (case ct
   (case [#equalsData [#headList k] creator]
   [find {
     [V (\ r o (case [#equalsData own r] false
       (case o [V (\ x v
         [find {[#equalsData
       [#constrData tag [#mkCons [#headList fs] [#mkCons [#headList v]
          [#unListData (data 82d87980d87a80)} [#headList [#tailList m]}
     ins}
  {[V {[V [V (\ a x x x
     (case [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]] tag)} range}
 } error unit)
