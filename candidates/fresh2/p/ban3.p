; banned program 3 (last under the ban): D, one two-level leftmost descent, does four jobs: context->transaction->inputs,
; option->datum->creator, award/refund shared leaf, and the lock's value (address opened and ignored, value left over).
; Purpose and input are opened in place, once each in the text.
{(let (D (\ k d (case [#unConstrData d] (\ _ f (case f (\ h (case [#unConstrData h] (\ _ g (case g k))))))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[D {(\ ins tx c
{(case c {(\ red pl
{(case pl {(\ pp n0 {(case [#unConstrData pp] {(\ _ pf {(case pf {(\ own ol
{(case ol {[D {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
{(case [#unMapData (case u [W [#equalsData creator]])] {(\ _ others
{(case [#unConstrData red] {(\ tag fs
(case [D {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks {(case ks {(\ x _
 (case fs
  (\ w _ (case rt error
   [(\ _ (case others error [#equalsData creator x])) (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [D (\ _ _ #headList) [W (\ i (case [#unConstrData i] (\ _ if (case if (\ r rest (case [#equalsData own r] false (constr 1 rest))))))) ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]])]))
  [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]])
 } (case tag red range)] unit)
}]
