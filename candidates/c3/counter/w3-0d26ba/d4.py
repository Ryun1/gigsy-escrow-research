from d3 import *
BODY=lambda K,G="(case r W)",tail="_ ":r"[(case [#tailList q] W) [J (\ n _ _ r "+tail+r"[(\ G [G "+K+" "+OUTS+"]) "+G+"])] "+INS+"]"
# lead 1: [k V]; both continuations open V themselves
Kv=r"(\ V r (case "+SUBp(PICK.replace("v val","v [#headList V]"))+" error [G unit]))"
w("kV",prog(S2(hit="[k V]"),r"[(case [#tailList q] W) (\ V (case V [J (\ n _ _ r _ [(\ G [G "+Kv+" "+OUTS+r"]) (case r W)])])) "+INS+"]"))
# one redeemer proved by the search: a pair can't be opened, an empty tail gives back what it was given
Kg=r"(\ val _ r (case [#subtractInteger [#unIData [J (\ m _ m) "+PICK+"]] [#unIData n]] error (case "+M+r" (\ _ [G [G unit]]))))"
w("tailG",prog(S2(),BODY(Kg)))
# k handed round the loop, so a hit can pass the loop on and G needs no name
Sz=r"[J (\ key V _ [(\ z [z z]) (\ z k l (case l [J (\ a (case "+EQK+r" (\ _ [z z k]) [(case V k) [z z]]))] k))])]"
Kz=r"(\ val _ Z r (case "+SUBp(PICK)+" error [Z unit]))"
w("handZ",prog(Sz,r"[(case [#tailList q] W) [J (\ n _ _ _ r _ [(case r W) "+Kz+" "+OUTS+"])] "+INS+"]"))
# the opener takes the list, not the record; the end of a list gives unit. WRONG if no output matches: kept to see the size
O=r"(\ k L (case L (\ x (case [#unConstrData x] (\ _ f (case f k)))) unit))"
Slo=r"[J (\ key V _ k [(\ z [z z]) (\ z [J (\ a (case "+EQK+r" (\ _ [z z]) [k V]))])])]"
Klo=r"(\ V r (case [#subtractInteger [#unIData [J "+CL+r" (case r (\ v D (case [#equalsData v [#headList V]] error D)))]] [#unIData n]] error [G unit]))"
w("UNSAFE-listopener",r"[(\ J [(\ W (\ c (case [#unConstrData c] (\ _ [J (\ ins T q [W [#tailList q] [J (\ n _ _ r _ [(\ G [G "+Klo+" "+OUTS+"]) [W r]])] "+INS+"])])))) "+Slo+"]) "+O+"]")
