; as u12 with [(\ q (case others q unit)) Z]: q fails when applied unless the refund made it
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
[(\ q (case [#tailList [#unMapData (case u [W [#equalsData creator]])]] q unit))
(case [#unConstrData red] {(\ tag fs
[O [O {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks {(case ks {(\ x _
 (case fs
  (\ w _ (case rt error
  (case [#equalsData creator x]
   (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [O (\ _ #headList) [W [O (\ r rest (case [#equalsData own r] false (constr 1 rest)))] ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]]))))
  (case [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]] (\ _ _ unit)))
 }] (case tag red range)]})]
}]]
