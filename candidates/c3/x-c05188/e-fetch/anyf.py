"""O and one more helper of any kind (helpers.py): the fewest bits of the whole program. python any.py KIND FROM TO BASE i/n   (BASE: O, O+N, O+FO, Os; hand = no opener but the helper)"""
import sys, time
import orders4 as o, plan3 as plan, helpers
F, TAG = plan.F, plan.TAG
def sane(P):
    """no value handed over twice, none beside something taken out of it, at most three lists"""
    return len(set(P)) == len(P) and sum(p[-1] in "ftd" for p in P) <= 3 and not any(a != b and b.startswith(a) for a in P for b in P)
def step(n, c):
    if n is None: return None
    if c == "f": return "fs" if n == "red" else (n, 0) if isinstance(n, str) and n in F else None
    if c == "d": return (n, TAG[n]) if isinstance(n, str) and n in F and n != "bnd" else None
    if c == "g": return "tag" if n == "red" else "_tag" if isinstance(n, str) and n in F else None
    if isinstance(n, str) or n[0] == "bnd" or n[1] >= len(F[n[0]]): return None      # a bound without a start has no fields: opening it would refuse an award
    return F[n[0]][n[1]] if c == "h" else (n[0], n[1] + 1)
def at(p, x, y):
    n = x if p[0] == "x" else y
    for c in p[1:]: n = step(n, c)
    return n
old = plan.ops; KEPT, FIX, QK = {}, {}, {}      # the ways without the extra helper are the same for every helper
CUR = None; APART = False
def ops(env, st, H):
    H0 = H - {"X"}; k = (env, st, H0)
    if k not in KEPT: KEPT[k] = plain(env, st, H0)
    out = []
    if CUR and "X" in H:
        kind, eat, push = CUR
        def give(x, y):
            g = tuple(at(p, x, y) for p in push)
            if APART and x not in o.TXN and y not in o.TXN and any(z in o.TXN and z != "txd" for z in g): return None
            return None if None in g else g
        ok = lambda n: isinstance(n, str) and n in F and n != "bnd" if kind == "rec" else isinstance(n, tuple)
        ok2 = lambda n: ok(n) or (kind == "rec" and n == "red")
        if st and ok2(st[0]) and (not eat or (len(st) > 1 and isinstance(st[1], tuple))):
            g = give(st[0], st[1] if len(st) > 1 else None)
            if g: out.append((16, "[X %s]", env, g + st[1 + eat:]))
        if not st and not eat:
            A = plan.access(env, H)
            for n in list(F) + [(r, i) for r in F for i in range(len(F[r]))]:
                if ok2(n):
                    c, t = A.get(n); g = give(n, None) if t and c < 90 else None
                    if g: out.append((20 + c, f"[X %s {t}]", env, g))
    if out: out = tidied(env, st, out)
    return KEPT[k] + out
def tidied(env, st, L):
    r = []
    for c, t, e, s in L:
        new = [x for x in s if x not in st] or [x for x in e if x not in env]
        if "_tag" in s or any(o.useful(x, env) for x in new) or len(e) != len(env) or len(s) < len(st): r.append((c, t, o.tidy(e), s))
    return r
def plain(env, st, H): return tidied(env, st, old(env, st, H))
o.ops = ops; q0 = o.quick
def quick(part, s, H):
    k = (part, s, H - {"X"})
    if k not in QK: QK[k] = q0(part, s, k[2])
    return QK[k]
o.quick = quick; a0 = plan.access; o.access = plan.access = lambda env, H: a0(env, H - {"X"})
def fixed(H):
    if H not in FIX: FIX[H] = o.fixed(H)
    return FIX[H]
LIMIT = 1520 if sys.argv[4] == "hand" else 1472      # nothing above this is worked out: printed as 9999 or as a floor
s0 = (frozenset(), ("ctx",))
def total(H, key=None, bits=0):
    """(least when no one step opens both the context and the transaction, a floor when one may)"""
    global CUR, APART
    CUR = key; H = frozenset(H) | ({"X"} if key else set()); r = []
    for APART in (True, False):
        o.SUB.clear(); f = fixed(H - {"X"}) + (8 + bits if key else 0); o.CAP[0] = LIMIT - f - 128; c = o.least("CI", s0, H)
        if c >= o.CAP[0]: r.append(9999); continue
        o.CAP[0] = LIMIT - f - c + 1; o.SUB.clear()
        r.append(f + c + min(o.least("TX", (frozenset(), z), H) for z in ((("txd",),) if APART else (("txd",), ("ins", ("txd", 1))))))
        if r[-1] < 9999 and r[-1] > LIMIT: r[-1] = 9999
        if not any(p[1:].count("f") + p[1:].count("d") > (kindof(key) == "rec") for p in (key[2] if key else ())): break
    return r[0], r[-1]
kindof = lambda k: k[0] if k else "rec"
if __name__ == "__main__":
    kind, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); base = sys.argv[4].split("+"); i, n = map(int, sys.argv[5].split("/")); t0 = time.time()
    print("alone", total(base), flush=True); r = []
    L = sorted((b_, e, t) for e, (b_, t) in helpers.make(kind, b).items() if a < b_ <= b and not (base == ["hand"] and "[O " in t) and sane(e[1]))[i::n]
    print(len(L), "helpers", flush=True)
    for bits, e, t in L:
        x, y = total(base, (kind,) + e, bits); print(min(x, y), x, bits, e, t, flush=True)
