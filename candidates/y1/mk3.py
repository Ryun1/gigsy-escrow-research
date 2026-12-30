"""chooseList ending on n4: extra and rest are both eaten by #chooseList, whose third argument is a function that nothing accepts"""
OP="(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g %B)))]]))]))))]])"
S="[search [#equalsData [#constrData tag [#mkCons w [#mkCons [open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#unListData (data 82d87980d87a80)]]]]] (case txr (\\ _ #headList))]"
K="(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)"
M="[#unMapData (case g [search [#equalsData poster]])]"
CM="[#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]"
def RF(v): return f"[[open [open [open (\\ s _ _ _ (case {CM} {v}))]]] range]"
def RF2(v): return f"(case [#lessThanEqualsInteger [#unIData (case [#unConstrData [open (\\ a _ a) [open (\\ a _ a) range]]] (\\ _ #headList))] [#unIData [#headList dl]]] {v})"
for n,eq in (("p",f"[#equalsData poster [{S} {K}]]"),("k",f"[#equalsData [{S} {K}] poster]")):
    v={"c":f"(case [(case {M} (\\ _ (case [#unConstrData red] (\\ tag fields (case fields (\\ w (case {eq} #chooseList)) {RF('(\\ _ _ tag)')}))))) (\\ _ error)] error unit)",
       "e":f"(case (case {M} (\\ _ rest (case [#unConstrData red] (\\ tag fields (case fields (\\ w extra (case {eq} (case rest error extra))) {RF('tag')}))))) error unit)",
       "g":f"(case (case {M} (\\ _ rest (case [#unConstrData red] (\\ tag fields (case fields (\\ w (case rest error (case {eq} #nullList))) {RF('tag')}))))) error unit)"}
    for k,b in v.items(): open(f"candidates/y1/m-{n}{k}.src","w").write(OP.replace("%B",b)+"\n")
