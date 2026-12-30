from pathlib import Path
C="[#unListData (data 82d87980d87a80)]"
OP="(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g %B)))]]))]))))]])"
SE="[search [#equalsData [#constrData tag [#mkCons w [#mkCons [open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] "+C+"]]]] (case txr (\\ _ #headList))]"
K="(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)"
E="[#equalsData poster ["+SE+" "+K+"]]"
R="[[open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] (\\ _ tag)))]]] range]"
M="[#unMapData (case g [search [#equalsData poster]])]"
V=dict(
 n1=f"(case [(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra (case {E} (case extra error #tailList))) {R}))) {M}] error unit)",
 n2=f"(case [(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra (case extra error (case {E} #tailList))) {R}))) {M}] error unit)",
)
for n,b in V.items(): Path(f"candidates/r2-steps/{n}.src").write_text(OP.replace("%B",b)+"\n")
