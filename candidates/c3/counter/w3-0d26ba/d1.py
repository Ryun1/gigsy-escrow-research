J=r"(\ k x (case [#unConstrData x] (\ _ f (case f k))))"
M="[#unMapData [#headList [#dropList 8 T]]]"
CL=r"(case "+M+r" (\ _ #chooseList))"
OUTS=r"[#unListData (case T (\ _ #headList))]"
INS="[#unListData ins]"; INFO=r"(case q (\ _ #headList))"
EQV="[#equalsData v val]"
SUB="[#subtractInteger [#unIData [J "+CL+" (case D [#ifThenElse "+EQV+"])]] [#unIData n]]"
def loop(hit,nil="unit",miss="[z z]"):
    return r"[(\ z [z z]) (\ z l (case l [J (\ a r (case [#equalsData a key] "+miss+" "+hit+"))] "+nil+"))]"
def prog(S,body): return r"[(\ J [(\ W [J [J (\ ins T q "+body+")]]) "+S+"]) "+J+"]"
def w(n,s):
    assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
    open(n+".src","w").write(s+"\n")
HIT=r"(\ t k [(case r (case V k)) t])"
S=r"[J (\ key V "+loop(HIT)+")]"
K=r"(\ val _ v D (case "+SUB+" error G))"
w("stk",prog(S,"[W "+INFO+" "+INS+r" [J (\ n _ _ o _ _ [(\ G [G "+OUTS+" "+K+"]) [W o]])]]"))
Kn=K.replace("error G","error [W o]")
w("stk_o2",prog(S,"[W "+INFO+" "+INS+r" [J (\ n _ _ o _ _ [W o "+OUTS+" "+Kn+"])]]"))
