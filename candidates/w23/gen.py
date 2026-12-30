"""writes the w23 variants of d8u"""
A="(case w22 )"
def prog(cred="(case [#unConstrData w] (\\ _ #headList))", outs="(case txs (\\ _ #headList))", value="n", H=False, swap="", refund="u"):
    P=lambda v:"[#constrData r [#mkCons w [#mkCons %s [#unListData (data 82d87980d87a80)]]]]"%v
    pay=lambda v:"(case [#unMapData R] (\\ _ [F [#equalsData %s] %s]))"%(P(v),outs)
    T={"n":"(\\ x is (case %s false %s))"%("[#equalsData x ref]" if "i" in swap else "[#equalsData ref x]", pay("[U (\\ _ #headList) [#headList is]]")),
       "c":"(\\ x is (case [#equalsData ref x] false (case is [U (\\ _ vs _ %s)])))"%pay("[#headList vs]")}[value]
    key="[#headList (case [#unConstrData %s] #dropList)]"%cred
    eq="[#equalsData %s creator]"%key if "k" in swap else "[#equalsData creator %s]"%key
    ref={"h":"(case [#lessThanEqualsInteger [#unIData [H [H [H range]]]] [#unIData [#headList dl]]] r)",
         "u":"[U [U [U (\\ a _ _ _ (case [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]] r))]] range]"}[refund]
    F="(\\ q l k (case [#unListData l] [(\\ s [s s]) (\\ s h t (case [q h] (case t [s s]) k))]))"
    U="(\\ f d (case [#unConstrData d] (\\ _ q (case q f))))"
    b={"U":U,"F":F}
    if H: b["H"]="[U (\\ h _ h)]"
    order=("F U" if "b" in swap else "U H F").split()
    lets=" ".join(f"{n} {b[n]}" for n in order if n in b)
    return f"""(let ({lets})
[U [U (\\ inputs txs cs (case cs (\\ red ps (case ps [U (\\ ref os (case os [U [U (\\ creator dl _ _ _
 (case [#dropList 6 txs] (\\ range ss
 (case (case ss [F [#equalsData creator]]) (\\ R _
 (case (case [#unConstrData red] (\\ r fs (case fs
   (\\ w (case {eq} [F [U {T}] inputs]))
   {ref}))) error unit))))))]]))]))))]])
"""
V={"ctl":dict(cred="[H w]",outs="[#headList [#tailList txs]]",value="c",H=True,refund="h"),
 "o":dict(cred="[H w]",value="c",H=True,refund="h"),
 "ov":dict(cred="[H w]",H=True,refund="h"),
 "e":dict(), "ek":dict(swap="k"),"eb":dict(swap="b"),"ebk":dict(swap="bk")}
for n,a in V.items(): open(f"candidates/w23/{n}.src","w").write(prog(**a))
