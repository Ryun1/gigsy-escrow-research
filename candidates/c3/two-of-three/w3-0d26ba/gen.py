"""Third round: other ties between the two loops, all with best-5087's or best-5089's openings."""
from pathlib import Path
import sys
KEYS="[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]"
B="[#equalsByteString [#unBData x] [#unBData y]]"; D="[#equalsData x y]"
HEAD="(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r (case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ s _ "; END=")))))\n"
SC="[(\\ h [(case [#unListData s] h) h]) (\\ y n h BODY)]"
L={}
L["k5"]="[(\\ g [(\\ _ unit) [(case [(case KEYS g) g] g) g]]) (\\ x m z "+SC.replace("BODY","(case EQ [(case n h (case m z)) h] m)")+")]"
# v6: lists, not cells; self first; a miss answers with self given the inner search, a hit with the identity, and `case` hands either the rest
L["UNSAFE-v6"]="[(\\ p [(\\ _ unit) [p p [p p KEYS]]]) (\\ p l (case l (\\ x "+SC.replace("BODY","(case EQ [(case n h p) h] (\\ m m))")+")))]"
# t6: a hit answers with a closure that waits for the next self: two phases are two more arguments
L["t6"]="[(\\ p [(\\ _ unit) [p KEYS p p]]) (\\ l p (case l (\\ x [(\\ h (case [#unListData s] [h h])) (\\ h y n (case EQ (case n [h h] (\\ m [p m p])) p))])))]"
# n6: the run ends when the keys run out, state: a miss gives the inner search as the next state
L["n6"]="[(\\ g [g g g KEYS]) (\\ g t l (case l (\\ x "+SC.replace("BODY","(case EQ [(case n h [t g]) h] [g g t])")+") unit))]"
L["d6"]="[(\\ g [g g (\\ _ unit) KEYS]) (\\ g t l (case l (\\ x [g g "+SC.replace("BODY","(case EQ [(case n h t) h] t)")+"]) unit))]"
# u6: what follows a hit is an argument, so no second search outside and no wrapper
L["u6"]="[(\\ g [g [g (\\ _ unit) g] g KEYS]) (\\ k g l (case l (\\ x "+SC.replace("BODY","(case EQ [(case n h [g k]) h] k)")+")))]"
def write():
    d=Path(__file__).parent
    for k,v in L.items():
        v=v.replace("KEYS",KEYS); (d/(k+".src")).write_text(HEAD+v.replace("EQ",B)+END); (d/(k+"d.src")).write_text(HEAD+v.replace("EQ",D)+END)
if __name__=="__main__": write()
