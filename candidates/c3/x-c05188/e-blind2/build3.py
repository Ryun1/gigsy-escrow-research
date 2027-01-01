"""frame Z: the redeemers map is opened in the trunk; an award ends in its empty rest, a refund in its own tag 1"""
from build import *
LTE=RF[len("(case t error "):-1]
def progZ(aw,rf="(case %s t)"%LTE):
    s=prog("AWW",rf,wrap=lambda x:"(case %s error unit)"%x)
    s=s.replace("(let (reds (case sr [G [#equalsData c]]))","(case [#unMapData (case sr [G [#equalsData c]])] (\\ p zm").replace("AWW",aw)
    assert s.count("error unit)")==1; return s.replace("error unit)","error unit))")
drop=lambda cr:"(case [#unConstrData %s] #dropList)"%cr
Vs="[o %s %s]"%(S,INR)
FW="(case [#unConstrData w] (\\ _ #headList))"
if __name__=="__main__":
    show("Z1",progZ("(case [#equalsData c [G %s %s %s]] zm)"%(exp(Vs),OUTS,drop(FW))))
    OUT="[G %s %s]"%(exp("[o %s [#headList res]]"%S),OUTS)
    show("Z2",progZ("(case [#equalsData c [G [o (\\ j res (case [#equalsData j ref] false (constr 1 %s)))] ins]] zm)"%drop("(case [#unConstrData w] (\\ _ %s))"%OUT)))
