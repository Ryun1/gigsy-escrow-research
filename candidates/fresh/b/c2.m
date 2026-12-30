; a hit returns whatever waits for it: the rest of the transaction (signers), the empty
; list after an input's output (payment, read as "hit" one level up), or unit (inputs)
(let (V (\ f d (case [#unConstrData d] (\ t fs (case fs f))))
      find (\ p d [(\ s (case [#unListData d] [s s])) (\ s h t (case [p h] (case t [s s]) (\ x x)))]))
[V [V (\ ins m r
(case r (\ red r2
(case r2 [V (\ own z x
(case z [V [V (\ creator dl x x
(case [#dropList 6 m] (\ range l
(case (case l [find [#equalsData creator]]) (\ reds y
 (case [#unConstrData red] (\ tag fs
 (case fs {
  (\ w rest
   (case rest error (case [#tailList [#unMapData reds]] error
   [V {(\ cr x
   (case [#unConstrData cr] (\ ct k
   (case ct
   (case [#equalsData [#headList k] creator]
   [find {
     [V (\ r o (case [#equalsData own r] false
       (case o [V (\ x v
         [find {[#equalsData
       [#constrData tag [#mkCons w [#mkCons [#headList v]
          [#unListData (data 82d87980d87a80)} [#headList [#tailList m]}
     ins unit} w}
  {(case tag error [V {[V [V (\ a x x x
     (case [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]] unit)} range}
