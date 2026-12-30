"""unit-scrutinee / base check on the head-or-list exact form (r2-scratch, 13,157), with and without the shared lovelace reader, all let orders."""
import itertools
import exact as X
from exact import *
def conv(s, mark):
    a = s.index("(case [#equalsData [f0 (case (case tag") + len("(case [#equalsData "); d = 0
    for j in range(a, len(s)):
        d += (s[j] in "([") - (s[j] in ")]")
        if d == 0: break
    A = s[a:j+1]; sg = s.index("[#constrData zero [#mkCons ", j); end = s.index(" nil]]", sg)
    s = s[:a] + f"(case [#unConstrData {A}] (\\ kind (case kind #headList #listData))) " + s[sg+len("[#constrData zero [#mkCons "):end] + s[end+len(" nil]]"):]
    return s.replace("] red [f0 o]", f"] {mark} [f0 o]")
best = {}
for lov in (False, True):
    for n in ("base", "unit-scrutinee"):
        for o in itertools.permutations(("f0", "f1", "lov", "find")):
            if o.index("find") < max(o.index("f0"), o.index("f1")) or (lov and o.index("lov") < o.index("f1")): continue
            f, own, sg, kw = V[n]; s = conv(prog(f, own, sg, lov, order=o + ("x",)), "datum"); r = cost.score(uplc.parse(s)); k = (r["award"], r["bits"], lov, n, o); best[k] = s
for k in sorted(best)[:8]: print(k)
k = min(best); (H / "exact-list-swept.src").write_text(best[k] + "\n")
k = min(k for k in best if k[3] != "base"); (H / "exact-list-unit.src").write_text(best[k] + "\n"); print("best with unit-scrutinee", k)
