"""Writes the variants of H14, H15, H16 for shop and swap. python mk.py; then ./p.sh"""
O=r"(\ k x (case (case [#unConstrData x] #dropList) k))"
OUTS="[#unListData (case t (\\ _ #headList))]"
MAP="[#unMapData [#headList [#dropList 8 t]]]"
PICK=f"(case {MAP} (\\ _ #chooseList))"
def prog(chain): return f"[(\\ o [o [o (\\ inp t i {chain})]]) {O}]"
def info(k): return f"(case [#tailList i] {k})"
def amt(kind,rest,val,op="#lessThanEqualsInteger"):
    if kind=="shop": return f"[{op} [#unIData [#headList {rest}]] [#lookupCoin $ $ [#unValueData {val}]]]"
    return f"(case {rest} (\\ p g [{op} [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData {val}]]]))"
G=f"(case v {PICK})"; H="[#headList v]"
def loop(test,hit="unit",form=None):
    if form=="self": return f"[(\\ s [(case {OUTS} s) s]) [o (\\ a v r s (case {test} [(case r s) s] {hit}))]]"
    return f"[(\\ s (case {OUTS} [s s])) (\\ s [o (\\ a v r (case {test} (case r [s s]) {hit}))])]"
def std(body,junk=3): return prog(info(f"[o [o [o (\\ m f {'_ '*junk}{body})]]]"))
V={}
for k in("shop","swap"):
    F="self" if k=="shop" else None
    A=amt(k,"f",G); A0=amt(k,"f",H); EQ="[#equalsData a m]"
    AND=f"(case {EQ} false {A})"; AND0=f"(case {EQ} false {A0})"
    V[k,"base"]=std(loop(AND,form=F))
    V[k,"UNSAFE-nocheck"]=std(loop(AND0,form=F))   # no one-redeemer check: only to price the check
    # H14
    step=f"[o (\\ m (case [#equalsData a m] (\\ _ false) (\\ f {A}))) d]"
    V[k,"h14a"]=prog(info(f"[o [o (\\ d _ _ _ {loop(step,form=F)})]]"))
    inner=f"(\\ m f a v r s (case {AND} [(case r s) s] unit))"
    V[k,"h14b"]=prog(info(f"[o [o (\\ d _ _ _ [(\\ s [(case {OUTS} s) s]) [o [o {inner} d]]])]]"))
    ch="[o [o [o (case l [o (\\ a v r m f _ _ _ (case "+AND+" [s s r] unit))])]]]"
    V[k,"h14c"]=prog(f"[(\\ s [s s {OUTS}]) (\\ s l {info(ch)})]")
    V[k,"h14d"]=prog(info(f"[o [o (\\ d _ _ _ {loop('[o (' + chr(92) + ' m f ' + AND + ') d]',form=F)})]]"))
    V[k,"h14e"]=prog(info(f"[o [o (\\ d _ _ _ [(\\ s (case {OUTS} [s s])) (\\ s x r (case [o [o (\\ m f a v {AND}) d] x] (case r [s s]) unit))])]]"))
    # H15
    V[k,"h15a"]=std(loop(f"[#equalsData a (case {A} inp m)]",form=F))
    V[k,"h15b"]=std(loop(f"[#equalsData m (case {A} inp a)]",form=F))
    if k=="shop":
        P="[#unIData [#headList f]]"; L=f"[#lookupCoin $ $ [#unValueData {G}]]"
        V[k,"UNSAFE-h15c"]=std(loop(f"[#lessThanEqualsInteger {P} (case {EQ} 0 {L})]",form=F))  # hole: a price of 0 or less opens for any address
    else:
        V[k,"UNSAFE-h15c"]=std(loop(f"(case f (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] (case {EQ} 0 [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData {G}]])]))",form=F))
    # hole: too little picks the list after the seller, equalsData fails, a later good output is never seen
    DF="(case [#unConstrData d] #dropList)"
    V[k,"UNSAFE-h15d"]=prog(info(f"[o [o (\\ d _ _ _ (case {DF} (\\ m f {loop('[#equalsData a (case '+DF+' [#ifThenElse '+A+'])]',form=F)})))]]".replace("(\\ m f","(\\ _ f")))
    # H16
    V[k,"h16a"]=std(f"[{loop(AND0,PICK)} unit]",2)          # hit picks unit or the leftover []
    V[k,"h16b"]=std(loop(AND0,f"(case [#tailList {MAP}] error unit)",form=F))
    V[k,"UNSAFE-h16d"]=std(loop("X").replace("(case X (case r [s s]) unit)",f"(case (case {AND0} r [#tailList {MAP}]) [s s] unit)")) # hole: opens when no output is good
    V[k,"h16e"]=prog(f"[o [o [o (\\ m f _ _ {loop(AND0,form=F)})]] (case [#tailList i] {PICK})]")
    V[k,"h16f"]=std(loop(AND0,form=F).replace("(case t (\\ _ #headList))",f"(case [#tailList t] {PICK})",1))
for (k,n),s in V.items():
    u="UNSAFE-" if n.startswith("UNSAFE-") else ""; open(f"{u}{k}-{n.replace('UNSAFE-','')}.src","w").write(s+"\n")
# second round, after the first prices
W={}
for k in("shop","swap"):
    A=amt(k,"f",G); A0=amt(k,"f",H); EQ="[#equalsData a m]"; AND=f"(case {EQ} false {A})"
    # h14f: the output opened first, the datum chain's handler already holds its first two values
    W[k,"h14f"]=prog(f"[(\\ s (case {OUTS} [s s])) (\\ s x r {info('[o [o [o [o (' + chr(92) + ' a v m f _ _ _ (case ' + AND + ' (case r [s s]) unit)) x]]]]')})]")
    # h14g: h14b with the loop of the swap
    W[k,"h14g"]=prog(info(f"[o [o (\\ d _ _ _ [(\\ s (case {OUTS} [s s])) (\\ s [o [o (\\ m f a v r (case {AND} (case r [s s]) unit)) d]])])]]"))
    # h15e: the search stops at the address and hands value and rest to a caller, who searches again if it's too little (the counter's trick, kept exact)
    W[k,"h15e"]=std(f"[(\\ w (case {OUTS} [w w])) (\\ w x r [(\\ z [z z x r]) (\\ z x r [o (\\ a v (case {EQ} (case r [z z]) (case {A} (case r [w w]) unit))) x])])]")
    # h15f: no `false`, each test has its own miss
    W[k,"h15f"]=std(f"[(\\ s (case {OUTS} [s s])) (\\ s [o (\\ a v r (case {EQ} (case r [s s]) (case {A} (case r [s s]) unit)))])]")
    # h16g: the hit walks on over the redeemers' tail; the list's end answers with what waits: unit after a hit, nothing (a function, so refused) otherwise
    W[k,"h16g"]=std(f"[(\\ s [s s {OUTS}]) (\\ s l (case l [o (\\ a v r (case (case {EQ} false {A0}) [s s r] [(case {MAP} (\\ _ [s s])) unit]))] (\\ u u)))]")
for (k,n),s in W.items(): open(f"{k}-{n}.src","w").write(s+"\n")
