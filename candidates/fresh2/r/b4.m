; both bans kept: tag chooses the action, signers searched last (the action is the last argument of that search)
@MAIN = (let (U @U L @L) [U [U (\ ins a y @Y)]])
@U = (\ k d (case [#unConstrData d] (\ _ f (case f k))))
@L = (\ p d k (case [#unListData d] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) k))]))
@Y = (case y (\ red p (case p [U (\ ref ds (case ds [U [U (\ creator dl @T)]]))])))
@T = (case [#tailList a] (\ outs b (case [#dropList 4 b] (\ range z (case z (\ sigs g (case [L [#equalsData creator] sigs @TAG] error (\ _ _ _ unit))))))))
@TAG = (case [#unConstrData red] (\ tag fs (case tag @A @R)))
@A = (case fs (\ winner [U (\ cred _ @CRED) winner]))
@CRED = (case [#unConstrData cred] (\ ct h (case [#equalsData [#headList h] creator] @INS)))
@INS = [L [U (\ r o (case [#equalsData ref r] false @OUT))] ins]
@OUT = (case o [U (\ _ vs _ (case [#unMapData [#headList g]] (\ _ [L [#equalsData @PAY] outs])))])
@PAY = [#constrData ct [#mkCons winner [#mkCons [#headList vs] [#unListData (data 82d87980d87a80)]]]]
@R = [U [U [U (\ st _ _ _ (case [#lessThanEqualsInteger [#unIData st] [#unIData [#headList dl]]] fs))]] range]
