"""e1 shape: what can absorb the leftover empty lists, and loop spellings. Exact price of each."""
import sys; sys.path[:0]=['candidates/auto','lab','candidates/lead-b']
from core import *
import cost
from lay import peel,fv
import itertools
E1=show(named(cost.load('candidates/n2-cleanroom/e1.src')))
def pr(n,s):
    try: t=named(uplc.parse(s)); rt=runtime(comp(t))
    except Exception as e: print(n,'ERR',repr(e)[:80]); return
    print(n,'FAIL' if rt is None else (round(award(bitsof(t),rt),1),bitsof(t),round(rt,1)))
pr("e1",E1)
O="open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"; F="first [open (\\ a b a)]"; S="start (\\ p raw (case [#unListData raw] [p p]))"; V="value (\\ v y [#lookupCoin $ $ [#unValueData v]])"
SE="search (\\ g [start (\\ s h t (case [g h] (case t [s s]) (\\ y r r)))])"
def main(chk="[#equalsData [#constrData tag [#mkCons poster nil]] [first win]]",nil="nil",pre="",post="",sig="(case sg [search [#equalsData poster]])",own="(case {R} error lock)",wrap="[(\\ w unit) {W}]",k1="own opt pp",ref="[first [first [first range]]]",pay="(case [#tailList txr] [search [open (\\ a p {C})]])",C="(case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)])",aw="(\\ win {A})"):
    A=f"(case {chk} {pay.replace('{C}',C)})"
    R=f"(case [#unConstrData red] (\\ tag fields (case tag (case fields {aw.replace('{A}',A)}) (case [#lessThanEqualsInteger [#unIData {ref}] [#unIData [#headList dl]]] fields))))"
    D=f"(case opt [open [open (\\ poster dl {nil} _ (case [#dropList 6 txr] (\\ range sg [{sig} {own.replace('{R}',R)}])))]])"
    W=f"[start (\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) (case tl [s s])] {D}))]]))]) ins]"
    return f"[open [open (\\ ins txr rem (case rem (\\ red more (case more [open (\\ {k1} {wrap.replace('{W}',W)})]))))]]"
def P(b,defs=(O,F,S,SE,V)):
    for d in reversed(defs): n,x=d.split(" ",1); b=f"[(\\ {n} {b}) {x}]"
    return b
pr("rebuilt",P(main()))
pr("whole winner opened by K, no first in award",P(main(chk="[open (\\ c _ [#equalsData c [#constrData tag [#mkCons poster nil]]]) win]")))
pr("final by case on equality",P(main(wrap="(case [#equalsData {W} own] unit)")))
pr("final by listData/unit",P(main(wrap="(case [#equalsData {W} red] unit)")))
pr("final equality uses first own",P(main(wrap="(case [#equalsData {W} opt] unit)")))
SE2="search (\\ g raw y r [(\\ q r) (case [#unListData raw] [(\\ s h t (case [g h] (case t [s s]) unit)) (\\ s h t (case [g h] (case t [s s]) unit))])])"
SE3="search (\\ g raw y [start (\\ s h t (case [g h] (case t [s s]) (\\ r r))) raw])"
pr("search eats its tail itself",P(main(),(O,F,S,SE3,V)))
SE4="search (\\ g [start (\\ s h t (case [g h] (case t [s s]) #ifThenElse))])"
SE5="search (\\ g [start (\\ s h (case [g h] (\\ t (case t [s s])) (\\ t y r r)))])"
pr("search false arm takes tail",P(main(),(O,F,S,SE5,V)))
OP2="open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
pr("value on Data directly",P(main(C="(case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)])")))
pr("own output kept, value via open",P(main()))
