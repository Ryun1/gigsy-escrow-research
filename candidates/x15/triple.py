"""triple.py: award ending E, shared ending S and refund result R, searched together (W26's whole-map form of c10 and snap5).
Step 1, independent of S: E's value on every good case must differ from its value on every bad case. Step 2: survivors against every S and R that fit the budget."""
import sys, functools, itertools, time; sys.path[:0] = ["lab/r2", "lab"]
import engine, uplc
from engine import comp, BI, FORCES, ARITY, UNIT, Bad, C_, P, K, Z, D
from tx import *
LITE = "lite" in sys.argv                                # leave out builtins that only take bytes, text or tokens
KEEP = set("ifThenElse chooseUnit fstPair sndPair chooseList mkCons headList tailList nullList chooseData constrData mapData listData iData unConstrData unMapData unListData unIData equalsData mkPairData mkNilData mkNilPairData dropList addInteger subtractInteger multiplyInteger equalsInteger lessThanInteger lessThanEqualsInteger".split())
BUILT = sorted(x for x in BI if not LITE or x in KEEP); INTS = (0, 1, 2, 6)
def gen(scope, hole=False, atom=None):
    """terms(b, n, h): size b, n bound variables, h holes used (0 or 1). scope: how many free variables. atom: also allow [#unMapData bound variable] (27 bits); h then counts atoms"""
    @functools.lru_cache(None)
    def T(b, n, h): return list(raw(b, n, h))
    def raw(b, n, h):
        r = []
        if h == 1 and b == 0 and hole: r.append(("var", n + scope, "X"))
        if h == 1 and atom and b == 27: r += [("app", ("builtin", "unMapData"), ("var", i, "v")) for i in range(n)]
        if h == 0:
            if b == 12: r += [("var", i, "v") for i in range(n + scope)]
            if b == 11: r += [("builtin", x) for x in BUILT] + [("con", "bool", True), ("con", "bool", False)]
            if b == 10: r.append(("con", "unit", ()))
            if b == 18: r += [("con", "int", i) for i in INTS]
            if b == 4: r.append(("error",))
            if b == 13: r += [("constr", 0, []), ("constr", 1, [])]
        yield from r
        if b < 4: return
        r = []
        lo = 0 if h and hole else 4
        if b - 4 >= lo: yield from [("lam", t, "x") for t in T(b - 4, n + 1, h)]
        for t in T(b - 4, n, h) if b - 4 >= lo else ():
            u, k = t, 1
            while u[0] == "force": u = u[1]; k += 1
            if u[0] == "builtin": ok = k <= FORCES.get(u[1], 0)
            else: ok = t[0] not in ("lam", "con", "error", "constr", "delay")
            if ok: yield ("force", t)
        if b - 4 >= lo: yield from [("delay", t) for t in T(b - 4, n, h)]
        for hf in range(h + 1):
            ha = h - hf
            for i in range(0 if hf and hole else 4, b - 3):
                if b - 4 - i < (0 if ha and hole else 4): continue
                A = T(b - 4 - i, n, ha)
                if not A: continue
                for f in T(i, n, hf):
                    if f[0] in ("error", "con", "delay", "constr"): continue
                    yield from [("app", f, a) for a in A if a[0] != "error"]
        for hs in range(h + 1):
            for s in range(0 if hs and hole else 10, b - 5):
                S_ = T(s, n, hs)
                if not S_: continue
                left = b - 5 - s; hb = h - hs
                for t in S_:
                    if t[0] in ("error", "lam", "delay", "builtin", "con"): continue
                    if left - 1 >= 0: yield from [("case", t, [x]) for x in T(left - 1, n, hb)]
                    for h1 in range(hb + 1):
                        for i in range(0, left - 1):
                            X = T(i, n, h1)
                            if X: yield from [("case", t, [x, y]) for x in X for y in T(left - 2 - i, n, hb - h1)]
        for i in (0, 1):
            if b - 14 >= lo: yield from [("constr", i, [x]) for x in T(b - 14, n, h)]
    T.stream = raw
    return T
# ---- values
pr = lambda i: P(C(1, ref(i)), C(0, addr("builder")))
D1 = [C(0), I(0), I(1), h28(2), addr("builder"), L(), M()]
EXTRA = [[]] + [[d] for d in D1] + [[D1[0], D1[1]], [L(), L(), L()]]
MAPS = [(pr(3),), (P(C(2, scr(9)), I(0)),), (pr(3), pr(4)), (pr(3), pr(4), pr(5))]
W = addr("builder"); INFO = C(1, ref(5), C(0, C(0, h28(1), I(10**12)))); RNG = [rng(None, None), rng(5, 9)]
class Data_: pass
def key(v):
    c = v.__class__
    if c is D: return ("D", v.key)
    if c is list: return ("L", tuple(key(x) for x in v))
    if c is tuple: return ("M" if v and v[0].__class__ is P else "L", tuple(key(x) for x in v)) if v else ("M", ())
    if c is P: return ("P", key(v.a), key(v.b))
    if c is bool: return ("b", v)
    if c is int: return ("i", v)
    if c is bytes: return ("B", v)
    if c is str: return ("s", v)
    if v is UNIT: return ("u",)
    if c is K: return ("K", v.t, tuple(key(x) for x in v.xs))
    return ("f", id(v))
BADX = (Bad, engine.Over, RecursionError, AttributeError, TypeError, IndexError, KeyError, ValueError, OverflowError)
engine.LIMIT[0] = 1000 * 100 * engine.MEM
def spine(f, e, args):
    C_[0] = 0
    try:
        h = f(e)
        for a in args:
            if h.__class__ is engine.F or not callable(h): return None
            h = h(a)
        return h
    except BADX: return None
def mkenv(vals):
    e = None
    for v in reversed(vals): e = (v, e)
    return e
