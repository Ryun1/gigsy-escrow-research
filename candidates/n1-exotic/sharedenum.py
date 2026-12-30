"""Comparator op(g o, g l) or op(g l, g o) with one shared helper g: every g up to a body budget, every binary op giving a bool."""
from lovenum import *
r = []; f, c, n, full = search([("x", "D", O + L, 12)], int(sys.argv[1]), secs=100, N=2 * N, WANT=None, ret=r, hit=lambda *a: False); by = r[0]
print("bodies searched", "all" if full else "PARTLY", "up to", c, "bits,", n, "classes")
inv = tuple(not w for w in WANT); best = []
for (ty, c), vs in sorted(by.items(), key=lambda kv: kv[0][1]):
    for v, why in vs:
        if "x" not in why.replace("huge", ""): continue
        a, b = v[:N], v[N:]
        for name, bits, t1, t2, res, fn in W:
            if res != "b" or t1 != ty or t2 != ty: continue
            for p, q, o in ((a, b, "g o, g l"), (b, a, "g l, g o")):
                if None in p or None in q: continue
                out = tuple(fn(x, y) for x, y in zip(p, q))
                if out in (WANT, inv): best.append((c, name, o, why))
print("total = body + 8 let + 4 lam + 19 op + 56 uses = body + 87"); print(*best[:4], sep="\n")
