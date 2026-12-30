; the shared descent starts from a list: the redeemer's fields (award) or the transaction's fields from the range on (refund)
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(let (rs (case [#dropList 7 tx] [W [#equalsData creator]]))
{(case [#unConstrData red] {(\ tag fs
(case (case (case tag fs [#dropList 6 tx]) [O {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks {(case ks {(\ x _ (case fs
  (\ w _ (case rt error
  (case [#tailList [#unMapData rs]] error
   [(\ _ [#equalsData creator x]) (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [O (\ _ #headList) [W [O (\ r rest (case [#equalsData own r] false (constr 1 rest)))] ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]])])))
  [O (\ time _ [#lessThanEqualsInteger [#unIData time] [#unIData [#headList dt]]]) x])
 }]) unit)
}]]
