"""Named AST, fast costed evaluator, targeted accept/reject contexts."""
import sys, math, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lab"))
import uplc, ctx, cost, fuzz
from ctx import *
sys.setrecursionlimit(20000)
STEP = 100 * .0577 + 16000 * .0000721
# ---- named AST: ('v',n) ('l',n,b) ('a',f,x) ('b',name) [forces included] ('k',ty,v) ('e',) ('c',s,bs) ('s',tag,args)
def named(t, env=(), ctr=None):
    ctr = ctr if ctr is not None else [0]
    k = t[0]
    if k == "var": return ("v", env[len(env) - 1 - t[1]])
    if k == "lam":
        ctr[0] += 1; n = f"{t[2].rstrip('0123456789_') or 'u'}{ctr[0]}"
        return ("l", n, named(t[1], (*env, n), ctr))
    if k == "app": return ("a", named(t[1], env, ctr), named(t[2], env, ctr))
    if k == "force":
        u = t
        while u[0] == "force": u = u[1]
        if u[0] != "builtin": return ("f", named(t[1], env, ctr))
        return ("b", u[1])
    if k == "delay": return ("z", named(t[1], env, ctr))
    if k == "builtin": return ("b", t[1])
    if k == "error": return ("e",)
    if k == "case": return ("c", named(t[1], env, ctr), tuple(named(b, env, ctr) for b in t[2]))
    if k == "constr": return ("s", t[1], tuple(named(b, env, ctr) for b in t[2]))
    return ("k", t[1], t[2])
def db(t, env=()):
    k = t[0]
    if k == "v":
        for i in range(len(env) - 1, -1, -1):
            if env[i] == t[1]: return ("var", len(env) - 1 - i, t[1])
        raise NameError(t[1])
    if k == "l": return ("lam", db(t[2], (*env, t[1])), t[1])
    if k == "a": return ("app", db(t[1], env), db(t[2], env))
    if k == "b":
        r = ("builtin", t[1])
        for _ in range(uplc.FORCES.get(t[1], 0)): r = ("force", r)
        return r
    if k == "e": return ("error",)
    if k == "c": return ("case", db(t[1], env), [db(b, env) for b in t[2]])
    if k == "s": return ("constr", t[1], [db(b, env) for b in t[2]])
    return ("con", t[1], t[2])
def show(t):
    k = t[0]
    if k == "v": return t[1]
    if k == "l":
        ns = [t[1]]; b = t[2]
        while b[0] == "l": ns.append(b[1]); b = b[2]
        return "(\\ " + " ".join(ns) + " " + show(b) + ")"
    if k == "a":
        xs = [t[2]]; f = t[1]
        while f[0] == "a": xs.append(f[2]); f = f[1]
        return "[" + " ".join(show(x) for x in [f, *reversed(xs)]) + "]"
    if k == "b": return "#" + t[1]
    if k == "e": return "error"
    if k == "c": return "(case " + " ".join(show(x) for x in [t[1], *t[2]]) + ")"
    if k == "s": return "(constr " + str(t[1]) + "".join(" " + show(x) for x in t[2]) + ")"
    return {"int": lambda: str(t[2]), "bytes": lambda: "$", "unit": lambda: "unit", "bool": lambda: str(t[2]).lower()}[t[1]]()
def key(t, env=()):
    """alpha-invariant key"""
    k = t[0]
    if k == "v":
        for i in range(len(env) - 1, -1, -1):
            if env[i] == t[1]: return len(env) - 1 - i
        return t[1]
    if k == "l": return ("l", key(t[2], (*env, t[1])))
    if k == "a": return ("a", key(t[1], env), key(t[2], env))
    if k == "c": return ("c", key(t[1], env), *[key(b, env) for b in t[2]])
    if k == "s": return ("s", t[1], *[key(b, env) for b in t[2]])
    return t
