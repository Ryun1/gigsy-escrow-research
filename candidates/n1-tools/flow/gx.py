"""Cross of the clean-room g1 shape with ramosn's 19:41 entry (walker passes itself last; one case covers refund time and outputs). Based on ramosn's entry."""
import sys, itertools; sys.path.insert(0, 'lab'); import uplc, cost
D = {"open": "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))", "first": "[open (\\ a _ a)]", "value": "(\\ v _ [#lookupCoin $ $ [#unValueData v]])",
     "start": "(\\ f raw [(case [#unListData raw] f) f])", "search": "(\\ g [start (\\ h t s (case [g h] [(case t s) s] (\\ y unit)))])"}
SELF = {"ct": "[#equalsData poster (case [#unConstrData [first win]] (\\ ct (case ct #headList #listData)))]", "nil": "[#equalsData [#constrData tag [#mkCons poster nil]] [first win]]"}
def body(self_, sig, where, order):
    pred = "(case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)])"
    outs = f"[start [open (\\ a p t s (case {pred} [(case t s) s] (\\ y unit)))]]" if sig != "search" else f"[search [open (\\ a p {pred})]]"
    chk = f"(case [#unConstrData red] (\\ tag fields (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]) (case fields (\\ win extra (case extra error (case {SELF[self_]} {outs}))) unit))))"
    done = f"(case {chk} lock)"
    if sig == "in": hit = f"(case [#dropList 6 txr] (\\ range sg (case sg [start (\\ h t s (case [#equalsData poster h] [(case t s) s] (\\ y {done})))])))"
    else: hit = f"(case [#dropList 6 txr] (\\ range sg (case (case sg [search [#equalsData poster]]) {done})))"
    if where == "inner": o = f"(case opt [open [open (\\ poster dl nil _ {hit})]])"
    else: o = hit
    walk = f"[start [open (\\ r res (case res [open [open (\\ lock _ money _ t s (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) [(case t s) s]] {o}))]]))] ins]"
    w = f"[(\\ _ unit) {walk}]"
    p = f"[open (\\ own opt _ {w})]" if where == "inner" else f"[open (\\ own opt _ (case opt [open [open (\\ poster dl nil _ {w})]]))]"
    b = f"[open [open (\\ ins txr rem (case rem (\\ red more (case more {p}))))]]"
    for n in reversed(order): b = f"[(\\ {n} {b}) {D[n]}]"
    return b
R = []
for sig in ("in", "search"):
    names = [n for n in D if n != "search" or sig == "search"]
    for self_ in SELF:
        for where in ("inner", "outer"):
            for o in itertools.permutations(names):
                i = o.index
                if i("open") > i("first") or (sig == "search" and i("start") > i("search")): continue
                s = body(self_, sig, where, o); r = cost.score(uplc.parse(s))
                R.append((r['bytes']*44 + r['mem']*.0577 + r['cpu']*.0000721, r['bits'], r['bytes'], round(r['steps'], 1), sig, self_, where, o, s))
R.sort(key=lambda r: r[0]); seen = set()
for r in R:
    k = r[4:7]
    if k not in seen:
        seen.add(k); print(round(r[0], 1), *r[1:8]); open(f"candidates/n1-tools/flow/UNVERIFIED-gx-{'-'.join(k)}.src", "w").write(r[-1] + "\n")
