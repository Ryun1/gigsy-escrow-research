; b3 with a hit of unit: searches end the program, false is the refund's good answer
(let (V (\ f d (case [#unConstrData d] (\ t fs (case fs f))))
      find (\ p d [(\ s (case [#unListData d] [s s])) (\ s h t (case [p h] (case t [s s]) unit))]))
[V [V (\ ins m r
(case r (\ red r2
(case r2 [V (\ own z x
(case z [V [V (\ creator dl x x
(case [#dropList 6 m] [V [V (\ bound closed x l
(case l (\ sigs l
(case {
 (case [#unConstrData red] (\ tag fs
 (case fs {
  (\ w rest
   (case [#tailList [#unMapData [#headList l]]] error
   [V {(\ cr x
   (case [#unConstrData cr] (\ ct k
   (case ct
   (case [#equalsData [#headList k] creator]
   [find {
     [V (\ r o (case [#equalsData own r] false
       (case o [V (\ x v x
         (case {[find {[#equalsData
       [#constrData tag [#mkCons w [#mkCons [#headList v]
          [#mkCons [#constrData ct rest] closed} [#headList [#tailList m]]} true}
     ins} w}
  {(case tag error [V {(\ a x
     [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]]} bound}
 }
 [find [#equalsData creator] sigs]
