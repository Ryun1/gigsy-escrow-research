"""Hand variants around the optimiser's 11,253 find."""
from mk import run
B=dict(
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",
STEP="(\\ s h t (case [test h] (case t [s s]) (\\ x x)))",
SEARCH="(\\ test raw (case [#unListData raw] [(\\ p [p p]) {STEP}]))",
DEFS="open {OPEN} first [open (\\ a _ a)] search {SEARCH}",
TOP="(let ({DEFS}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {MAIN})]]))]))))]])",
MAIN="(case [#dropList 6 txr] (\\ range g (case (case g [search [#equalsData poster]]) (\\ rd _ {FINAL}))))",
FINAL="(case {BODY} error unit)",
BODY="(case [#unConstrData red] (\\ tag fields (case fields (\\ w {AWARD}) {REFUND})))",
REFUND="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] tag)",
AWARD="(case {NOTME} [search {T} ins])",
NOTME="[#equalsData {HASH} poster]",
HASH="(case [#unConstrData [first w]] (\\ kt (case kt #headList)))",
T="[open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ {Z})])))]",
Z="(case [#unMapData rd] (\\ h [search [#equalsData {EXP}] {OUTS}]))",
OUTS="(case txr (\\ _ #headList))",
EXP="[#constrData tag [#mkCons w [#mkCons [#headList money] {K}]]]",
K="[#unListData (data 82d87980d87a80)]",
)
KT={**B,"HASH":"[#headList (case [#unConstrData [first w]] #dropList)]"}
# the open-next combinator at the three places that skip one item and open the next
NX={**KT,"DEFS":B["DEFS"]+" nx (\\ k h t (case t [open [k h]]))",
 "TOP":"(let ({DEFS}) [open [open (\\ ins txr cr (case cr [nx (\\ red [nx (\\ own [open (\\ poster dl _ _ _ {MAIN})])])]))]])",
 "T":"[open [nx (\\ r _ money _ (case [#equalsData r own] false {Z}))]]"}
P=dict(v0=B,v1=KT,v2=NX)
if __name__=="__main__": run(P)
