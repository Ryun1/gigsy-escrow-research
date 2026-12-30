"""m1/m2 with `true` instead of `fields` in the refund's empty-fields branch (1 bit less), every let order. Based on the clean-room design and ramosn's 19:41 entry."""
import sys, itertools; sys.path.insert(0, 'lab'); sys.path.insert(0, 'candidates/n1-tools/flow'); import uplc, cost
for name in ("m1", "m2"):
    s = open(f"candidates/n2-cleanroom/{name}.src").read()
    a = " fields)))) error lock)"; assert s.count(a) == 1
    s = s.replace(a, " true)))) error lock)")
    head, b = s.split("(\\ p raw [(case [#unListData raw] p) p])) ", 1); b = b.rstrip()[:-1]
    D = {"open": "(\\ k x (case [#unConstrData x] (\\ n fs (case fs k))))", "first": "[open (\\ a b a)]", "value": "(\\ v y [#lookupCoin $ $ [#unValueData v]])", "start": "(\\ p raw [(case [#unListData raw] p) p])"}
    R = []
    for o in itertools.permutations(D):
        if o.index("open") > o.index("first"): continue
        t = b
        for n in reversed(o): t = f"[(\\ {n} {t}) {D[n]}]"
        r = cost.score(uplc.parse(t)); R.append((r['bytes']*44 + r['mem']*.0577 + r['cpu']*.0000721, r['bits'], r['bytes'], round(r['steps'], 1), o, t))
    R.sort(key=lambda r: r[0]); print(name, *R[0][:5]); open(f"candidates/n1-tools/flow/UNVERIFIED-{name}-true.src", "w").write(R[0][-1] + "\n")
