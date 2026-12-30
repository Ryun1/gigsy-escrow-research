"""region1.py with three faults fixed: unhashable keys for function values, memo keys that treated all functions as equal, and a lower bound of 12 for a refund value (true costs 11).
region1c.py LIMIT [part=I/N] [tagA] [plant] lite: the redeemer's opening with two holes, searched top down on all test redeemers at once.
A (the award) sits where variables hold w (and with tagA the tag, which the payment proves to be 0); R(v) (the refund) returns v to `case v error unit`.
LIMIT counts everything but A's insides and R's insides except v. Today: c10 76 (tagA), snap5 94."""
import sys, time; sys.path.insert(0, "candidates/x15"); sys.setrecursionlimit(10000)
from triple import *
LIMIT = int(sys.argv[1]); TAGA = "tagA" in sys.argv; PLANT = "plant" in sys.argv; DROP = "drop" in sys.argv; LSYN = 23; t0 = time.time()
X = [I(0), L(), C(0), C(1), h28(2), W, C(1, I(0))]; ONE = (pr(3),); TWO = (pr(3), pr(4))
def reds(full):
    r = [("a", C(0, W), ONE), ("r", C(1), ONE), ("r", C(1), TWO), ("b", C(0, W), TWO), ("b", C(0), ONE), ("b", C(0, W, I(0)), ONE), ("b", C(0, W, C(0)), ONE), ("b", C(0, W, W), ONE), ("b", C(0, W, L()), ONE), ("b", C(1, W), ONE), ("b", C(1, W, W), ONE),
         ("b", C(2, W), ONE), ("b", C(2), ONE), ("b", C(1, I(0)), ONE), ("b", C(2**64, W), ONE), ("b", C(3), ONE), ("b", C(0, I(0), W), ONE), ("b", C(0, W, C(1), I(0)), ONE)]
    if full: r += [("b", C(t, *f), m) for t in (0, 1, 2, 3, 6, 7, 2**40, 2**64) for f in [()] + [(x,) for x in X] + [(x, y) for x in X for y in X] + [(W, x, y) for x in X[:4] for y in X[:4]] for m in (ONE, TWO) if not (t == 1 and f == ()) and not (t == 0 and f == (W,) and m is ONE) and not (t == 0 and f and f[0] is not W and False)] + [("b", x, ONE) for x in (I(0), I(1), L(), L(W), M(), M((W, W)), h28(1))]
    return r
def helper(src): return comp(uplc.parse(src))(None)
OPEN = helper("(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"); SEARCH = helper("(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))")
ATMOST1 = helper("(\\ l (case l (\\ h t (case t error [#mkCons h t])) l))")
VARS = ["red", "cr", "more", "poster", "search", "open"] + ["atmost1"] * PLANT
def start(full):
    r = []
    for k, d, m in reds(full):
        if DROP and k == "b" and d.k == "C" and d.v[0] == 0 and d.v[1][:1] and isW(d.v[1][0]): continue   # control: extra fields allowed
        info = C(1, ref(5), C(0, C(0, h28(1), I(10**12)))); r.append((k, (d, [d, info], [info], h28(1), SEARCH, OPEN) + ((ATMOST1,) if PLANT else ()), (m,)))
    return r
FAIL = object()
def ky(v): return ("X",) if v is FAIL else key(v)
def ap(f, *a):
    C_[0] = 0
    try:
        for x in a:
            if f.__class__ is engine.F or not callable(f): return FAIL
            f = f(x)
        return f
    except BADX: return FAIL
FV = {x: b_ for x, b_ in ((x, comp(functools.reduce(lambda t, _: ("force", t), range(FORCES.get(x, 0)), ("builtin", x)))(None)) for x in BUILT)}
FB = {x: 11 + 4 * FORCES.get(x, 0) for x in BUILT}
U1 = [x for x in BUILT if ARITY[x] == 1]; U2 = [x for x in BUILT if ARITY[x] == 2]
import triple, resource, collections
SERIAL = itertools.count(); BANKS = collections.OrderedDict(); HELD = [0]; SYN = {}; FKEEP = {}
_key = triple.key
def key(v):
    """triple.key, with a lasting number for each function (its address could be used again once it is freed)"""
    c = v.__class__
    if c is D or c is bool or c is int or c is bytes or c is str: return _key(v)
    if c is list: return ("L", tuple(map(key, v)))
    if c is tuple: return ("M" if v and v[0].__class__ is P else "L", tuple(map(key, v))) if v else ("M", ())
    if c is P: return ("P", key(v.a), key(v.b))
    if c is K: return ("K", v.t, tuple(map(key, v.xs)))
    if v is UNIT: return ("u",)
    if c is engine.F: return ("F", v.n, key(v.f))                                 # a builtin still to be forced: the same one is the same value
    try: return ("f", v.uid)
    except AttributeError: pass
    try: v.uid = u = next(SERIAL); return ("f", u)
    except AttributeError: FKEEP[id(v)] = v; return ("f", "id", id(v))     # no room for a number: keep it alive
