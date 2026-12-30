; as u11; the end is [#chooseList (redeemers after the first) unit Z]: Z is unit for a refund and a Data for an award,
; so an award with a second script returns a non-unit and fails, while a refund doesn't mind
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
[#chooseList [#tailList [#unMapData (case u [W [#equalsData creator]])]] unit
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
  (case [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]] unit))
 }] (case tag red range)]})]
}]]
