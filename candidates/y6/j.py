"""join programs on the N1 skeleton (see n.py). nil = the empty tail of the datum option, always []"""
from n import make,B
SOME="(\\ s h t (case [test h] (case t [s s] false) true))"      # a search that can answer no
SEC="[open (\\ _ #headList) [#headList res]]"
COM=dict(STEP=SOME, TOP=B["TOP"].replace("poster dl _ _","poster dl nil _"),
 KEYL="[#headList (case [#unConstrData [first w]] #dropList)]",
 PAY="[#constrData tag [#mkCons w [#mkCons {V} {K}]]]", V=SEC)
ONE=dict(COM, MAIN="(case [#dropList 6 txr] (\\ range g (case g (\\ sg more2 (case [search [#equalsData poster] sg] error (case {BODY} error unit))))))",
 AWARD="(case [#equalsData poster {KEYL}] (case [#tailList [#unMapData [#headList more2]]] error {JOIN}))")
# j1: one comparison [s, o, r] = [poster, payment, own] at the bottom of three nested loops; extra stands in for a nil, so it is proved empty
make("j1",**{**COM,**dict(
 MAIN="(case [#dropList 6 txr] (\\ range g (case g (\\ sg more2 (case {BODY} error unit)))))",
 REFUND="(case [search [#equalsData poster] sg] error (case {LE} tag))",
 AWARD="(case [#equalsData poster {KEYL}] (case [#tailList [#unMapData [#headList more2]]] error {JOIN}))",
 JOIN="[search (\\ sig [search [open (\\ r res [search (\\ o [#equalsData {CAND} {WANT}]) {OUTS}])] ins]) sg]",
 CAND="[#listData [#mkCons sig [#mkCons o [#mkCons r extra]]]]",
 WANT="[#listData [#mkCons poster [#mkCons {PAY} [#mkCons own nil]]]]")})
# j2: signers on their own, [o, r] = [payment, own]
make("j2",**{**ONE,**dict(
 JOIN="[search [open (\\ r res [search (\\ o [#equalsData {CAND} {WANT}]) {OUTS}])] ins]",
 CAND="[#listData [#mkCons o [#mkCons r extra]]]",
 WANT="[#listData [#mkCons {PAY} [#mkCons own nil]]]")})
# j3: the reference test sits in the money slot: a wrong input asks for a payment nobody can make
make("j3",**{**ONE,**dict(
 AWARD="(case [#equalsData poster {KEYL}] (case [#tailList [#unMapData [#headList more2]]] error (case extra error {JOIN})))",
 JOIN="[search [open (\\ r res [search [#equalsData {PAY}] {OUTS}])] ins]",
 PAY="[#constrData tag [#mkCons w [#mkCons (case [#equalsData r own] r {V}) {K}]]]")})
# j4: outputs outside, inputs inside
make("j4",**{**ONE,**dict(
 JOIN="[search (\\ o [search [open (\\ r res [#equalsData {CAND} {WANT}])] ins]) {OUTS}]",
 CAND="[#listData [#mkCons o [#mkCons r extra]]]",
 WANT="[#listData [#mkCons {PAY} [#mkCons own nil]]]")})
# j5: the input's own fields are the candidate: [o, r, res] = [payment, own, res], no projection of r
make("j5",**{**ONE,**dict(
 AWARD="(case [#equalsData poster {KEYL}] (case [#tailList [#unMapData [#headList more2]]] error (case extra error {JOIN})))",
 JOIN="[search [open (\\ r res [search (\\ o [#equalsData [#listData [#mkCons o [#mkCons r res]]] [#listData [#mkCons {PAY} [#mkCons own res]]]]) {OUTS}])] ins]")})
# j6: one search that is given the target, so the equality lives in the loop; inputs keep their own test by rebuilding themselves with our reference
make("j6",**dict(STEP="(\\ s h t (case [#equalsData [test h] h] (case t [s s]) #headList))",
 MAIN="(case [#dropList 6 txr] (\\ range g (case [#unMapData (case g [search (\\ _ poster)])] (\\ _ rest {FINAL}))))",
 KEY="[[search (\\ _ {EXP}) {OUTS}] (case [#unConstrData [first w]] #dropList)]",
 VAL="[open (\\ _ #headList) [[search [open (\\ _ res [#constrData tag [#mkCons own res]])] ins] res]]"))
# j7: award and refund meet in one comparison: the three empties [rest] [extra] and tag in one place
make("j7",AWARD="(case {EQ} rest)",K="[#mkCons [#constrData tag extra] [#unListData (data 81d87a80)]]")
