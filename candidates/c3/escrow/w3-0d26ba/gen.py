"""Writes every layout of this folder from shared pieces (no search)."""
from pathlib import Path
D=Path(__file__).resolve().parent
W=r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))"
O=r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"
C="[#unListData (data 82d87980d87a80)]"
V=r"[O (\ _ #headList) [W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
OUTS=r"(case tx (\ _ #headList))"
DL="[#unIData [#headList dl]]"
MAP="[#unMapData (case u [W [#equalsData cre]])]"
def E(kt="kt",w="w",tail=C): return f"[#constrData {kt} [#mkCons {w} [#mkCons {V} {tail}]]]"
def A(e): return rf"[#equalsData cre (case [#unConstrData c] (\ kt [W [#equalsData {e}] {OUTS}]))]"
R=f"[#lessThanEqualsInteger [#unIData c] {DL}]"
def prog(rng,body,w=W,o=O,own="own"):
    return rf"(let (W {w} O {o}) [O [O (\ ins tx cr (case cr (\ red more (case more [O (\ {own} opt _ (case opt [O [O (\ cre dl _ _ (case [#dropList 6 tx] {rng.replace('@',body)}))]]))]))))]])"
low=r"[O (\ low _ u @)]"
F={}
F['ref']=prog(low,rf"(case (case [#unConstrData red] (\ tag (case {MAP} (\ _ [O (\ w [O (\ c _ (case (case tag {A(E())} {R}) #chooseList)) w]) (case tag red low)])))) error unit)")
# third opening shared by both paths
F['s8']=prog(r"(\ rg u @)",rf"(case (case [#unConstrData red] (\ tag (case {MAP} (\ _ [O (\ w [O (\ c _ (case (case [#unConstrData c] (\ kt cs (case tag [#equalsData cre [W [#equalsData {E()}] {OUTS} cs]] [#lessThanEqualsInteger [#unIData [#headList cs]] {DL}]))) #chooseList)) w]) (case tag red rg)])))) error unit)")
# lower bound opened for everybody, part on fields, no constant
nd="[#mkCons [#constrData tag rest] lt]"
F['s1s5']=prog(r"[O [O (\ kind lt _ u @)]]",rf"(case (case [#unConstrData red] (\ tag f (case {MAP} (\ _ mt (case (case tag (case f (\ w rest [O (\ c _ {A(E(tail=nd))}) w])) [O (\ c _ {R}) kind]) (case tag mt f)))))) error unit)")
# the address's rest as the chooser; the redeemer's rest proved in NoDatum's place
nd6="[#mkCons [#constrData tag rest] [#unListData (data 81d87a80)]]"
F['s6']=prog(low,rf"(case (case {MAP} (\ _ (case [#unConstrData red] (\ tag [O (\ w rest [O (\ c (case (case tag {A(E(tail=nd6))} {R}) #chooseList)) w]) (case tag red low)])))) error unit)")
F['UNSAFE-s6-rest']=prog(low,rf"(case (case {MAP} (\ _ (case [#unConstrData red] (\ tag [O (\ w _ [O (\ c (case (case tag {A(E())} {R}) #chooseList)) w]) (case tag red low)])))) error unit)")
# #ifThenElse: the two paths have opposite good answers
Rt=f"[#lessThanInteger {DL} [#unIData c]]"
F['ite']=prog(low,rf"(case (case [#unConstrData red] (\ tag f (case {MAP} (\ _ mt [O (\ w rest [O (\ c _ [#ifThenElse (case tag {A(E())} {Rt}) f [#chooseList rest mt rest]]) w]) (case tag red low)])))) error unit)")
F['UNSAFE-ite-map']=prog(low,rf"(case (case [#unConstrData red] (\ tag f (case {MAP} (\ _ _ [O (\ w rest [O (\ c _ [#ifThenElse (case tag {A(E())} {Rt}) f rest]) w]) (case tag red low)])))) error unit)")
if __name__=="__main__":
  for n,s in F.items(): (D/f'{n}.src').write_text(s+'\n')
