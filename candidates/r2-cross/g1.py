from mk import run
B=dict(
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",
SEARCH="(\\ test y raw [(\\ p [(case [#unListData raw] p) p]) (\\ h t s (case [test h] [(case t s) s] y))])",
TOP="(let (open {OPEN} first [open (\\ a _ a)] search {SEARCH}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {MAIN})]]))]))))]])",
MAIN="(case [#dropList 6 txr] (\\ range g (case g [search [#equalsData poster] (\\ rr {BODY})])))",
BODY="(case (case [#unConstrData red] (\\ tag fields (case fields (\\ w extra {AWARD}) {REFUND}))) error unit)",
REFUND="(case tag error [#lessThanInteger [#unIData [#headList dl]] [#unIData [first [first [first range]]]]])",
AWARD="(case [#tailList [#unMapData [#headList rr]]] error (case {NOTME} {PAY}))",
NOTME="[#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))]",
PAY="[search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ [search [#equalsData {EXP}] true [#headList [#tailList txr]]])])))] extra ins]",
EXP="[#constrData tag [#mkCons w [#mkCons [#headList money] {K}]]]",
K="[#unListData (data 9fd87980d87a80ff)]",
)
P={"b1":B,"b2":{**B,"K":"[#unListData (data 82d87980d87a80)]"}}
if __name__=="__main__": run(P)
