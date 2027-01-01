from d1 import *
EQK="[#equalsData a key]"
def S2(hit="(case V k)",nil="k"): return r"[J (\ key V _ k [(\ z [z z]) (\ z l (case l [J (\ a (case "+EQK+r" (\ _ [z z]) "+hit+"))] "+nil+"))])]"
PICK=r"(case r (\ v (case [#equalsData v val] error #headList)))"
def SUBp(p): return "[#subtractInteger [#unIData [J "+CL+" "+p+"]] [#unIData n]]"
K2=r"(\ val _ r (case "+SUBp(PICK)+" error [G unit]))"
w("rs",prog(S2(),r"[(case [#tailList q] W) [J (\ n _ _ r _ [(\ G [G "+K2+" "+OUTS+"]) (case r W)])] "+INS+"]"))
K2b=K2.replace("[G unit]","[(case s W) unit]")
w("rs_o2",prog(S2(),r"[(case [#tailList q] W) [J (\ n _ _ s _ [(case s W) "+K2b+" "+OUTS+"])] "+INS+"]"))
