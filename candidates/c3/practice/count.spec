(all (one @tag)
  (first [#unListData @inputs] i [#equalsData @i.0 @own]
    (find [#unListData @outputs] o
      (alt (if [#equalsData @o.0 @i.1.0] (if [#equalsData @o.1 @i.1.1] [#equalsData @o.2 [#constrData 2 [#mkCons [#iData [#addInteger 1 [#unIData @d]]] nil]]] false) false)
           (if [#equalsData @o.2 [#constrData 2 [#mkCons [#iData [#addInteger 1 [#unIData @d]]] nil]]] (if [#equalsData @o.0 @i.1.0] [#equalsData @o.1 @i.1.1] false) false)))))
