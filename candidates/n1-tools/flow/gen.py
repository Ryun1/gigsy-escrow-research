"""The search returns its second leftover argument, so the redeemer's remaining fields flow through the payout search. Every let order."""
import sys, itertools; sys.path.insert(0, 'lab'); import uplc, cost
D = {"u": "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))", "lov": "(\\ v _ [#lookupCoin $ $ [#unValueData v]])", "fst": "[u (\\ a _ a)]",
     "fx": "(\\ q raw (case [#unListData raw] [q q]))", "search": "(\\ g [fx (\\ s h t (case [g h] (case t [s s]) (\\ _ r r)))])"}
def body(sigpos, disp):
    sig = "[(case sg [search [#equalsData creator]]) %s]"
    pay = "(case [#tailList txr] [search [u (\\ a r (case [#equalsData a w] false [#lessThanEqualsInteger (case or lov) (case r lov)]))]])"
    selfa = "(\\ w %s)" 
    A = f"(case [#equalsData [#constrData tag [#mkCons creator nil]] [fst w]] {pay})"
    T = "(case [#lessThanEqualsInteger [#unIData [fst [fst [fst range]]]] [#unIData [#headList dl]]] %s)"
    if disp == 0: chk = f"(case tag (case fields (\\ w {A})) {T % 'fields'})"
    else: chk = f"(case fields (\\ w (case tag {A})) {T % 'tag'})"
    own = f"(case (case [#unConstrData red] (\\ tag fields {chk})) error cred)"
    if sigpos == 2: own = f"(case (case [#unConstrData red] (\\ tag fields {chk})) error {sig % 'cred'})"
    if sigpos == 3: own = f"(case {sig % ('(case [#unConstrData red] (\\ tag fields ' + chk + '))')} error cred)"
    W = f"[fx (\\ s [u (\\ ref r (case r [u [u (\\ cred _ or _ t (case [#equalsData ref own] [(\\ z (case [#equalsData z cred] z)) (case t [s s])] {own}))]]))]) ins]"
    top = {0: f"[(\\ _ {sig % 'unit'}) {W}]", 1: sig % f"[(\\ _ unit) {W}]", 2: f"[(\\ _ unit) {W}]", 3: f"[(\\ _ unit) {W}]"}[sigpos]
    return f"[u [u (\\ ins txr rem (case rem (\\ red more (case more [u (\\ own opt _ (case opt [u [u (\\ creator dl nil _ (case [#dropList 6 txr] (\\ range sg {top})))]]))]))))]]"
R = []
for sp in range(4):
    for disp in (0, 1):
        for p in itertools.permutations(D):
            i = p.index
            if i("u") > i("fst") or i("fx") > i("search"): continue
            s = body(sp, disp)
            for n in reversed(p): s = f"[(\\ {n} {s}) {D[n]}]"
            r = cost.score(uplc.parse(s)); R.append((r['bytes']*44 + r['mem']*.0577 + r['cpu']*.0000721, r['bits'], round(r['steps'], 1), sp, disp, p, s))
R.sort(key=lambda r: r[0]); seen = set()
for r in R:
    if r[3:5] not in seen: seen.add(r[3:5]); print(*r[:6])
open('candidates/n1-tools/flow/best.src', 'w').write(R[0][-1] + '\n')
