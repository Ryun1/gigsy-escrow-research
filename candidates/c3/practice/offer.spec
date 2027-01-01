(all (one @tag)
  (any [#unListData @signed] x [#equalsData x @d.0]
    (all (none [#tailList [#unMapData @redeemers]])
      (find [#unListData @outputs] o
        (if [#equalsData @o.0.0 [#constrData 0 [#mkCons @d.0 nil]]]
            [#lessThanEqualsInteger [#unIData @d.1] (case [#headList (case [#headList [#unMapData @o.1]] (\ _ #unMapData))] (\ _ #unIData))] false)))))
