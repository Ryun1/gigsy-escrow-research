"""Let orders and small spellings of the unit-scrutinee check: does its spare bit ever reach a byte?"""
import itertools, sys
import gen, cost, uplc
from gen import *
f0, f1 = F01.split(" f1 ")[0], "f1 " + F01.split(" f1 ")[1]
best = {}
for g in (0, 1):
  for w in ("(case (case c %s unit) z)", "(case c (case %s z) z)"):
    for found in (FO, "(case c [f1 h] h)"):
        fnd = loop("k v c", T % (f"[(\\ z {w % E}) {REC}]", found))
        if found.endswith("h)") : continue   # outputs return v only
        ffg = (lambda s: s.replace("[f0 [f0 [f1 h]]]", "[g [f1 h]]").replace("[f0 [f0 z]]", "[g z]")) if g else (lambda s: s)
        defs = {"f0": f0, "f1": f1, "find": "find " + ffg(fnd), "ada": "ada [#lookupCoin $ $]"}
        if g: defs["g"] = "g (\\ x [f0 [f0 x]])"
        for o in itertools.permutations(defs):
            if o.index("f0") > o.index("find") or o.index("f1") > o.index("find"): continue
            if g and not (o.index("f0") < o.index("g") < o.index("find")): continue
            src = prog("FIND", IN, SG, A="[g %s]" if g else "[f0 [f0 %s]]")
            a, b = src.index("(let (") + 6, src.index("ada [#lookupCoin $ $]") + len("ada [#lookupCoin $ $]")
            src = src[:a] + " ".join(defs[n] for n in o) + src[b:]
            r = cost.score(uplc.parse(src)); best[(r["award"], r["bits"], g, w, o)] = r["bytes"]
for k in sorted(best)[:10]: print(k, best[k])
