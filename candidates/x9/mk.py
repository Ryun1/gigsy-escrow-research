import re
def prog(open_="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",hit="#headList",lets="",pay="r1",lock="second",keyp="(case [#unConstrData w] (\\ _ #headList))",S="(\\ _ #headList)",start="(case [#unConstrData bnd] S)",award=None,refund=None,outs="(case txr S)",**k):
    if lock=="second": LO="[open S [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
    else: LO="[search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ t (constr 1 t))])))] ins]"
    tg="tag" if pay=="r1" else "kt"
    SE=f"[search [#equalsData [#constrData {tg} [#mkCons w [#mkCons {LO} [#mkCons [#constrData tag extra] closed]]]]] {outs}]"
    KEY=f"[{SE} (case [#unConstrData {keyp}] #dropList)]" if pay=="r1" else f"(case [#unConstrData {keyp}] (\\ kt {SE}))"
    A=award or f"(case fields (\\ w extra (case [#equalsData poster {KEY}] rest))"
    late=f"[#lessThanEqualsInteger [#unIData {start}] [#unIData [#headList dl]]]"
    D=f"(case fields (\\ w extra (case [#equalsData poster {KEY}] rest)) (case {late} tag))" if pay=="r1" else f"(case tag (case fields (\\ w extra (case [#equalsData poster {KEY}] rest))) (case {late} fields))"
    s=f"""(let (open {open_} {lets} search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) {hit}))])))
[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
(case [#dropList 6 txr] [open [open (\\ bnd closed _ g (case [#unMapData (case g [search [#equalsData poster]])] (\\ _ rest
(case (case [#unConstrData red] (\\ tag fields {D})) error unit))))]]))]]))]))))]])"""
    return re.sub(r"\bS\b",lambda m:S,s)
