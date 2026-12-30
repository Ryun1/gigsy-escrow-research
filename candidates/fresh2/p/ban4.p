; banned program 4: the descent D also reports the inner tag, and starts from a list on the shared leg
; (redeemer's fields, or the range's fields), so the winner's credential needs no opening of its own
{(let (D (\ k d (case [#unConstrData d] (\ _ f (case f (\ h (case [#unConstrData h] (\ g i [(case i k) g])))))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[D {(\ ins tx _ c
{(case c {(\ red pl
{(case pl {(\ pp n0 {(case [#unConstrData pp] {(\ _ pf {(case pf {(\ own ol
{(case ol {[D {(\ creator dt _ n1 n2
{(case [#dropList 6 tx] {(\ range u
{(case [#unMapData (case u [W [#equalsData creator]])] {(\ _ others
{(case [#unConstrData red] {(\ tag fs
(case (case (case tag fs [#sndPair [#unConstrData range]]) [D {(\ x _ ctag _ rt
 (case fs
  (\ w _ (case rt error
   [(\ _ (case others error [#equalsData creator x])) (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [D (\ _ _ _ #headList) [W (\ i (case [#unConstrData i] (\ _ if (case if (\ r rest (case [#equalsData own r] false (constr 1 rest))))))) ins]]
             [#unListData (data 82d87980d87a80)]
          ]]]]])]))
  [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]])
 }]) unit)
}]
