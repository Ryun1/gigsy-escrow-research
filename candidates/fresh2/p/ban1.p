; banned program 1: a two-level leftmost descent D used by three jobs (ctx->tx->inputs, option->datum->creator,
; and one shared by award and refund: redeemer->winner->credential or range->lower->bound); other openings inline
{(let (D (\ k d (case [#unConstrData d] (\ _ f (case f (\ h (case [#unConstrData h] (\ _ g (case g k))))))))
      W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
[D {(\ ins tx c
{(case c {(\ red pl
{(case pl {(\ pp n0 {(case [#unConstrData pp] {(\ _ pf {(case pf {(\ own ol
{(case ol {[D {(\ creator dt n1 n2
{(case [#dropList 6 tx] {(\ range u
{(let (rs (case u [W [#equalsData creator]]))
{(case [#unConstrData red] {(\ tag fs
[D {(\ y _ rt {(case [#unConstrData y] {(\ ctag ks {(case ks {(\ x _
 [(\ _ unit) (case tag
  (case rt error
  (case [#tailList [#unMapData rs]] error
  (case [#equalsData creator x]
   (case [#tailList tx] [W
        [#equalsData [#constrData ctag [#mkCons [#headList fs] [#mkCons
          [W (\ i (case [#unConstrData i] (\ _ if (case if (\ r rest (case [#equalsData own r] false
             (case rest (\ o _ (constr 1 [#tailList [#sndPair [#unConstrData o]]])))))))))
           ins]
             [#unListData (data 82d87980d87a80)]
          ]]]]]))))
  (case [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]] (\ _ error)))]
 } (case tag red (case fs error range))]
}]