# ---- values: D data, python list, P pair, int, bool, bytes, (), K constr, callables
class Bad(Exception): pass
class D:
    __slots__ = ("k", "v", "size", "key", "nodes")
    def __init__(s, k, v):
        s.k, s.v = k, v
        if k == "I": s.size = 4 + uplc.isize(v); s.key = ("I", v); s.nodes = 1
        elif k == "B": s.size = 4 + uplc.bsize(v); s.key = ("B", v); s.nodes = 1
        elif k == "C": s.size = 4 + sum(x.size for x in v[1]); s.key = ("C", v[0], *[x.key for x in v[1]]); s.nodes = 1 + sum(x.nodes for x in v[1])
        elif k == "L": s.size = 4 + sum(x.size for x in v); s.key = ("L", *[x.key for x in v]); s.nodes = 1 + sum(x.nodes for x in v)
        else: s.size = 4 + sum(a.size + b.size for a, b in v); s.key = ("M", *[(a.key, b.key) for a, b in v]); s.nodes = 1 + sum(a.nodes + b.nodes for a, b in v)
def mk(d):
    if d is None: return D('C', (9, []))
    k, v = d
    if k in "IB": return D(k, v)
    if k == "C": return D(k, (v[0], [mk(x) for x in v[1]]))
    if k == "L": return D(k, [mk(x) for x in v])
    return D(k, [(mk(a), mk(b)) for a, b in v])
class P:
    __slots__ = ("a", "b")
    def __init__(s, a, b): s.a, s.b = a, b
class K:
    __slots__ = ("t", "xs")
    def __init__(s, t, xs): s.t, s.xs = t, xs
class V(dict): pass
class Z:
    def __init__(s, f, e): s.f, s.e = f, e
C_ = [0.0, 0]          # lovelace, steps
FL = {n: m * .0577 + c * .0000721 for n, (c, m) in uplc.FLAT.items()}
def _d(x, k):
    if x.__class__ is not D or x.k != k: raise Bad
    return x.v
def one(n, f):
    c = FL[n]
    def g(x):
        C_[0] += c; return f(x)
    return g
def _head(x):
    if x.__class__ is not list or not x: raise Bad
    return x[0]
def _tail(x):
    if x.__class__ is not list or not x: raise Bad
    return x[1:]
def _unc(x):
    v = _d(x, "C"); return P(v[0], v[1])
def _need(x, c):
    if x.__class__ is not c: raise Bad
    return x
def _drop(n):
    def g(l):
        if n.__class__ is not int or l.__class__ is not list: raise Bad
        C_[0] += 4 * .0577 + (116711 + 1957 * abs(n)) * .0000721; return l[max(n, 0):]
    return g
def _eqd(a):
    def g(b):
        if a.__class__ is not D or b.__class__ is not D: raise Bad
        C_[0] += .0577 + (898148 + 27279 * min(a.size, b.size)) * .0000721; return a.key == b.key
    return g
def _eqb(a):
    def g(b):
        if a.__class__ is not bytes or b.__class__ is not bytes: raise Bad
        C_[0] += .0577 + (28755 + 75 * uplc.bsize(a) if len(a) == len(b) else 30623) * .0000721; return a == b
    return g
def _cmp(c0, c1, f):
    def h(a):
        def g(b):
            if a.__class__ is not int or b.__class__ is not int: raise Bad
            C_[0] += .0577 + (c0 + c1 * min(uplc.isize(a), uplc.isize(b))) * .0000721; return f(a, b)
        return g
    return h
def _uv(x):
    v = _d(x, "M"); s = x.nodes; C_[0] += (1 + 11 * s) * .0577 + (1000 + 95933 * s + s * s) * .0000721
    r = V()
    for c, m in v:
        for t, q in _d(m, "M"): r[_d(c, "B"), _d(t, "B")] = _d(q, "I")
    return r
def _lc(a):
    def f(b):
        def g(v):
            if a.__class__ is not bytes or b.__class__ is not bytes or v.__class__ is not V: raise Bad
            cs = {}
            for c, _ in v: cs[c] = cs.get(c, 0) + 1
            dep = len(cs).bit_length() + max(cs.values()).bit_length() if v else 0
            C_[0] += .0577 + (219951 + 9444 * dep) * .0000721; return v.get((a, b), 0)
        return g
    return f
