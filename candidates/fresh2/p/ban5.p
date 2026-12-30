; step 3, banned, from zero: no record helper of any kind. The redeemer and what it points at come first, then the
; purpose and datum, then payment, key or time, and only then the poster's signature; the single-script check is last.
{(\ ctx {(let (W (\ p l (case [#unListData l] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) #headList))])))
{(case [#unConstrData ctx] {(\ _ c0 {(case c0 {(\ txd c {(case c {(\ red pl
{(case [#unConstrData txd] {(\ _ tx0 {(case tx0 {(\ ins tx {(case [#dropList 6 tx] {(\ range u
{(case [#unConstrData red] {(\ tag fs
{(case [#unConstrData (case tag red range)] {(\ _ a0 {(case a0 {(\ a rt
{(case [#unConstrData a] {(\ _ b0 {(case b0 {(\ y _
{(case [#unConstrData y] {(\ ctag ks {(case ks {(\ x _
{(case pl {(\ pp _ {(case [#unConstrData pp] {(\ _ pf {(case pf {(\ own ol
{(case ol {(\ opt _ {(case [#unConstrData opt] {(\ _ o0 {(case o0 {(\ dat _
{(case [#unConstrData dat] {(\ _ d0 {(case d0 {(\ creator dt
{(case
  (case
    (case fs
      (\ w _ (case rt error
        [(\ _ [#equalsData creator x]) (case [#tailList tx] [W [#equalsData [#constrData ctag [#mkCons w [#mkCons
          [#headList [#tailList [#sndPair [#unConstrData
            [W (\ i (case [#unConstrData i] (\ _ if (case if (\ r rest (case [#equalsData own r] false (constr 1 rest))))))) ins]]]]]
          [#unListData (data 82d87980d87a80)]]]]]])]))
      [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dt]]])
    [#unMapData (case u [W [#equalsData creator]])])
  (\ _ others (case fs (\ _ _ (case others error unit)) unit))
