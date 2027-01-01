"""f3.py  frames that fetch cre or the deadline by the redeemer's tag from the datum's field list"""
from lib import *
D={}
def openF(s): return s.replace("[O [O (\\ cre dl nil _ (case","[O (\\ dat nil _ (case [#unConstrData dat] (\\ _ F (case").replace("unit))]]))]]))]","unit))]]))))]))]")
CR="[#headList F]"; SF="[W [#equalsData [#headList F]] [#headList g]]"
R="(\\ d [#lessThanEqualsInteger "+ST+" [#unIData d]])"
D["UNSAFE-alone-c"]=openF(prog(f"[(case fs (\\ w ex [#equalsData {KEY()}]) {R}) [{SF} [#dropList tag F]]]",end="unit"))
D["UNSAFE-alone-d"]=openF(prog(f"[(case fs (\\ w ex [#equalsData {KEY()}]) {R}) [(\\ _ [#headList [#dropList tag F]]) {SIG.replace('cre',CR)}]]",end="unit"))
D["UNSAFE-alone-e"]=prog(f"[(case fs (\\ w ex (\\ _ [#equalsData cre {KEY()}])) (\\ d [#lessThanEqualsInteger {ST} [#unIData d]])) [[W [#equalsData cre] [#headList g]] (case tag ins dl)]]",end="unit").replace("(case tag ins dl)","(case tag closed dl)")
one=lambda m,x="cre": f"(case [#tailList [#unMapData {m}]] error {x})"
D["UNSAFE-sign-c"]=openF(prog(f"[(case fs (\\ w ex {one(MAP,'[#equalsData '+KEY()+']')}) {R}) [#headList [#dropList tag F]]]",end="unit"))
D["UNSAFE-alone-r5"]=prog(f"[(case fs (\\ w ex (\\ _ (case [#tailList [#unMapData m]] error [#equalsData cre {KEY()}]))) (\\ d [#lessThanEqualsInteger {ST} [#unIData d]])) [[W [#equalsData cre] [#headList g]] (case tag closed dl)]]",end="unit").replace("[#unMapData m]",f"[#unMapData {MAP}]")
D["alone-r6"]=prog(f"[(case fs (\\ w ex [#equalsData {KEY()}]) [#lessThanEqualsInteger {ST}]) [(case tag (\\ m (case [#unMapData m] (\\ _ r (case r error cre)))) (\\ _ {DL})) {SIG}]]",end="unit")
for n,s in D.items(): assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
if __name__=="__main__": show(D)
