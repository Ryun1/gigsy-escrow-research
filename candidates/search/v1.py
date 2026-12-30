from build import *
show("base",skel(let="letc"))
show("nested",skel())
show("lov",skel(lov=True))
PL="(\\ k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] (case t [s s]) h))])"
pl=dict(find=PL,sign="(case signers [find "+ID+" [f0 datum]])",outf="[find (\\ o (case [funded LOV_o] datum [f0 o])) addr]")
show("U1-quadratic",skel(**pl,order="f0 f1 cred ada find",own="(case ins [find (\\ i [f0 (case ins [find cred [cred i]])]) [f0 purpose]])"))
# U2: first with own cred must have own ref
show("U2-two-pass",skel(**pl,order="f0 f1 cred ada find",pre="own (case ins [find cred [cred (case ins [find f0 [f0 purpose]])]]) r (case [#equalsData [f0 purpose] [f0 own]] error unit)",own="own"))
# P predicates
FP="(\\ cmp p raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [p h] [(\\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])"
P=dict(find=FP,own="(case ins [find "+CRED+" (\\ i [#equalsData [f0 purpose] [f0 i]])])",sign="(case signers [find "+ID+" [#equalsData [f0 datum]]])")
show("P-pred",skel(**P,outf="[find "+ID+" (\\ o (case [funded LOV_o] false [#equalsData addr [f0 o]]))]"))
show("P-pred-eqfirst",skel(**P,outf="[find "+ID+" (\\ o (case [#equalsData addr [f0 o]] false [funded LOV_o]))]"))
# hit result used for the output
show("use-output",skel(paid="[f0 [f0 [f0 OUT]]]"))
# chk as a two-argument boolean
FC="(\\ chk k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case [chk h z] z)) (case t [s s])] h))])"
show("chk2",skel(find=FC,own="(case ins [find (\\ a b [#equalsData [f0 [f0 [f1 a]]] [f0 [f0 [f1 b]]]]) f0 [f0 purpose]])",sign="(case signers [find #equalsData "+ID+" [f0 datum]])",outf="[find #equalsData (\\ o (case [funded LOV_o] datum [f0 o])) addr]"))
# upd: miss -> [u h rec]
FU="(\\ u k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [u h (case t [s s])] h))])"
show("upd",skel(find=FU,order="f0 f1 cred ada find",own="(case ins [find (\\ a z (case [#equalsData [cred a] [cred z]] z)) f0 [f0 purpose]])",sign="(case signers [find (\\ a z z) "+ID+" [f0 datum]])",outf="[find (\\ a z z) (\\ o (case [funded LOV_o] datum [f0 o])) addr]"))
