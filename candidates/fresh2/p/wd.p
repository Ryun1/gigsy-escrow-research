; award from wb: the single-script check sits where the award's redeemer is chosen, so the constant's padding is short
; award and refund both end in a comparison that must be false (creator = winner's key; start <= deadline): one case for both
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
{(case [#unMapData (case u [W [#equalsData creator]])] {(\ _ others
{(case [#unConstrData red] {(\ tag fs
(case [O [O {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks [(case fs
  (\ w _ [(\ _ (case rt error [#equalsData creator])) (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [O (\ _ #headList) [W [O (\ r rest (case [#equalsData own r] false (constr 1 rest)))] ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]])])
  (\ x [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]])) [#headList ks]]
 }] (case tag (case others error red) range)] unit)
}]]
