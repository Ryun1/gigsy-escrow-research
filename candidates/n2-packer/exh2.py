"""exh.py SECONDS FILE..: at every position, try every small term over the scope."""
import time, sys, multiprocessing as mp; sys.path[:0]=["candidates/auto","lab"]
from rw import *
import beam
import os; HOLE = [None]; CAP = int(os.environ.get("CAP", "33"))
B_ = ["headList", "tailList", "dropList", "unConstrData", "unListData", "unIData", "unBData", "unMapData", "equalsData", "listData", "iData", "bData", "constrData", "mkCons", "fstPair", "sndPair", "nullList", "unValueData", "lessThanEqualsInteger", "lessThanInteger", "equalsInteger", "equalsByteString", "chooseUnit", "ifThenElse", "lookupCoin", "chooseList"]
del B_[-1]
CONST = [("k", "unit", ()), ("k", "bool", False), ("k", "bool", True), ("k", "int", 0), ("k", "int", 1), ("k", "bytes", b"")]
bw = lambda t, d=0: uplc.bits(t, 0)
def tb(t):
    k = t[0]
    return {"v": lambda: 12, "b": lambda: 11 + 4 * uplc.FORCES.get(t[1], 0), "e": lambda: 4, "k": lambda: dict(unit=10, bool=11, int=18, bytes=22)[t[1]], "l": lambda: 4 + tb(t[2]), "a": lambda: 4 + tb(t[1]) + tb(t[2]), "c": lambda: 5 + tb(t[1]) + sum(1 + tb(b) for b in t[2])}[k]()
def terms(sc, cap):
    x, y = ("v", "X"), ("v", "Y"); E = ("e",)
    vs = [("v", s) for s in dict.fromkeys(sc)]; bs = [("b", n) for n in B_]; at = vs + bs + CONST
    fn = vs + bs; L1 = lambda b: ("l", "X", b)
    def small(z):   # atoms and single applications with extra vars z in scope
        a = at + z
        yield from a
        for f in fn + z:
            for u in a: yield ("a", f, u)
    s0 = list(small([])); yield from s0
    yield E
    for b in small([x]): yield L1(b)
    for b in vs + bs + CONST + [x, y]: yield L1(("l", "Y", b))
    for f in fn:
        for u in s0[len(at):]:
            t = ("a", f, u)
            if tb(t) <= cap: yield t
            if u[1] != f: 
                t = ("a", u, f)
                if tb(t) <= cap: yield t
    if cap >= 18:
        for s in s0:
            if s[0] != "a" and s[0] != "v": continue
            for b in fn + CONST:
                for t in (("c", s, (b,)), ("c", s, (L1(b),)), ("c", s, (b, E)), ("c", s, (E, b)), ("c", s, (L1(("l", "Y", x)),)), ("c", s, (L1(("l", "Y", y)),))):
                    if tb(t) <= cap: yield t
def two(sc, cap):
    vs = [("v", s) for s in dict.fromkeys(sc)]; at = vs + CONST[:4] + [("b", "headList"), ("b", "tailList"), ("b", "listData")]
    for s in vs:
        for a in at:
            for b in at: yield ("c", s, (a, b))
def work(job):
    src, p, end = job; root = src; W = get(root, p); sc = None
    for q, t, s in walk(root):
        if q == p: sc = s; break
    par = get(root, p[:-1]) if p else None
    if W[0] == "l" and False: return []
    u0 = tb_ = uplc.bits(db(root)); wb = bits_at(W); cap = min(wb + 17, CAP); outs = []; n = 0
    H = ("v", "HOLE")
    holed = put(root, p, H); f = comp_h(holed)
    c0 = AW[0]; base = smooth0(root); seen = set()
    for t in itertools.chain(terms(sc, cap), two(sc, cap) if cap >= 36 else ()):
        n += 1
        if n % 200 == 0 and time.time() > end: outs.append(("TIMEOUT", p)); break
        try: HOLE[0] = comp(t, sc)
        except KeyError: continue
        try: r = run(f, c0)
        except TypeError: continue
        if r is None or t == W: continue
        u = put(root, p, t); g = comp(u)
        try: rt = runtime(g)
        except TypeError: continue
        if rt is None: continue
        b = bitsof(u); sm = 5.5 * b + rt
        if sm > base + 88: continue
        if beam.good(g): outs.append((sm, award(b, rt), b, rt, p, show(W)[:60], show(t), uniq(u)))
    return [("N", n)] + outs
def bits_at(t): return tb(t) if t[0] != "s" else 60
def smooth0(t): return 5.5 * bitsof(t) + runtime(comp(t))
_oc = comp
def comp_h(t, env=()):
    import core
    def c2(t, env=()):
        if t == ("v", "HOLE"): return lambda e: HOLE[0](e)
        return _oc(t, env)
    core.comp = c2
    try: return c2(t, env)
    finally: core.comp = _oc
if __name__ == "__main__":
    secs = float(sys.argv[1]); t0 = time.time()
    def init2():
        beam.init(); f = comp(uniq(named(cost.load("candidates/n2-packer/UNSAFE-r1-named.src"))))
        beam.S = sorted(beam.S, key=lambda x: allowed(f, x[0]) == x[1]); print("hole cases first:", sum(allowed(f, r) != w for r, w in beam.S), flush=True)
    with mp.get_context("fork").Pool(1, init2) as P_:
        for f in sys.argv[2:]:
            root = uniq(named(cost.load(f))); print(Path(f).name, bitsof(root), round(smooth0(root), 1))
            ks = {p: show(t) for p, t, _ in walk(root) if p}
            pick = [p for p, t in ks.items() if t in ("true", "unit", "tag17") or "range" in t and tb(get(root, p)) < 60]
            print(len(pick), "positions", [ks[p][:40] for p in pick], flush=True); jobs = [(root, p, time.time() + secs * (i + 1) / len(pick) * 1.0) for i, p in enumerate(pick)]
            res = []; n = 0; to = 0
            for r in P_.imap_unordered(work, jobs):
                for x in r:
                    if x[0] == "N": n += x[1]
                    elif x[0] == "TIMEOUT": to += 1
                    else: res.append(x)
            print(f"{n} terms at {len(jobs)} positions, {to} cut short, {time.time()-t0:.0f}s, {len(res)} equivalents")
            for x in sorted(res, key=lambda x: x[0])[:25]: print(f"  smooth {x[0]:.1f} award {x[1]:.1f} bits {x[2]}  {x[5]}  =>  {x[6]}")
