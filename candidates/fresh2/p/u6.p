{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
{(let (rs (case u [W [#equalsData creator]]))
{(case [#unConstrData red] {(\ tag fs {(case tag
 (case fs {(\ winner rt {(case rt error
  {(case [#tailList [#unMapData rs]] error
   [O {(\ cred _ {(case [#unConstrData cred] {(\ ctag ks
     {(case [#equalsData creator [#headList ks]]
      [(\ _ unit) (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons winner [#mkCons
          [W [O (\ r rest (case [#equalsData own r] false
             (case rest [O (\ _ v _ (constr 1 v))])))] ins]
             [#unListData (data 82d87980d87a80)]
          ]]]]])]} winner]})
 {(case fs error
   [O [O [O {(\ start _ _ _ (case [#lessThanEqualsInteger [#unIData start] [#unIData [#headList dt]]] unit)}]] range]}
}]]