def caseof(v, bs):
    """value of (case v bs), bs values already (a branch that isn't taken doesn't matter)"""
    c = v.__class__
    if c is list or c is tuple: i, a = (0, (v[0], v[1:])) if v else (1, ())
    elif c is bool or c is int: i, a = int(v), ()
    elif c is K: i, a = v.t, v.xs
    elif c is P: i, a = 0, (v.a, v.b)
    else: return None
    return (i, a) if i >= 0 else None
def bank(envs, goods, mx):
    """distinct value vectors of plain terms over these environments: [(bits, name, values)] by size"""
    k = (tuple(tuple(map(ky, e)) for e in envs), goods)
    if k in BANKS and BANKS[k][0] >= mx: BANKS.move_to_end(k); return [x for x in BANKS[k][1] if x[0] <= mx]
    n = len(envs[0]); seen = {}; by = {}; N = len(envs)
    def add(b, name, vs):
        if b > mx or any(vs[i] is FAIL for i in goods): return
        s = tuple(map(ky, vs))
        if s in seen: return
        seen[s] = 1; by.setdefault(b, []).append((b, name, vs))
    if n not in SYN: T = gen(n); SYN[n] = [(b, t, comp(t)) for b in range(10, LSYN + 1) for t in T(b, 0, 0) if t[0] != "delay"]      # nothing outside such a term could force it
    for i in range(n): add(12, ("v", i), tuple(e[i] for e in envs))
    E = [mkenv(e) for e in envs]
    syn = {}
    for b, t, f in SYN[n]:
        if b <= mx: syn.setdefault(b, []).append((t, f))
    order = list(goods) + [i for i in range(N) if i not in goods]
    def vec(f):                                               # values on every case, or None as soon as a good case fails
        o = [FAIL] * N
        for j, i in enumerate(order):
            v = f(i)
            if v is FAIL and j < len(goods): return None
            o[i] = v
        return tuple(o)
    def addv(b, name, f):
        vs = vec(f)
        if vs is not None and vs[goods[0]].__class__ is not Z: add(b, name, vs)
    for b in range(10, mx + 1):
        for t, f in syn.get(b, ()): 
            def sp(i):
                v = spine(f, E[i], []); return FAIL if v is None else v
            addv(b, ("t", t), sp)
        for f in U1:
            for a in by.get(b - 4 - FB[f], ()): addv(b, (f, a[1]), lambda i: FAIL if a[2][i] is FAIL else ap(FV[f], a[2][i]))
        for f in U2:
            r = b - 8 - FB[f]
            for i in range(10, r - 9):
                for a in by.get(i, ()):
                    if a[2][goods[0]].__class__ is engine.F or callable(a[2][goods[0]]): continue
                    for c in by.get(r - i, ()): addv(b, (f, a[1], c[1]), lambda i: FAIL if a[2][i] is FAIL or c[2][i] is FAIL else ap(FV[f], a[2][i], c[2][i]))
        for kb in range(11, min(b - 16, 24) + 1):                 # one-branch case, and `open`, with a small function
            for fn in by.get(kb, ()):
                if not callable(fn[2][goods[0]]): continue
                for a in by.get(b - 6 - kb, ()):
                    def cs1(i):
                        v = a[2][i]; g = fn[2][i]; c = None if v is FAIL else caseof(v, 1); return ap(g, *c[1]) if c and c[0] == 0 and g is not FAIL else FAIL
                    addv(b, ("case", a[1], fn[1]), cs1)
                for a in by.get(b - 20 - kb, ()): addv(b, ("open", fn[1], a[1]), lambda i: FAIL if fn[2][i] is FAIL or a[2][i] is FAIL else ap(OPEN, fn[2][i], a[2][i]))
        if PLANT:
            for a in by.get(b - 16, ()): addv(b, ("atmost1", a[1]), lambda i: FAIL if a[2][i] is FAIL else ap(ATMOST1, a[2][i]))
    out = [x for b in sorted(by) for x in by[b]]; 
    if k in BANKS: HELD[0] -= len(BANKS.pop(k)[1])
    BANKS[k] = (mx, out); HELD[0] += len(out)
    while HELD[0] > HOLD and len(BANKS) > 1: HELD[0] -= len(BANKS.popitem(last=False)[1][1])      # oldest first; it can be rebuilt
    return out
