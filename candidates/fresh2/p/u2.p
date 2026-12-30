{(\ ctx
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) h))]))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
{(case u {(\ sigs u2
{(let (q (case [#unListData sigs] [W [#equalsData creator]]))
{(case [#unConstrData red] {(\ tag fs {(case tag
 (case fs {(\ winner rt {(case rt error
  {(case [#unMapData [#headList u2]] {(\ _ t {(case t error
   [O {(\ cred _ {(case [#unConstrData cred] {(\ ctag ks
     {(case [#equalsData q [#headList ks]]
      [(\ _ unit) (case [#unListData [#headList [#tailList tx]]]
        [W [#equalsData [#constrData ctag [#mkCons winner [#mkCons
          [O (\ _ r (case r [O (\ _ v _ [#headList v])])) (case [#unListData ins] [W [O (\ r _ [#equalsData own r])]])]
          [#unListData (data 82d87980d87a80)]]]]]])]} winner]})
 {(case fs error
   [O [O [O {(\ start _ _ _ (case [#lessThanEqualsInteger [#unIData start] [#unIData [#headList dt]]] unit)}]] range]}] ctx]
