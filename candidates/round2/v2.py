"""Hand-golfed 'solo' designs. Redeemer = the lock's position among the inputs, or any number past the end for a refund."""
import sys; sys.path[:0]=['candidates/round2','lab']
from price import *
F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
LATE="(case [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]] unit)"
def prog(second_out=False):
    A="(case [#equalsData [f0 own] [f0 purpose]] error (case [#equalsData [f1 o] [f1 [f1 own]]] error (case [#equalsData [f0 [f0 [f0 o]]] [f0 datum]] unit)))"
    A="(case (case [#unConstrData tx] (\\ _ #dropList)) (\\ x x))" if 0 else A
    return ("(\\ ctx (let ("+F0+" "+F1+") (case (case [#unConstrData ctx] #dropList) (\\ tx more (case more (\\ red more (let (datum [f0 [f1 [#headList more]]] purpose [#headList more]) "
     "(case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range rest (case rest (\\ sigs rest "
     "(case [#equalsData [#headList [#unListData sigs]] [f0 datum]] error "
     "(case (case ins (\\ i _ [#dropList [#unIData red] [#unListData i]])) "
     "(\\ own _ (case (case rest (\\ rs _ (case [#unMapData rs] (\\ _ m m)))) error (case (case ins (\\ _ os (case [#tailList os] (\\ o _ [#headList [#unListData o]])))) (\\ q q)))) "
     +LATE+"))))))))))))))")).replace("(case (case ins (\\ _ os (case [#tailList os] (\\ o _ [#headList [#unListData o]])))) (\\ q q))","(let (o [#headList [#unListData (case ins (\\ _ t [#headList [#tailList t]]))]]) "+A+")")
s=prog(); open("candidates/round2/solo2.src","w").write(s+"\n")
red=lambda i:I(i); W=awards(lambda w,l:out(w,l*ADA),red)
print(cost.score(uplc.parse(s),W))
