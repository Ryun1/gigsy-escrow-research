(all (one @tag) (find [#unListData @outputs] x (alt
 (if [#equalsData @x.0 @d.0] [#lessThanEqualsInteger [#unIData @d.1] (case [#headList (case [#headList [#unMapData @x.1]] (\ _ #unMapData))] (\ _ #unIData))] false))))
