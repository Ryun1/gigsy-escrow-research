; one descent for award (redeemer->winner->credential) and refund (range->lower->bound), chosen by the redeemer's tag;
; award or refund afterwards by whether the redeemer has a field; the descent's leftover (empty only for a
; one-field redeemer) ties the two choices together
{(let (O (\ k d (case [#unConstrData d] (\ _ f (case f k))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[O [O {(\ ins tx c
{(case c {(\ red pl
{(case pl {[O {(\ own ol n0
{(case ol {[O {[O {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
{(let (rs (case u [W [#equalsData creator]]))
{(case [#unConstrData red] {(\ tag fs
[O [O {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks {(case ks {(\ x _
 [(\ _ unit) (case fs
  (\ w _ (case rt error
  (case [#tailList [#unMapData rs]] error
  (case [#equalsData creator x]
   (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [O (\ _ #headList) [W [O (\ r rest (case [#equalsData own r] false (constr 1 rest)))] ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]]))))) 
  (case [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]] (\ _ error)))]
 }] (case tag red range)]
}]]
