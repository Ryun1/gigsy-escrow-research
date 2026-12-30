; b4 with a constant for [NoDatum, None] and the range left closed on an award
(let (V (\ f d (case [#unConstrData d] (\ t fs (case fs f))))
      find (\ p d [(\ s (case [#unListData d] [s s])) (\ s h t (case [p h] (case t [s s]) unit))]))
[V [V (\ ins m r
(case r (\ red r2
(case r2 [V (\ own z x
(case z [V [V (\ creator dl x x
(case [#dropList 6 m] (\ range l
(case l (\ sigs l
(case {
 (case [#unConstrData red] (\ tag fs
 (case fs {
  (\ w rest
   (case rest error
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
          [#unListData (data 82d87980d87a80)} [#headList [#tailList m]]} true}
     ins} w}
  {(case tag error [V {[V [V (\ a x x x
     [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]]} range}
 }
 [find [#equalsData creator] sigs]
