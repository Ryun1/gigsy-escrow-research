from v import *
best("base")
PF="""(\\ cmp p raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [p h] [(\\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])"""
P=dict(find=PF,sig="(case signers [find (\\ x x) [#equalsData [f0 datum]]])",own="(case ins [find (\\ i [f0 [f0 [f1 i]]]) (\\ i [#equalsData [f0 purpose] [f0 i]])])",
 payout="(case OUTS [find (\\ x x) (\\ o (case [#equalsData addr [f0 o]] false [funded VAL(o)]))])")
best("P predicate",**P)
P2=dict(P,payout="(case OUTS [find (\\ x x) (\\ o (case [funded VAL(o)] false [#equalsData addr [f0 o]]))])"); best("P funded first",**P2)
P3=dict(P,own="(case ins [find (\\ i [f0 [f0 [f1 i]]]) [(\\ e i [e [f0 i]]) [#equalsData [f0 purpose]]]])"); best("P eq shared",**P3)
# quadratic uniqueness, plain find
PL="(\\ k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] (case t [s s]) h))])"
U=dict(find=PL,helpers=[("f0",F0),("f1",F1),("ada","[#lookupCoin $ $]"),("find",None),("cred","(\\ i [f0 [f0 [f1 i]]])")],sig="(case signers [find (\\ x x) [cred purpose]])",
 own="(case ins [find (\\ i [f0 (case ins [find cred [cred i]])]) [f0 purpose]])",payout="(case OUTS [find (\\ o (case [funded VAL(o)] red [f0 o])) addr])",
 lets="funded [#lessThanEqualsInteger VAL([f1 OWN])]",R=DEF["R"].replace("datum","[f0 [f1 purpose]]"))
best("U1 quadratic",save="u1",**U)
H=[("hd","#headList"),("f0",F0.replace("#headList","hd")),("f1",F1.replace("#headList","hd")),("ada","[#lookupCoin $ $]"),("find",None)]
best("shared headList",helpers=H)
