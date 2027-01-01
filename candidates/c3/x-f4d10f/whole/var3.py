"""var3.py OUT: as var2, with every shape of the loop that costs about the same"""
import sys, itertools; sys.path[:0] = ["/Users/xxxx/auto-research/gigsy-escrow-research/lab"]
import uplc
res = []
for LT, Oin, sh, Oh, opn in itertools.product((0,1),(0,2),range(7),(0,1),(0,1)):
    amt, pr = "[#lookupCoin $ $ [#unValueData [#headList o]]]", "[#unIData [#headList price]]"
    test = f"(case [#equalsData a seller] true [#lessThanInteger {amt} {pr}])" if LT else f"(case [#equalsData a seller] false [#lessThanEqualsInteger {pr} {amt}])"
    op = "(case [#unConstrData x] #dropList)" if not opn else "[#sndPair [#unConstrData x]]"
    T = f"(case {op} (\\ a o {test}))"
    H = "[#dropList 6]"; L = "[#unListData outs]"
    two = lambda m, h: f"{h} {m}" if LT else f"{m} {h}"
    if sh < 2:
        F = f"(\\ s x t (case {T} {two('(case t [s s])', H)}))"
        M = [f"[(\\ s (case {L} [s s])) {F}]", f"(case {L} [(\\ s [s s]) {F}])"][sh]
    elif sh < 4:
        F = f"(\\ x t s (case {T} {two('[(case t s) s]', H)}))"      # the hit is given s only after x and t, so it needs a lambda less by order
        F = f"(\\ x t s (case {T} {two('[(case t s) s]', H)}))"
        M = [f"[(\\ s [(case {L} s) s]) {F}]", f"[(\\ s [(case {L} s) s]) {F}]"][sh - 2]
    else:
        F = f"(\\ s l (case l (\\ x (case {T} {two('[s s]', f'(\\ _ {H})')}))))"
        M = [f"[(\\ s [s s {L}]) {F}]", f"[(\\ s [s s]) {F} {L}]", f"(let (s {F}) [s s {L}])"][sh - 4]
    O = "(\\ l [#unConstrData (case l (\\ _ #headList))])"
    D = f"(case (case [O (case [O rest] (\\ _ O))] #dropList) (\\ seller price %s))"
    A = f"(case [#tailList [#unMapData [#headList (case (case [#unConstrData tx] (\\ _ [#dropList 2])) (\\ outs {M}))]]] error unit)"
    if Oh: A = f"(case (case [#unMapData [#headList (case (case [#unConstrData tx] (\\ _ [#dropList 2])) (\\ outs {M}))]] (\\ _ #tailList)) error unit)" if 0 else A
    p = D % A
    if Oin == 0: p = f"(let (O {O}) {p})"
    p = f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx rest {p})))"
    if Oin == 2: p = f"(let (O {O}) {p})"
    if not Oh: res.append((uplc.bits(uplc.parse(p)), LT, Oin, sh, opn, p))
res.sort(key=lambda r: r[:5])
for r in res[:16]: print(r[:5])
open(sys.argv[1], "w").write(res[0][5] + "\n")
