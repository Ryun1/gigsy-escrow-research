from var import *
W=open('hand/ds.src').read()
# e1: ct test with u-style; e2: P with first dropped etc
e=rep(W,("(case [#unConstrData [first win]] (\\ ct (case ct #headList #listData)))","[first [first win]]"))
sc("lb1",e)
# refund via case dl + first; lam-pad orders
e=rep(W,("[#unIData [#headList dl]]","[#unIData (case dl (\\ a b a))]"))
sc("e2",e)
# order of sequencing: (case PAY (case tag extra)) -> (case tag (case PAY extra))
e=rep(W,("(case (case [#tailList txr]","(case tag (case (case [#tailList txr]"),("]]) (case tag extra))","]]) extra))"))
sc("e3",e)
# K shared between first and dl
e=rep(W,("[#headList dl]","(case dl k)"),("first [open (\\ a b a)]","k (\\ a b a)"),("[first win]","[open k win]"),("[first [first [first range]]]","[open k [open k [open k range]]]"))
sc("e4",e)
