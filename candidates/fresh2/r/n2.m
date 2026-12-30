; bans kept. One search of the inputs serves both actions: the tag chooses what is asked of each input.
; An award asks "are you the lock, and is your payment there?"; a refund says yes to the first input, so it never walks them.
; That search is the last argument of the signer search.
@MAIN = (let (U @U L @L) [U [U (\ ins a y @Y)]])
@U = (\ k d (case [#unConstrData d] (\ _ f (case f k))))
@L = (\ p d k (case [#unListData d] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) k))]))
@Y = (case y (\ red p (case p [U (\ ref ds (case ds [U [U (\ creator dl @T)]]))])))
@T = (case [#tailList a] (\ outs b (case [#dropList 4 b] (\ range z (case z (\ sigs g [L [#equalsData creator] sigs [L @TAG ins (\ _ _ _ unit)]]))))))
@TAG = (case [#unConstrData red] (\ tag fs (case tag @A @R)))
@A = (case fs [U (\ cred _ rest (case [#unConstrData cred] (\ ct h (case [#equalsData [#headList h] creator] [U (\ r o (case [#equalsData ref r] false @OUT))]))))])
@OUT = (case o [U (\ _ vs _ (case (case [#unMapData [#headList g]] (\ _ [L [#equalsData @PAY] outs])) error rest))])
@PAY = [#constrData ct [#mkCons [#headList fs] [#mkCons [#headList vs] [#unListData (data 82d87980d87a80)]]]]
@R = [U [U [U (\ st _ _ _ (case [#lessThanEqualsInteger [#unIData st] [#unIData [#headList dl]]] (\ _ fs)))]] range]
