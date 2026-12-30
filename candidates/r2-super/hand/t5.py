from var import *
W=open('hand/ds.src').read()
# go helper: loop continuation passed instead of self
e=rep(W,("start (\\ p raw (case [#unListData raw] [p p]))","go (\\ p l (case l [p p])) start (\\ p raw [go p [#unListData raw]])"),
 ("(\\ s h t (case [g h] (case t [s s]) (\\ y unit)))","(\\ s h (case [g h] [go s] (\\ x y unit)))"),("(case tl [s s])","[go s tl]"))
sc("g1",e)
# F2 done branch returning via builtin, unit at top
e=rep(W,("(\\ sw (case sg [search [#equalsData poster]]))","(\\ sw [(\\ q unit) (case sg [search [#equalsData poster]])])"),("(\\ y unit)","#equalsData"),
 ("(case (case [#tailList txr]","[(\\ q (case tag extra)) (case [#tailList txr]"),("]]) (case tag extra))","]])]"))
sc("g2",e)
