from h import *
OPEN="(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins "
D7="(case [#dropList 7 ins] (\\ range signers "
LE="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
LOV=lambda x:f"[ada [#unValueData [f1 {x}]]]"
# H1a: ennyw234 search trio + 217 selection
go('h1a',f"(\\ ctx (let ({F0} {F1} {C} {ADA} {PF}) {OPEN}{D7}(let (datum [f0 [f1 purpose]]) "
 f"(case (case ins (\\ h _ [find (\\ x [#equalsData [f0 purpose] [f0 x]]) [#unListData h]])) (\\ i t "
 f"(case (case signers (\\ h _ (case [find [#equalsData [f0 datum]] [#unListData h]] (\\ cr _ (case tag (case fields (\\ win rest (case rest error (case [find (\\ o (case [#equalsData win [f0 o]] false [#lessThanEqualsInteger {LOV('[f1 i]')} {LOV('o')}])) (case [#dropList 2 ins] (\\ h _ [#unListData h]))] (\\ _ _ [#equalsData cr [f0 [f0 win]]]))))) (case fields error {LE})))))) "
 f"[find (\\ x [#equalsData [c i] [c x]]) t]")
# H1b: find opens the raw list itself
PF2="find (\\ p raw _ [(\\ s [s s [#unListData raw]]) (\\ s l (case l (\\ h (case [p h] [s s] (\\ _ l))) unit))])"
