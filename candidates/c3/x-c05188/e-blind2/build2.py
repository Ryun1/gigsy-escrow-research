"""frames C (keyed search, the input walk is a loop of its own) and E (no opener)"""
from build import *
import itertools
F="(\\ k d [(\\ g (case [#unListData d] [g g])) (\\ s x r (case [#equalsData k x] (case r [s s]) #headList))])"
RFs=RF
def progC(aw): return prog(aw,g=F).replace("[G [#equalsData c]]","[G c]")
X="(case [#unConstrData [o %s w]] #dropList)"%Q
def ex(V): return "[#constrData t [#mkCons w [#mkCons %s [#mkCons [#constrData t e] cl]]]]"%V
loop=lambda out:"[(\\ g (case [#unListData ins] [g g])) (\\ s [o (\\ j res r (case [#equalsData j ref] (case r [s s]) %s))])]"%out
V0="[o %s [#headList res]]"%S
show("C1",progC("[#equalsData c [G %s %s %s]]"%(ex(loop(V0)),OUTS,X)))
show("C2",progC(loop("[#equalsData c [G %s %s %s]]"%(ex(V0),OUTS,X))))
show("C3",progC("[#equalsData c [G %s %s %s]]"%(ex("[o %s %s]"%(S,loop("[#headList res]"))),OUTS,X)))
# E: no opener: every record by hand
raw=lambda x,k:"(case [#unConstrData %s] (\\ _ l (case l %s)))"%(x,k)
tag=lambda x,k:"(case (case [#unConstrData %s] #dropList) %s)"%(x,k)
S2="(\\ _ #headList)"
fst=lambda x:"(case [#unConstrData %s] (\\ _ #headList))"%x
INe="[G (\\ x (case [#unConstrData x] (\\ _ l (case l (\\ j res (case [#equalsData j ref] false (constr 1 res))))))) ins]"
Ve="(case (case [#unConstrData %s] #dropList) %s)"%(INe,S2)
Q2="(case (case [#unConstrData w] #dropList) %s)"%Q
awE="[#equalsData c [G [#equalsData %s] %s (case [#unConstrData %s] #dropList)]]"%(ex(Ve),OUTS,Q2)
def close(s):
    st=[]
    for c in s:
        if c in "([": st.append(")" if c=="(" else "]")
        elif c in ")]": assert st.pop()==c
    return s+"".join(reversed(st))
RED="(case (case [#unConstrData red] (\\ t f (case f (\\ w e %s) %s))) unit)"%(awE,RF)
E1=close("(\\ ctx (let (G "+GH+") (case (case [#unConstrData ctx] #dropList) (\\ tx ri (case (case [#unConstrData tx] #dropList) (\\ ins tr (case ri (\\ red inf (case [#sndPair [#unConstrData [#headList inf]]] (\\ ref sm "
 "(case [#sndPair [#unConstrData "+"(case [#unConstrData [#headList sm]] (\\ _ #headList))"+"]] (\\ c d (case [#dropList 6 tr] (\\ val sr (case (case [#unConstrData (case [#unConstrData val] (\\ _ #headList))] #dropList) (\\ ext cl "
 "(let (reds (case sr [G [#equalsData c]])) "+RED)
if __name__=="__main__": show("E1",E1)
