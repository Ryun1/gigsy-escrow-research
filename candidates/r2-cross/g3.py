from mk import run
B=dict(
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",
SEARCH="(\\ test raw [(\\ p [(case [#unListData raw] p) p]) (\\ h t s (case [test h] [(case t s) s] (\\ x x)))])",
DEFS="open {OPEN} first [open (\\ a _ a)] search {SEARCH}",
TOP="(let ({DEFS}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {MAIN})]]))]))))]])",
MAIN="(case [#dropList 6 txr] (\\ range g (case (case g [search [#equalsData poster]]) (\\ rd _ {BODY}))))",
BODY="(case (case [#unConstrData red] (\\ tag fields (case fields (\\ w extra {AWARD}) {REFUND}))) error unit)",
REFUND="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] tag)",
AWARD="(case {NOTME} [search {T} ins {TAIL}])",
TAIL="[#tailList [#unMapData rd]]",
NOTME="[#equalsData poster [#headList (case [#unConstrData [first w]] #dropList)]]",
T="[open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ [search [#equalsData {EXP}] {OUTS} extra])])))]",
OUTS="(case txr (\\ _ #headList))",
EXP="[#constrData tag [#mkCons w [#mkCons [#headList money] {K}]]]",
K="[#unListData (data 82d87980d87a80)]",
)
D2={**B,"NOTME":"[#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))]"}
D3={**B,"MAIN":"(case [#dropList 6 txr] (\\ range g (case [#unMapData [#headList (case g [search [#equalsData poster]])]] (\\ _ rest {BODY}))))","TAIL":"rest"}
D4={**B,"DEFS":"open {OPEN} search {SEARCH}","REFUND":"[open [open [open (\\ t _ _ _ (case [#lessThanEqualsInteger [#unIData t] [#unIData [#headList dl]]] tag))]] range]",
 "BODY":"(case (case [#unConstrData red] (\\ tag fields (case fields [open (\\ c _ extra {AWARD})] {REFUND}))) error unit)",
 "NOTME":"[#equalsData poster [#headList (case [#unConstrData c] #dropList)]]","EXP":B["EXP"].replace("mkCons w","mkCons [#headList fields]")}
D5={**D4,"NOTME":"[#equalsData poster (case [#unConstrData c] (\\ kt (case kt #headList)))]"}
if __name__=="__main__": run(dict(d1=B,d2=D2,d3=D3,d4=D4,d5=D5))
