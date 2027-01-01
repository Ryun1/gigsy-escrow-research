"""var.py: shop layouts that differ only in what stands before the aligned constants; prints total bits of each (cheap, no search)"""
import sys, itertools; sys.path[:0] = ["/Users/xxxx/auto-research/gigsy-escrow-research/lab"]
import uplc
res = []
for B, Ca, LT, Oin, inner in itertools.product((0,1),(0,1),(0,1),(0,1,2),(0,1)):
    n, outs = (8, "(case more (\\ _ #headList))") if B else (6, "outs")
    red = f"[#tailList [#unMapData [#headList [#dropList {n} more]]]]"
    amt, pr = "[#lookupCoin $ $ [#unValueData [#headList o]]]", "[#unIData [#headList price]]"
    test = f"(case [#equalsData a seller] true [#lessThanInteger {amt} {pr}])" if LT else f"(case [#equalsData a seller] false [#lessThanEqualsInteger {pr} {amt}])"
    hit = f"(case {red} error unit)" if Ca else "unit"
    miss = "(case t [s s])"
    b = f"{hit} {miss}" if LT else f"{miss} {hit}"
    F = f"(\\ s x t (case (case (case [#unConstrData x] #dropList) (\\ a o {test})) {b}))"
    M = f"[(\\ s (case [#unListData {outs}] [s s])) {F}]" if not inner else f"(case [#unListData {outs}] [(\\ s [s s]) {F}])"
    if not Ca: M = f"(case {red} error {M})"
    O = "(\\ l [#unConstrData (case l (\\ _ #headList))])"
    D = lambda x: f"(case (case [O (case [O rest] (\\ _ O))] #dropList) (\\ seller price {x}))"
    T = lambda x: f"(case (case [#unConstrData tx] #dropList) (\\ _ more {x}))" if B else f"(case (case [#unConstrData tx] (\\ _ [#dropList 2])) (\\ outs more {x}))"
    if Oin == 0: p = T(f"(let (O {O}) {D(M)})")
    elif Oin == 1: p = f"(let (O {O}) {D(T(M))})"
    else: p = T(D(M))
    p = f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx rest {p})))"
    if Oin == 2: p = f"(let (O {O}) {p})"
    res.append((uplc.bits(uplc.parse(p)), B, Ca, LT, Oin, inner, p))
res.sort(key=lambda r: r[:6])
for r in res[:14]: print(r[:6])
open(sys.argv[1], "w").write(res[0][6] + "\n")
