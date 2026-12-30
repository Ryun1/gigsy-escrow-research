from gen2 import *
# H loses the 'no extra award field' check (it lived in the return's case c). Two ways to put it back:
h2=dict(new,RET="(case c h h)")
mk("b7-h-check-in-return.src",h2,fin(opT(R("x")),c3(selK(Kr,ERR))))
FN="(\\ w n (case n error (\\ r u [find "+Kr+" r u w true])))"
mk("b8-h-check-in-select.src",new,fin(opT(R("x")),c3("(case (case tag "+OUT+" unit) (case fields "+FN+" range))")))
# g1: the fallback makes both sides EQUAL for tag 0: bind some = [f1 purpose], f0 f0 some = the poster's key
G=H.replace("datum [f0 [f1 purpose]]","some [f1 purpose]")
Ks=K.replace("datum","some"); Ds="[#unIData [f1 [f0 some]]]"
mk("g1-equal-fallback.src",old,fin("(case tag #equalsData (\\ _ _ [#lessThanEqualsInteger [#unIData "+c3("range")+"] "+Ds+"]))",c2(selK(Ks,"some")),SIG.replace("[f0 datum]","[f0 [f0 some]]")),head=G)
# h1: close the hole in the operator instead: tag 0 needs a field
mk("h1-op-needs-field.src",old,fin("(case tag (case fields (\\ _ _ #equalsData)) "+R("[f0 x]")+")",c2(sel("range"))))
