"""var2.py OUT: shop, the hit hands back dropList 6; layouts that only move what stands before the aligned constants"""
import sys, itertools; sys.path[:0] = ["/Users/xxxx/auto-research/gigsy-escrow-research/lab"]
import uplc
res = []
for LT, Oin, inner, Din, ap in itertools.product((0,1),(0,1,2),(0,1,2),(0,1),(0,1)):
    amt, pr = "[#lookupCoin $ $ [#unValueData [#headList o]]]", "[#unIData [#headList price]]"
    test = f"(case [#equalsData a seller] true [#lessThanInteger {amt} {pr}])" if LT else f"(case [#equalsData a seller] false [#lessThanEqualsInteger {pr} {amt}])"
    hit, miss = "[#dropList 6]", "(case t [s s])"
    if inner == 2: miss = "[(case t s) s]"
    b = f"{hit} {miss}" if LT else f"{miss} {hit}"
    if inner == 2: b = f"(\\ _ {hit}) {miss}" if LT else f"{miss} (\\ _ {hit})"
    ar = "x t s" if inner == 2 else "s x t"
    if inner == 2: b = b.replace("(\\ _ [#dropList 6])", "[#dropList 6]")
    F = f"(\\ {ar} (case (case (case [#unConstrData x] #dropList) (\\ a o {test})) {b}))"
    L = "[#unListData outs]"
    M = [f"[(\\ s (case {L} [s s])) {F}]", f"(case {L} [(\\ s [s s]) {F}])", f"[(\\ s [(case {L} s) s]) {F}]"][inner]
    O = "(\\ l [#unConstrData (case l (\\ _ #headList))])"
    D = lambda x: f"(case (case [O (case [O rest] (\\ _ O))] #dropList) (\\ seller price {x}))"
    A = lambda x: f"(case [#tailList [#unMapData [#headList (case (case [#unConstrData tx] (\\ _ [#dropList 2])) (\\ outs {x}))]]] error unit)"
    p = A(D(M)) if Din else D(A(M))
    if inner == 2 and True: pass
    if Oin == 0: p = f"(let (O {O}) {p})"
    p = f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx rest {p})))"
    if Oin == 2: p = f"(let (O {O}) {p})"
    if Oin == 1: continue
    if ap: continue
    res.append((uplc.bits(uplc.parse(p)), LT, Oin, inner, Din, p))
res.sort(key=lambda r: r[:5])
for r in res: print(r[:5])
open(sys.argv[1], "w").write(res[0][5] + "\n")
