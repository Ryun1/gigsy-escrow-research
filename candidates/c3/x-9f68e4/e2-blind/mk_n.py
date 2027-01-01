# Four award layouts that never build the whole expected record; the rest is v3b's.
import pathlib
here = pathlib.Path(__file__).parent
V = "[O (\\ a1 #headList) [#headList t2]]"
OUTS = "(case t (\\ q #headList))"
NIL = "[#tailList [#unMapData [#headList r]]]"
END = "[#mkCons [#constrData tag n] cl]"
def ins(body): return "[F [O (\\ r1 t2 (case [#equalsData ref r1] false (case %s %s)))] ins]" % (body, NIL)
def outs(p): return "[F %s %s]" % (p, OUTS)
AW = {
 # n1: address first, then the output's tail as one list
 "n1": "(case tag %s)" % ins(outs("[O (\\ a u (case [#equalsData a w] false [#equalsData [#listData u] [#listData [#mkCons %s %s]]]))]" % (V, END))),
 # n2: rebuild the redeemer from the output's address, datum tag and script fields; value apart
 "n2": "(case tag (case n error %s))" % ins(outs("[O (\\ a u (case u (\\ v x (case x (\\ dd y (case [#equalsData v %s] false (case [#unConstrData dd] (\\ dt de [#equalsData red [#constrData dt [#mkCons a (case [#unConstrData [#headList y]] (\\ g l l))]]]))))))))]" % V)),
 # n3: put our address, datum and script into the output and compare with what we spent
 "n3": "(case tag %s)" % ins("(case t2 [O (\\ a1 t3 z %s)])" % outs("[O (\\ a u (case u (\\ v x (case [#equalsData a w] false (case [#equalsData [#listData x] [#listData %s]] false [#equalsData [#headList t2] [#constrData tag [#mkCons a1 [#mkCons v [#tailList t3]]]]])))))]" % END)),
 # n4: for an output, look for the input that is ours and compare the values there
 "n4": "(case tag (case %s error %s))" % (NIL, outs("[O (\\ a u (case [#equalsData a w] false (case u (\\ v x (case [#equalsData [#listData x] [#listData %s]] false [(\\ s [s s]) (\\ s l (case l [O (\\ r1 t2 (case [#equalsData ref r1] [s s] (\\ z [#equalsData v %s])))])) [#unListData ins]])))))]" % (END, V))),
}
T = """(let (O (\\ k d (case (case [#unConstrData d] (\\ g l l)) k))
      F (\\ p l [(\\ s [s s]) (\\ s l (case l (\\ h (case [p h] [s s] (\\ z unit))))) [#unListData l]]))
 [O [O (\\ ins t c (case [#dropList 6 t] [O [O (\\ ext cl y a (case a (\\ sigs r (case c (\\ red c2 (case c2 [O (\\ ref c3 (case c3 [O [O (\\ creator dl z1 z2 z3
   (case (case [#unConstrData red] (\\ tag args (case args (\\ w n
       [O (\\ cred q (case [#equalsData creator (case [#unConstrData cred] (\\ ct (case ct #headList)))] %s)) w])
     (case tag error [#lessThanEqualsInteger [#unIData (case [#unConstrData ext] (\\ g #headList))] [#unIData [#headList dl]]]))))
    [F [#equalsData creator] sigs]))]]))]))))))]]))]])
"""
for k, v in AW.items(): (here / f"{k}.src").write_text(T % v)