def _ite(c):
    def f(a):
        def g(b):
            if c.__class__ is not bool: raise Bad
            C_[0] += FL["ifThenElse"]; return a if c else b
        return g
    return f
def _cu(u):
    def g(b):
        if u != (): raise Bad
        C_[0] += FL["chooseUnit"]; return b
    return g
def _constr(i):
    def g(l):
        if i.__class__ is not int or l.__class__ is not list or any(x.__class__ is not D for x in l): raise Bad
        C_[0] += FL["constrData"]; return D("C", (i, l))
    return g
def _cons(x):
    def g(l):
        if l.__class__ is not list: raise Bad
        C_[0] += FL["mkCons"]; return [x, *l]
    return g
def _ldata(l):
    if l.__class__ is not list or any(x.__class__ is not D for x in l): raise Bad
    return D("L", l)
BI = dict(headList=one("headList", _head), tailList=one("tailList", _tail), unConstrData=one("unConstrData", _unc),
          unListData=one("unListData", lambda x: _d(x, "L")), unIData=one("unIData", lambda x: _d(x, "I")), unBData=one("unBData", lambda x: _d(x, "B")),
          unMapData=one("unMapData", lambda x: [P(a, b) for a, b in _d(x, "M")]),
          fstPair=one("fstPair", lambda x: _need(x, P).a), sndPair=one("sndPair", lambda x: _need(x, P).b), nullList=one("nullList", lambda x: not _need(x, list)),
          iData=one("iData", lambda x: D("I", _need(x, int))), bData=one("bData", lambda x: D("B", _need(x, bytes))), listData=one("listData", _ldata),
          mkNilData=one("mkNilData", lambda x: []), dropList=_drop, equalsData=_eqd, equalsByteString=_eqb, unValueData=_uv, lookupCoin=_lc, ifThenElse=_ite, chooseUnit=_cu,
          constrData=_constr, mkCons=_cons, chooseList=lambda l: lambda a: lambda b: b if _need(l, list) else a,
          addInteger=lambda a: lambda b: _need(a, int) + _need(b, int), lessThanEqualsByteString=lambda a: lambda b: _need(a, bytes) <= _need(b, bytes),
          lessThanEqualsInteger=_cmp(43285, 552, lambda a, b: a <= b), lessThanInteger=_cmp(44749, 541, lambda a, b: a < b), equalsInteger=_cmp(51775, 558, lambda a, b: a == b))
LIMIT = [6000]
def comp(t, env=()):
    k = t[0]
    if k == "v":
        n = 0
        for i in range(len(env) - 1, -1, -1):
            if env[i] == t[1]: break
            n += 1
        if n == 0:
            def f(e): C_[0] += STEP; return e[0]
        elif n == 1:
            def f(e): C_[0] += STEP; return e[1][0]
        elif n == 2:
            def f(e): C_[0] += STEP; return e[1][1][0]
        else:
            def f(e):
                C_[0] += STEP
                for _ in range(n): e = e[1]
                return e[0]
        return f
    if k == "l":
        b = comp(t[2], (*env, t[1]))
        def f(e): C_[0] += STEP; return lambda x: b((x, e))
        return f
    if k == "a":
        g, x = comp(t[1], env), comp(t[2], env)
        def f(e):
            C_[0] += STEP; C_[1] += 1
            if C_[1] > LIMIT[0]: raise Bad
            h = g(e); y = x(e)
            if not callable(h): raise Bad
            return h(y)
        return f
    if k == "b":
        c = STEP * (1 + uplc.FORCES.get(t[1], 0)); v = BI[t[1]]
        def f(e): C_[0] += c; return v
        return f
    if k == "f":
        g = comp(t[1], env)
        def f(e):
            h = g(e)
            if h.__class__ is not Z: raise Bad
            return h.f(h.e)
        return f
    if k == "z":
        g = comp(t[1], env)
        return lambda e: Z(g, e)
    if k == "k":
        v = mk(t[2]) if t[1] == "data" else t[2]
        def f(e): C_[0] += STEP; return v
        return f
    if k == "e":
        def f(e): raise Bad
        return f
    if k == "s":
        xs = [comp(x, env) for x in t[2]]; g = t[1]
        def f(e): C_[0] += STEP; return K(g, [x(e) for x in xs])
        return f
    s = comp(t[1], env); bs = [comp(b, env) for b in t[2]]; nb = len(bs)
    def f(e):
        C_[0] += STEP; v = s(e); c = v.__class__
        if c is P: i, a = 0, (v.a, v.b)
        elif c is list: i, a = (0, (v[0], v[1:])) if v else (1, ())
        elif c is bool: i, a = int(v), ()
        elif c is int: i, a = v, ()
        elif c is K: i, a = v.t, v.xs
        elif v == (): i, a = 0, ()
        else: raise Bad
        if not 0 <= i < nb or (nb > 2 and c in (list, bool)) or (nb > 1 and c in (P, tuple)): raise Bad
        r = bs[i](e)
        for x in a:
            if not callable(r): raise Bad
            r = r(x)
        return r
    return f
