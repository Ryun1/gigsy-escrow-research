; u20, with the payment search's result (#headList) used to take the winner's key: [P ks]
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
{(case [#unMapData (case u [W [#equalsData creator]])] {(\ _ others
{(case [#unConstrData red] {(\ tag fs
(case [O [O {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks
 (case fs
  (\ w _ (case rt error (case others error
     [#equalsData creator [(case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [O (\ _ #headList) [W [O (\ r rest (case [#equalsData own r] false (constr 1 rest)))] ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]]) ks]])))
  [#lessThanEqualsInteger [#unIData [#headList ks]] [#unIData [#headList dt]]])
 }] (case tag red range)] unit)
}]]
