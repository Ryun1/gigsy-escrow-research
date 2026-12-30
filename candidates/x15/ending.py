"""ending.py MAXBITS: every award ending E up to MAXBITS bits, applied to extra, rest and any spare values in every order, under several shared endings.
Accepts must be exactly: extra = [] and rest = []. Evaluator: lab/r2/engine.py. Terms may use the variables in SCOPE (12 bits each)."""
import sys, itertools, functools, time; sys.path[:0] = ["lab/r2", "lab"]
import engine, uplc
from engine import comp, BI, FORCES, UNIT, Bad, C_, MEM, STEP, P
from tx import *
MAX = int(sys.argv[1]); BUILT = sorted(BI)
SCOPE = ["tag", "fields", "range", "dl", "poster"]                   # innermost first
# ---- terms by exact size; n = variables bound inside E
@functools.lru_cache(None)
def terms(b, n):
    r = []
    if b == 12: r += [("var", i, "v") for i in range(n + len(SCOPE))]
    if b == 11: r += [("builtin", x) for x in BUILT]
    if b == 11: r += [("con", "bool", True), ("con", "bool", False)]
    if b == 10: r.append(("con", "unit", ()))
    if b == 18: r += [("con", "int", i) for i in (0, 1, 2, 6)]
    if b == 4: r.append(("error",))
    if b > 4:
        r += [("lam", t, "x") for t in terms(b - 4, n + 1)]
        for t in terms(b - 4, n):
            u, k = t, 1
            while u[0] == "force": u = u[1]; k += 1
            if u[0] == "builtin" and k <= FORCES.get(u[1], 0) or t[0] == "delay": r.append(("force", t))
        r += [("delay", t) for t in terms(b - 4, n)]
        for i in range(4, b - 7):
            for f in terms(i, n):
                if f[0] in ("error", "con", "delay"): continue
                r += [("app", f, a) for a in terms(b - 4 - i, n) if a[0] != "error"]
        for s in range(10, b - 5):                                 # case with one or two branches
            for t in terms(s, n):
                if t[0] in ("error", "lam", "delay", "builtin"): continue
                left = b - 5 - s
                r += [("case", t, [x]) for x in terms(left - 1, n)] if left > 4 else []
                for i in range(4, left - 5):
                    r += [("case", t, [x, y]) for x in terms(i, n) for y in terms(left - 2 - i, n)]
        for i in (0, 1):
            if b == 13: r.append(("constr", i, []))
            r += [("constr", i, [x]) for x in terms(b - 14, n)] if b > 17 else []
    return r
# ---- values
pr = lambda i: P(C(1, ref(i)), C(0, addr("builder")))
D1 = [C(0), I(0), I(1), h28(2), addr("builder"), L(), M()]
EXTRA = [[]] + [[d] for d in D1] + [[D1[0], D1[1]], [L(), L(), L()]]
REST = [()] + [(pr(3),), (pr(3), pr(4)), (P(C(2, scr(9)), I(0)),)]
RANGE = [rng(None, None), rng(5, None), rng(5, 9)]; PAIR = [pr(5), pr(7)]
def cases():
    for i, x in enumerate(EXTRA):
        for j, r in enumerate(REST):
            for k, g in enumerate(RANGE): yield (i == j == 0), dict(e=x, r=r, g=g, p=PAIR[(i + j + k) % 2], n=[])
CASES = sorted(cases(), key=lambda c: -c[0])
def env(c, w=addr("builder")):
    e = None
    for v in reversed([0, [w] + c["e"], c["g"], [I(10**12)], h28(1)]): e = (v, e)
    return e
END = {"case X error unit": (21, lambda v: engine_case(v, 2) == 1), "case X unit": (16, lambda v: engine_case(v, 1) == 0), "case X unit error": (21, lambda v: engine_case(v, 2) == 0), "X": (0, lambda v: v is UNIT)}
def engine_case(v, nb):
    """which branch runs with no arguments left over, else None"""
    c = v.__class__
    if c is list or c is tuple: return 1 if not v and nb == 2 else None
    if c is bool: return int(v) if int(v) < nb else None
    if c is int: return v if 0 <= v < nb else None
    if c is engine.K: return v.t if not v.xs and v.t < nb else None
    if v is UNIT: return 0 if nb == 1 else None
    return None
engine.LIMIT[0] = 1000 * 100 * MEM                                  # the step count is reset for every run, and a run past 1,000 steps is a loop
def go(f, e, args):
    C_[0] = 0; h = f(e)
    for a in args:
        if h.__class__ is engine.F or not callable(h): raise Bad
        h = h(a)
    return h
def orders(spares, withrange):
    items = ["e", "r"] + (["g"] if withrange else []) + spares
    return sorted(set(itertools.permutations(items)))
def search(sets, mx=MAX, out=True):
    T = [(b, t) for b in range(4, mx + 1) for t in terms(b, 0)]; hits = []; F = []
    for b, t in T:
        try: f = comp(t)
        except engine.Unsupported: continue
        F.append((b, t, f))
    for spares, wr in sets:
        os_ = orders(spares, wr); n = 0
        for b, t, f in F:
            for o in os_:
                live = None
                for want, c in CASES:
                    try: v = go(f, env(c), [c[k] for k in o])
                    except (Bad, engine.Over, RecursionError): v = None
                    except (AttributeError, TypeError, IndexError, KeyError, ValueError, OverflowError): v = None
                    ok = {k for k, (_, g) in END.items() if v is not None and g(v)}
                    live = (ok if want else set(END) - ok) if live is None else live & (ok if want else set(END) - ok)
                    if not live: break
                for k in live or (): hits.append((b, uplc.text(t, tuple(reversed(SCOPE))), " ".join(o), k)); n += 1
        if out: print(f"spares {spares or 'none'}, range {'waiting' if wr else 'not waiting'}: {len(F)} terms, {len(os_)} orders, {n} exact", flush=True)
    return hits
NAMES = dict(e="extra", r="rest", g="range", p="PAIR", n="NIL")
def show(h): print("  ", h[0], "bits", h[1], "| order:", " ".join(NAMES[x] for x in h[2].split()), "| ending:", h[3])
if __name__ == "__main__":
    t0 = time.time(); print("terms by size", {b: len(terms(b, 0)) for b in range(4, MAX + 1)})
    print("CONTROL 1, no spare:"); [show(h) for h in search([([], True)], min(MAX, 23)) if h[0] <= 20][:20]
    print("CONTROL 2, one NIL, planted answer (\\ _ #chooseList), 23 bits:"); hs = search([(["n"], True)], 23); [show(h) for h in hs if h[0] == 23][:12]
    print("time", round(time.time() - t0))
