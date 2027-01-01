from d2 import *
# k first: the [] that case leaves behind is the loop's first junk, the record's other fields are the next ones
def S3(nil="k"): return r"(\ k [J (\ key V [(\ z [z z]) (\ z _ l (case l [J (\ a (case "+EQK+" [z z] (case V k)))] "+nil+"))])])"
N3="(case s [W unit])"
K3=r"(\ val _ r (case "+SUBp(PICK)+" error "+N3+"))"
w("kf",prog(S3(),r"[(case [#tailList q] [W [J (\ n _ _ s _ [(case s [W "+K3+"]) "+OUTS+"])]]) "+INS+"]"))
# the inputs' rest left on the stack, eaten by the last walk's end
K3t=K3.replace("[W unit]",r"[W (\ _ unit)]")
w("kf_t",prog(S3(),r"[(case [#tailList q] [W [J (\ n _ _ s [(case s [W "+K3t+"]) "+OUTS+"])]]) "+INS+"]"))
# old value test as a pick, on two named fields
K4=r"(\ val _ r (case "+SUBp(r"(case r (\ v D (case D [#ifThenElse [#equalsData v val]])))")+" error [G unit]))"
w("rs_ite",prog(S2(),r"[(case [#tailList q] W) [J (\ n _ _ r _ [(\ G [G "+K4+" "+OUTS+"]) (case r W)])] "+INS+"]"))
