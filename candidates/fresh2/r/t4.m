; ban lifted: split on the fields. (case [#unConstrData cred] #dropList) is the credential's fields when its tag is 0,
; and drops the hash when it's 1, so #headList then fails: the key check costs no names. The redeemer's tag is the payment's outer tag.
@MAIN = (let (U @U L @L) [U [U (\ ins a y @Y)]])
@U = (\ k d (case [#unConstrData d] (\ _ f (case f k))))
@L = (\ p d k (case [#unListData d] [(\ s [s s]) (\ s h t (case [p h] (case t [s s]) k))]))
@Y = (case y (\ red p (case p [U (\ ref ds (case ds [U [U (\ creator dl _ @T)]]))])))
@T = (case [#tailList a] (\ outs b (case [#dropList 4 b] (\ range z (case (case z [L [#equalsData creator]]) (\ rdm _ @TAG))))))
@TAG = (case [#unConstrData red] (\ tag fs (case (case fs @A @R) error (\ _ _ unit))))
@A = (\ winner [U (\ cred _ (case [#equalsData [#headList (case [#unConstrData cred] #dropList)] creator] @INS)) winner])
@INS = [L [U (\ r o (case [#equalsData ref r] false @OUT))] ins]
@OUT = (case o [U (\ _ vs _ (case [#unMapData rdm] (\ _ [L [#equalsData @PAY] outs])))])
@PAY = [#constrData tag [#mkCons winner [#mkCons [#headList vs] [#unListData (data 82d87980d87a80)]]]]
@R = [U [U [U (\ st _ _ _ (case [#lessThanEqualsInteger [#unIData st] [#unIData [#headList dl]]] tag))]] range]
