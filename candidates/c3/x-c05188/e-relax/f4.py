"""f4.py  last frames, and the start for the machine's control"""
from lib import *
D={}
# no deadline: the time range never opened, [None] built
s=prog(f"[(case fs {AW(b='tag')} (\\ l l)) [(case tag #unMapData (\\ _ fs)) {SIG}]]")
D["UNSAFE-dl-c"]=s.replace("(case [#dropList 6 tx] [O [O (\\ bnd closed _ g","(case [#dropList 7 tx] (\\ sg rest").replace("unit))]]))]]))]","unit))))]]))]").replace("closed","[#mkCons (data d87a80) nil]").replace("(case g [W [#equalsData cre]])","[W [#equalsData cre] sg rest]")
# no deadline, N named; the sign frame with the map read on both paths, fc's ending
D["UNSAFE-dl-aN"]=named(s)
# live with the end of the redeemers' check opened: any list is good
D["UNSAFE-alone-live"]=prog(f"[(case fs {AW('(\\ _ true)')} [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
# no poster: every hit is #tailList, the payment's result ends the award; map and value taken otherwise
Wt=Wh("#tailList")
Vt="[#headList [W [O (\\ r res (case [#equalsData r own] false (constr 1 (case [#unConstrData [#headList res]] (\\ _ f f)))))] ins]]"
D["UNSAFE-poster-b"]=prog(f"[(case fs (\\ w ex {KEY(pat=chr(92)+' kt _',v=Vt)}) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) (case [W [#equalsData cre] [#headList g] g] {H.replace(' _ #headList',' m _ m')})]]",w=Wt)
D["UNSAFE-poster-c"]=prog(f"[(case fs (\\ w ex {KEY(pat=chr(92)+' kt _',v=Vt)}) [#lessThanInteger {DL}]) (case g (\\ sg rest [(\\ _ (case tag [#unMapData [#headList rest]] {ST})) [W [#equalsData cre] sg]]))]",w=Wt)
for n,s in D.items(): assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
if __name__=="__main__": show(D)
