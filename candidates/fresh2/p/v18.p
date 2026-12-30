; as v16; the signer search's result (the redeemers) is opened at once, naming what follows the first entry
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(let (r6 [#dropList 6 tx])
{(case [#unMapData (case [#tailList r6] [W [#equalsData creator]])] {(\ _ others
{(case [#unConstrData red] {(\ tag fs
(case (case (case tag fs r6) [O {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks [(case fs
  (\ w _ (case rt error
  (case others error
   [(\ _ [#equalsData creator]) (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [O (\ _ #headList) [W [O (\ r rest (case [#equalsData own r] false (constr 1 rest)))] ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]])])))
  [O (\ time _ [#lessThanEqualsInteger [#unIData time] [#unIData [#headList dt]]])]) [#headList ks]]
 }]) unit)
}]]