def run(f, c):
    C_[0] = 0.0; C_[1] = 0
    try:
        g = f(None)
        if not callable(g): return None
        r = g(c)
    except Bad: return None
    return C_[0] + 100 * .0577 + 100 * .0000721 + 2 * STEP if r == () and r.__class__ is tuple else None
AW = [mk(c) for c in ctx.AWARDS]
def runtime(f):
    s = 0.0
    for c in AW:
        r = run(f, c)
        if r is None: return None
        s += r
    return s / len(AW)
def allowed(f, runs): return all(run(f, c) is not None for c in runs)
# ---- targeted transactions: a good award or refund with at most a couple of things changed
def targeted(R):
    kind = R.choice(["award", "award", "refund"])
    lock_at = ["contract"]; amts = [100 * ADA]; dts = [datum()]
    win = R.choice(["builder", "builder*", "thief", "contract", "other", "staked"])
    others = [R.choice(["poster", "poster*", "builder", "thief", "other"]) for _ in range(R.choice([0, 1, 1, 2, 3]))]
    pays = [(win, 100 * ADA, None)] if kind == "award" else [("poster", 100 * ADA, None)]
    if R.random() < .4: pays.insert(R.randint(0, len(pays)), (R.choice(["thief", "poster", win]), R.choice([3, 50, 100]) * ADA, None))
    signers = ["poster"]
    if R.random() < .4: signers.insert(R.randint(0, 1), R.choice(["builder", "thief"]))
    lo = DEADLINE + 1 if kind == "refund" else R.choice([None, DEADLINE - HOUR]); hi = R.choice([None, DEADLINE + 5 * HOUR])
    reds = [AWARD(win) if kind == "award" else REFUND]; purpose = None
    for _ in range(R.choice([0, 1, 1, 1, 2])):
        m = R.randrange(15)
        if m == 0: signers = R.choice([["builder"], [], ["thief", "builder"]])
        elif m == 1: pays = [(w, a - 1, x) if w == win else (w, a, x) for w, a, x in pays]
        elif m == 2: pays = [p for p in pays if p[0] != win]
        elif m == 3: lo = R.choice([None, DEADLINE, DEADLINE - 1])
        elif m == 4: reds = [C(0, addr("poster" if R.random() < .5 else "poster*"))]; pays.append(("poster", 100 * ADA, None)); pays.append(("poster*", 100 * ADA, None))
        elif m in (5, 6): lock_at.append(R.choice(["contract", "staked"])); amts.append(R.choice([2, 100, 50]) * ADA); dts.append(datum()); reds.append(R.choice([reds[0], REFUND, AWARD("thief"), C(2)]))
        elif m == 7: reds[0] = R.choice([C(2), C(0), C(1, I(0)), C(0, addr(win), I(0)), C(0, addr(win), addr(win)), C(2, addr(win)), C(1, addr(win)), C(3), I(0), L(), C(0, C(1)), C(0, I(5)), L(addr(win)), M()])
        elif m == 8: dts[0] = R.choice([None, datum("builder"), C(0, h28(1)), C(1, h28(1), I(DEADLINE)), I(3), C(0, h28(1), h28(2)), C(0, h28(1), I(DEADLINE), I(1))])
        elif m == 9: pays = [(w, a, [(b"\xab" * 28, b"tok", 5)]) for w, a, _ in pays]
        elif m == 10: pays = [(w + "*" if w in ("builder", "thief") else w, a, x) for w, a, x in pays]
        elif m == 11: lock_at[0] = "staked"
        elif m == 12: amts[0] = R.choice([100 * ADA + 1, 2 * ADA, 7000 * ADA])
        elif m == 13: pays = [(w, a // 2, x) for w, a, x in pays] * 2
        elif m == 14 and R.random() < .3:
            pol = B(bytes([SCRIPT]) * 28); cr = C(1, h28(SCRIPT)); purpose = R.choice([C(0, pol), C(2, cr), C(3, I(0), C(0, cr, C(1))), C(4, C(1, cr)), C(5, I(0), C(0, I(1), cr, C(6))), C(1, ref(61), C(0, datum()))])
    ids = R.sample(range(1, 60), 9); ins = []; own = []
    for w, a, d, r in zip(lock_at, amts, dts, reds):
        q = ref(ids.pop(), R.randint(0, 1)); own.append((q, d, r)); ins.append((q, out(w, a, d, R.choice([None, None, [(b"\xab" * 28, b"tok", 7)]]))))
    for w in others: ins.append((ref(ids.pop()), out(w, R.choice([77, 100, 3]) * ADA)))
    ins.sort(key=lambda p: (p[0][1][1][0][1], p[0][1][1][1][1]))
    outs = [out(w, a, None, x) for w, a, x in pays] + ([out("poster", 70 * ADA)] if R.random() < .7 else [])
    if purpose: return [context(ins, outs, signers, reds[0], None, None, lo, hi, purpose=purpose)]
    return [context(ins, outs, signers, r, q, d, lo, hi) for q, d, r in own]
REAL = comp(named(cost.load(ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex"))) if True else None
def marker_cases():
    """'winner' set to other pieces of the context, unpaid or underpaid: all must agree with the real contract"""
    own = ref(5); d = datum(); lk = out("contract", 100 * ADA, d); inp = C(0, own, lk); r = []
    for red_ in [REFUND, AWARD("thief")]:
        pass
    for pays in ([], [out("thief", 5 * ADA)], [out("thief", 100 * ADA)], [out("thief", 5 * ADA), out("poster", 100 * ADA)], [out("contract", 5 * ADA, d)], [out("other", 5 * ADA)]):
        for fake in [d, C(1, own, C(0, d)), own, C(0, d), lk, inp, value(5 * ADA), value(100 * ADA), C(1), h28(1), I(0), C(0, C(0, h28(9)), C(1)), B(b""), L(), C(0, L(h28(1))), REFUND, *pays, C(0, C(0, C(0, h28(9)))), rng(None, None), L(inp), L(*pays), L(h28(1))]:
            for ex in ([], [I(1)], [fake]): r.append([mk(context([(own, lk)], pays, ["poster"], C(0, fake, *ex), own, d))])
    return r
def samekey():
    import itertools
    own, A_, d, r = ref(5), 100 * ADA, datum(), []
    for tag, h, stake, paid, sg in itertools.product((0, 1), (1, 2), (C(1), C(0, C(0, C(0, h28(0x33))))), (A_, A_ - 1), (["poster"], ["builder"])):
        a = C(0, C(tag, h28(h)), stake); c = [mk(context([(own, out("contract", A_, d)), (ref(9), out("poster", A_))], [C(0, a, value(paid), C(0), C(1))], sg, C(0, a), own, d))]
        r.append((c, allowed(REAL, c)))
    return r
def suite(n, seed):
    R = random.Random(seed); out_ = [(c, allowed(REAL, c)) for c in marker_cases()]
    out_ += samekey()
    for _ in range(n):
        runs = [mk(c) for c in (targeted(R) if R.random() < .75 else fuzz.gen(R))]
        out_.append((runs, allowed(REAL, runs)))
    return out_
def bitsof(t): return uplc.bits(db(t))
def award(bits, rt): return 44 * (bits // 8 + 1 + 2) + rt
