(all (one @tag) (none [#tailList [#unMapData @redeemers]])
  (first [#unListData @inputs] i [#equalsData @i.0 @own]
    (first [#unListData @outputs] o [#equalsData @o.0 @i.1.0]
      (all [#equalsData @o.1 @i.1.1]
           [#equalsData @o.2 [#constrData 2 [#mkCons [#iData [#addInteger 1 [#unIData @d]]] nil]]]
           (never o_rest y [#equalsData @y.0 @i.1.0])))))
