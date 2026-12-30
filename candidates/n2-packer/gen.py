"""Refund runs the award's own payout test K on the datum: K(datum) = 'start <= deadline ? poster : tx'."""
import sys
ACC="f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
FIND="find (\\ raw _ v c k [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case (case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] unit) z)) (case t [s s])] (case c [f1 h] v)))])"
OPEN=lambda b:f"(\\ ctx (let ({ACC} {FIND}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers {b}))))))))))))))"
KEY="[#constrData zero [#mkCons [(case signers find) [f0 datum] true (\\ x x)] nil]]"
OWN="[(case ins find) [f0 purpose] false f0]"
V={}
def body(conv,funded,K,sel,key=KEY,pre=""):
    return OPEN(f"(let (datum [f0 [f1 purpose]] conv {conv}) (let ({pre}funded {funded}) (case [#equalsData [f0 [{sel} {K}]] {key}] unit)))")
LOV="(\\ v [#lookupCoin $ $ [#unValueData v]])"
START="[f0 [f0 [f0 range]]]"
K="(\\ o (case [funded [conv [f1 o]]] tx [f0 o]))"
SEL="(case fields (case (case ins (\\ _ #tailList)) find) (\\ k [k datum]))"
V['p1-kdatum']=body(f"(case tag {LOV} #unIData)",f"[#lessThanEqualsInteger [conv [(case tag f1 (\\ _ {START})) {OWN}]]]",K,SEL)
# p2: partial lookupCoin kept outside so it is not rebuilt at each use
V['p2-ada']=OPEN(f"(let (datum [f0 [f1 purpose]] conv (case tag [(\\ a v [a [#unValueData v]]) [#lookupCoin $ $]] #unIData) funded [#lessThanEqualsInteger [conv [(case tag f1 (\\ _ {START})) {OWN}]]]) (case [#equalsData [f0 [{SEL} {K}]] {KEY}] unit))")
# p0: the 13,135 file with find's arguments in the new order, as a control
P0=OPEN(f"(let (ada [#lookupCoin $ $] datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 {OWN}]]]]) (case [#equalsData [f0 (case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData {START}] [#unIData [f1 datum]]]) (\\ raw r (case fields [find raw r] purpose)))] {KEY}] unit))")
# p3: nothing but K uses funded, so inline it (recomputed for every output tried)
TEST=f"[#lessThanEqualsInteger [conv [(case tag f1 (\\ _ {START})) {OWN}]] [conv [f1 o]]]"
K3=f"(\\ o (case {TEST} tx [f0 o]))"
V['p3-inline']=OPEN(f"(let (datum [f0 [f1 purpose]] conv (case tag {LOV} #unIData)) (case [#equalsData [f0 [{SEL} {K3}]] {KEY}] unit))")
V['p4-inline-ada']=OPEN(f"(let (ada [#lookupCoin $ $] datum [f0 [f1 purpose]] conv (case tag (\\ v [ada [#unValueData v]]) #unIData)) (case [#equalsData [f0 [{SEL} {K3}]] {KEY}] unit))")
# p5: no datum let
V['p5-nodatum']=OPEN(f"(let (conv (case tag {LOV} #unIData)) (case [#equalsData [f0 [{SEL} {K3}]] {KEY}] unit))").replace("[k datum]","[k [f0 [f1 purpose]]]").replace("[f0 datum]","[f0 [f0 [f1 purpose]]]")
if __name__=="__main__":
    for n,s in V.items(): open(f"candidates/n2-packer/UNSAFE-{n}.src","w").write(s+"\n")