isW = lambda v: v.__class__ is D and v.key == W.key
def accept(v): return v.__class__ in (list, tuple) and not v or v is True or v.__class__ is int and v == 1
NODES = [0]; MEMO = {}
def lb(cs):
    aw = [c for c in cs if c[0] == "a"]; rf = any(c[0] == "r" for c in cs); r = 0
    if aw:
        _, e, st = aw[0]
        if any(isW(v) for v in e): r = 0
        else: r = next((4 * (i + 1) for i, v in enumerate(st) if isW(v)), 4 if rf else 20)
    return r + (11 if rf else 0) + (19 if aw and rf else 0)
PI, PN = next((tuple(map(int, a[5:].split("/"))) for a in sys.argv if a.startswith("part=")), (0, 1)); DS = 3
def solve(cs, B, depth=0, chain=True):
    """least (bits, term) that is right on every case, or None"""
    if not any(c[0] != "b" for c in cs): return (4, "error") if B >= 4 else None
    if lb(cs) > B: return None
    k = tuple((c[0], tuple(map(ky, c[1])), tuple(map(ky, c[2]))) for c in cs) + ((depth,) if chain and depth <= DS and PN > 1 else ()); m = MEMO.get(k); here = chain and depth == DS and PN > 1; pick = itertools.count()
    mine = lambda: not here or next(pick) % PN == PI
    if m and (m[1] is not None or m[0] >= B): return m[1] if m[1] is None or m[1][0] <= B else None
    NODES[0] += 1
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2.5e9: sys.exit(f"STOPPED at 2.5 GB, not finished: limit {LIMIT}, nodes {NODES[0]}")
    best = None; B0 = B
    aw = any(c[0] == "a" for c in cs); rf = any(c[0] == "r" for c in cs); goods = tuple(i for i, c in enumerate(cs) if c[0] != "b"); n = len(cs[0][1])
    def upd(b, t):
        nonlocal best, B
        if b <= B: best = (b, t); B = b - 1
    TL = FV["tailList"]
    if aw and not rf:
        for i in range(n):
            for j in range(n) if TAGA else (0,):
                ok = True
                for g, e, st in cs:
                    good = isW(e[i]) and (not TAGA or e[j].__class__ is int and e[j] == 0); v = ap(TL, *st) if good and st else FAIL
                    if (v is not FAIL and accept(v)) != (g == "a"): ok = False; break
                if ok: upd(0, f"A(w=v{i}" + (f",tag=v{j})" if TAGA else ")")); break
            if best: break
    bk = None
    room = B - (lb(cs) - (19 if aw and rf else 12 if rf else 0)) if not (aw and rf) else B - 7 - 16
    if rf and not aw and B >= 11:
        for b, nm, vs in bank([c[1] for c in cs], goods, min(B, 32)):
            if b > B: break
            if all((v is not FAIL and len(c[2]) == 1 and accept(v)) == (c[0] == "r") for v, c in zip(vs, cs)): upd(b, ("R", nm)); break
    if best and best[0] <= 11: MEMO[k] = (B0, best); return best
    if B >= 4 and mine() and all(c[2] for c in cs if c[0] != "b"):                                            # lambda
        r = solve([(g, e + (st[0],), st[1:]) for g, e, st in cs if st], B - 4, depth + 1, chain)
        if r: upd(r[0] + 4, ("\\", r[1]))
    if B >= 16 and mine() and all(c[2] and c[2][0].__class__ is D for c in cs if c[0] != "b"):               # open with the rest as its continuation
        nx = opened([(g, e, st[0], st[1:]) for g, e, st in cs if st])
        r = nx and solve(nx, B - 16, depth + 1, chain)
        if r: upd(r[0] + 16, ("open", r[1]))
    rest = lb(cs)
    mx = min(CAP, B - 6 - (16 if aw and rf else 0) - 0)
    if mx >= 12:
        succ = {}
        for b, nm, vs in bank([c[1] for c in cs], goods, mx):
            gr = {}; ok = True
            for v, (g, e, st) in zip(vs, cs):
                c = None if v is FAIL else caseof(v, 0)
                if c is None or c[0] > 3:
                    if g != "b": ok = False; break
                    continue
                gr.setdefault(c[0], []).append((g, e, tuple(c[1]) + st))
            if ok:
                top = max(i for i, x in gr.items() if any(c[0] != "b" for c in x)); gr = {i: x for i, x in gr.items() if i <= top}
                need = 4 + b + 1 + sum(1 + (lb(gr[i]) if i in gr and any(c[0] != "b" for c in gr[i]) else 4) for i in range(top + 1))
                if need > B: pass
                else:
                    sk = tuple((i, tuple((c[0], len(c[1]), tuple(ky(v) for v in c[2])) for c in gr.get(i, ()))) for i in range(top + 1))
                    if sk not in succ: succ[sk] = (need, b, nm, gr, top)
            # opening a value with `open` and a continuation: [open T x]
            if b + 20 + 4 <= B and all(v is not FAIL and v.__class__ is D for v, c in zip(vs, cs) if c[0] != "b"):
                nx = opened([(g, e, v, st) for v, (g, e, st) in zip(vs, cs) if v is not FAIL])
                if nx and 20 + b + lb(nx) <= B:
                    sk = ("open",) + tuple((c[0], tuple(ky(v) for v in c[2])) for c in nx)
                    if sk not in succ: succ[sk] = (20 + b + lb(nx), b, ("open", nm), nx, None)
        for need, b, nm, gr, top in sorted(succ.values(), key=lambda x: x[0]):
            if need > B: break
            if not mine(): continue
            if top is None:
                r = solve(gr, B - 20 - b, depth + 1, chain)
                if r: upd(20 + b + r[0], ("[open", r[1], nm))
                continue
            tot = 5 + b + top + 1; bs = {}; left = {i: (lb(gr[i]) if i in gr and any(c[0] != "b" for c in gr[i]) else 4) for i in range(top + 1)}
            one = sum(i in gr and any(c[0] != "b" for c in gr[i]) for i in range(top + 1)) == 1
            for i in sorted(range(top + 1), key=lambda i: left[i]):
                oth = sum(left[j] for j in left if j != i and j not in bs); r = solve(gr[i], B - tot - oth, depth + 1, chain and one) if i in gr else (4, "error")
                if r is None: break
                bs[i] = r[1]; tot += r[0]
            else: upd(tot, ("case", nm, *[bs[i] for i in range(top + 1)]))
        # let: name a value (8 bits), only for terms dearer than a variable
        if B - 8 >= 22 + lb(cs) and LET:
            for b, nm, vs in bank([c[1] for c in cs], goods, min(mx, B - 8 - lb(cs))):
                if b <= 12 or callable(vs[goods[0]]) or 8 + b + lb(cs) > B or not mine(): continue
                r = solve([(g, e + (v,), st) for v, (g, e, st) in zip(vs, cs) if v is not FAIL], B - 8 - b, depth + 1, chain)
                if r: upd(8 + b + r[0], ("let", nm, r[1]))
    MEMO[k] = (B0, best); return best
def opened(xs):
    r = []
    for g, e, d, st in xs:
        if d.__class__ is D and d.k == "C" and d.v[1]: r.append((g, e, (d.v[1][0], list(d.v[1][1:])) + st))
        elif g != "b": return None
    return r
HOLD = 150_000                                                  # term vectors kept in all banks together
CAP = next((int(a[3:]) for a in sys.argv if a.startswith("cap")), 40); LET = "let" in sys.argv
if __name__ == "__main__":
    print("least that serves:", solve(start(False), LIMIT)); print(f"limit {LIMIT}, plain terms to {CAP} bits, nodes {NODES[0]}, {time.time() - t0:.0f}s, peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9:.1f} GB, {len(FKEEP)} kept alive {collections.Counter(type(x).__name__ for x in FKEEP.values()).most_common(3)}")
