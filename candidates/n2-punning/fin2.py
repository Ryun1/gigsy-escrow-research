import itertools, sys
from fin import *
import uplc, cost
def body(s):
    i = s.index("[open [open (\\ ins"); d = 0; j = i
    while True:
        d += {"[": 1, "(": 1, "]": -1, ")": -1}.get(s[j], 0); j += 1
        if d == 0: return s[i:j]
DEFS = dict(open="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))", first="[open (\\ a _ a)]", value="(\\ v _ [#lookupCoin $ $ [#unValueData v]])", each=EACH, search="(\\ g [each (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])")
DEP = dict(first=["open"], search=["each"])
def sweep(bod, defs=DEFS, dep=DEP):
    r = []
    for p in itertools.permutations(defs):
        if any(p.index(d) > p.index(n) for n in p for d in dep.get(n, ()) if d in p): continue
        s = "".join(f"(let ({n} {defs[n]}) " for n in p) + bod + ")" * len(p); c = cost.score(uplc.parse(s)); r.append((c["award"], c["bits"], round(c["steps"], 1), p, s))
    r.sort(key=lambda x: x[:2]); return r
if __name__ == "__main__":
    b = body(inp(B)); r = sweep(b); print(len(r)); [print(*x[:4]) for x in r[:4]]; print(sorted({x[1] for x in r})); out("s2-order", r[0][4])
