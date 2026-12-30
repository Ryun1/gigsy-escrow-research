"""s1 crossed with the blind design a3: found = headList, the input's output handed over by constr, the credential's tag as the expected constructor."""
from mk import run
B=dict(
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",
STEP="(\\ s h t (case [test h] (case t [s s]) #headList))",
SEARCH="(\\ test raw (case [#unListData raw] [(\\ p [p p]) {STEP}]))",
DEFS="open {OPEN} first [open (\\ a _ a)] search {SEARCH}",
TOP="(let ({DEFS}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {MAIN})]]))]))))]])",
MAIN="(case [#dropList 6 txr] (\\ range g (case [#unMapData (case g [search [#equalsData poster]])] (\\ _ rest {FINAL}))))",
FINAL="(case {BODY} error unit)",
BODY="(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w extra {AWARD})) {REFUND})))",
LE="[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]",
REFUND="(case {LE} fields)",
AWARD="(case {EQ} (case rest error extra))",
EQ="[#equalsData poster (case [#unConstrData [first w]] (\\ kt [search [#equalsData {EXP}] {OUTS}]))]",
OUTS="(case txr (\\ _ #headList))",
EXP="[#constrData kt [#mkCons w [#mkCons {VAL} {K}]]]",
VAL="[open (\\ _ #headList) [search {T} ins]]",
T="[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]",
K="[#unListData (data 82d87980d87a80)]",
)
H2={**B,"EQ":"[#equalsData (case [#unConstrData [first w]] (\\ kt [search [#equalsData {EXP}] {OUTS}])) poster]"}
P=dict(x1=B,x2=H2)
if __name__=="__main__": run(P)
