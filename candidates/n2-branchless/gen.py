F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
def find(ps="raw _ v c k"): return "find (\\ "+ps+" [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case (case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] unit) z)) (case t [s s])] (case c [f1 h] v)))])"
OPEN="(\\ ctx (let (%s %s %s) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ z ins (case [#dropList 7 ins] (\\ range signers %s))))))))))))))"
RD="rd (case tag (\\ y [#lookupCoin $ $ [#unValueData y]]) #unIData)"
OWN="[(case ins find) [f0 purpose] false f0]"
A="[(case tag f1 (\\ _ [f0 [f0 [f0 range]]])) %s]"%OWN
CRED="[#constrData z [#mkCons [(case signers find) [f0 datum] true (\\ x x)] nil]]"
FC="(case fields (case (case ins (\\ _ #tailList)) find) (\\ k [k datum]))"
# a1: refund = k applied to the datum; the lock search is inside k
b="(let (datum [f0 [f1 purpose]] "+RD+") (case [#equalsData [f0 ["+FC+" (\\ o (case [#lessThanEqualsInteger [rd "+A+"] [rd [f1 o]]] ctx [f0 o]))]] "+CRED+"] unit))"
open("a1-inline.src","w").write(OPEN%(F0,F1,find(),b))
# a2: same, lock side computed once
b="(let (datum [f0 [f1 purpose]] "+RD+" funded [#lessThanEqualsInteger [rd "+A+"]]) (case [#equalsData [f0 ["+FC+" (\\ o (case [funded [rd [f1 o]]] ctx [f0 o]))]] "+CRED+"] unit))"
open("a2-let.src","w").write(OPEN%(F0,F1,find(),b))
