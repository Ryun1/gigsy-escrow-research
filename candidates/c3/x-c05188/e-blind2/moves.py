"""step 4: my cheaper cells put on d6b's frame, measured; and B2 without its pick"""
from build import *
d6=open(H+"../e-pairs/d6b.src").read().strip(); ds=open(H+"../e-pairs/UNSAFE-d-single.src").read().strip(); wp=open(H+"../../x-9ee18e/oneredeemer/w-address-pick.src").read().replace("\n"," ").strip()
def put(s,*ab):
    for a,b in zip(ab[::2],ab[1::2]):
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
show("d6b",d6,False); show("UNSAFE-d-single",ds,False); show("w-address-pick",wp,False)
b2=open(H+"B2.src").read().strip()
show("UNSAFE-B2-no-single",put(b2,"[o (case [#unMapData reds] (\\ _ #chooseList)) w]","(case [#unConstrData w] (\\ _ #headList))"))
# 1 the redeemer's tag proved by both payment tags, the credential's by a drop (my 'tag' cell)
KT="(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt [W "
t1=put(d6,KT,"[W ","(case tx (\\ _ #headList))]))])","(case tx (\\ _ #headList)) (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)]])").replace("#constrData kt","#constrData tag")
show("m1-tag-in-both",t1)
# 2 Z1's ending on d6b's frame: the map opened in the trunk, both paths end in what they have to prove
Y="(case tag zm tag)"
z=put(ds,"(case [(case fs","(case [#unMapData (case g [W [#equalsData cre]])] (\\ p zm (case (case [(case fs",
 "[(\\ _ (case tag cre [#unIData [#headList dl]])) (case g [W [#equalsData cre]])]] unit)","(case tag cre [#unIData [#headList dl]])] %s) error unit)))"%Y)
show("m2-ending",z)
# 3 the same, but the path's last value comes with the fields' choice: whole comparisons, not half ones
z3=put(z,"(case [(case fs (\\ w ex [#equalsData ","(case fs (\\ w ex (case [#equalsData cre ",
 "(case tx (\\ _ #headList))]))]) [#lessThanEqualsInteger","(case tx (\\ _ #headList))]))] (case tag zm))) (case [#lessThanEqualsInteger",
 "(\\ _ #headList))]]) (case tag cre [#unIData [#headList dl]])] (case tag zm tag)) error unit)","(\\ _ #headList))] [#unIData [#headList dl]]] tag)) error unit)")
show("m3-ending-by-path",z3)
