"""mk.py: writes the W19 variants as .src, all from 11,038's parts"""
from pathlib import Path
D=Path(__file__).parent
SE="search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
OP="open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
KEY="(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt [search [#equalsData [#constrData kt [#mkCons w [#mkCons %s [#unListData (data 82d87980d87a80)]]]]] (case txr (\\ _ #headList))]))"
REF="(\\ _ [open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields))]]])"
def core(value,rng="range"):
    return f"(case [#dropList 6 txr] (\\ range g [(case [#unMapData (case g [search [#equalsData poster]])] (\\ _ (case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w (case [#equalsData {KEY%value} poster] #chooseList))) {REF}))))) {rng}]))"
def ctx(body): return f"[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {body})]]))]))))]]"
def w(n,s): (D/n).write_text(s+"\n")
# n1: the whole contract inside the lock's test; the loop's own case judges the answer
IN="(\\ r res (case [#equalsData r own] false %s))"
w("UNSAFE-n1.src",f"(let ({SE} {OP}) {ctx('[(\\ _ unit) [search [open '+IN%core('[open (\\ _ #headList) [#headList res]]')+'] ins]]')})")
# base rebuilt from the same parts, as a control
B="(case (case [#dropList 6 txr] (\\ range g [(case [#unMapData (case g [search [#equalsData poster]])] (\\ _ (case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w (case [#equalsData "+KEY%("[open (\\ _ #headList) [search [open "+IN%"(constr 1 res)"+"] ins]]")+" poster] #chooseList))) "+REF+"))))) range])) error unit)"
w("control.src",f"(let ({SE} {OP}) {ctx(B)})")
# st: opener plus a list-case branch instead of a search function
ST="st (\\ test [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])"
S2=B.replace("(case g [search [#equalsData poster]])","(case g (\\ raw (case [#unListData raw] [st [#equalsData poster]])))")
S2=S2.replace("[search [open "+IN%"(constr 1 res)"+"] ins]","(case [#unListData ins] [st [open "+IN%"(constr 1 res)"+"]])")
i=S2.index("[search [#equalsData [#constrData"); 
tail=" (case txr (\\ _ #headList))]"; j=S2.index(tail)
S2=S2[:i]+"(case [#unListData (case txr (\\ _ #headList))] [st "+S2[i+8:j]+"])"+S2[j+len(tail):]
w("st.src",f"(let ({ST} {OP}) {ctx(S2)})")
# n2: n1 with the arguments of the last comparison swapped (moves the padding only)
n1=(D/"UNSAFE-n1.src").read_text().strip()
K=KEY%"[open (\\ _ #headList) [#headList res]]"
w("UNSAFE-n2.src",n1.replace("[#equalsData "+K+" poster]","[#equalsData poster "+K+"]"))
# c7: 11,038 with the test handing the output's field tail to the hit
c=(D/"control.src").read_text().strip()
w("c7.src",c.replace("(constr 1 res)","(case res [open (\\ _ vs _ (constr 1 vs))])").replace("[open (\\ _ #headList) [search","[search").replace("] ins]] [#unListData","] ins] [#unListData"))
# ky: key in the loop for signers and outputs, the lock's own loop holds the rest of the contract (n1 + Q84's k4)
SK=SE.replace("test raw","key raw").replace("[test h]","[#equalsData key h]")
q=n1.replace(SE,SK).replace("[search [#equalsData poster]]","[search poster]").replace("[search [#equalsData [#constrData","[search [#constrData").replace("(data 82d87980d87a80)]]]]]","(data 82d87980d87a80)]]]]")
a="[(\\ _ unit) [search [open (\\ r res (case [#equalsData r own] false "; i=q.index(a); e="))] ins]]"; j=q.index(e,i)
w("UNSAFE-ky.src",q[:i]+"(case [#unListData ins] [(\\ p [p p]) (\\ s h t [open (\\ r res (case [#equalsData r own] (case t [s s]) (case "+q[i+len(a):j]+" error unit))) h])])"+q[j+len(e):])
