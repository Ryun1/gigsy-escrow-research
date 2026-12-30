"""Every test transaction, built from a config. Case i of a suite is always the same transaction, so answers can be kept on disk.
A suite is a full product of awkward choices, or numbered random draws. When a product is larger than its budget, an even spread of it is run."""
import importlib.util, itertools, math, random
from pathlib import Path
import engine
from engine import D
from tx import *
HERE = Path(__file__).resolve().parent
A = 100 * ADA; P1, P2 = b"\xab" * 28, b"\xcd" * 28
TOK = ((P1, b"tok", 5),)

def load_config(name):
    p = Path(name); p = next((q for q in (p, HERE / "configs" / f"{name}.py", HERE / "configs" / p.name) if q.is_file()), None)
    if p is None: raise SystemExit(f"no config called {name}; there are: {', '.join(sorted(q.stem for q in (HERE / 'configs').glob('*.py')))}")
    s = importlib.util.spec_from_file_location("cfg_" + p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); m.NAME = p.stem; m.PATH = p.resolve()
    r = Path(m.REFERENCE); m.REFERENCE_PATH = r if r.is_absolute() else HERE / r
    return m
def reference(cfg): return engine.Program(cfg.REFERENCE_PATH, cfg.VALIDATOR, cfg.PARAMS)

# ---------- pulling Data apart ----------
def subterms(d):
    yield d
    for x in (d.v[1] if d.k == "C" else d.v if d.k == "L" else [y for p in d.v for y in p] if d.k == "M" else ()): yield from subterms(x)
def paths(d, at=()):
    yield at
    for i, x in enumerate(d.v[1] if d.k == "C" else d.v if d.k == "L" else ()): yield from paths(x, (*at, i))
def get(d, p):
    for i in p: d = (d.v[1] if d.k == "C" else d.v)[i]
    return d
def put(d, p, x):
    if not p: return x
    f = list(d.v[1] if d.k == "C" else d.v); f[p[0]] = put(f[p[0]], p[1:], x); return D("C", (d.v[0], f)) if d.k == "C" else D("L", f)
def uniq(ds): return list({d.key: d for d in ds}.values())
def JUNK(): return [I(0), I(1), I(-1), I(3), I(500 * ADA), I(DEADLINE), I(2**70), I(-2**70), B(b""), B(b"x"), B(bytes(32)), h28(1), h28(2), h28(OWN), L(), L(I(1)), L(h28(1)), M(), M((h28(1), I(DEADLINE))), value(5 * ADA), value(500 * ADA),
    C(0), C(1), C(2), C(0, h28(1)), C(1, h28(1)), C(0, L(h28(1))), C(1, I(7)), addr("builder"), addr("poster"), addr("contract"), ref(5), C(0, addr("builder")), C(0, C(0, key(1), NONE))]
SHAPES = {}
def shapes(d):
    """d with one thing wrong with it: another tag, a field missing, added, swapped or wrapped, or any part replaced by junk"""
    if d.key in SHAPES: return SHAPES[d.key]
    r = [d]; J = JUNK()
    for p in paths(d):
        x = get(d, p); new = list(J)
        if x.k == "C":
            t, f = x.v; new += [C(i, *f) for i in (0, 1, 2, 3, 7, 200, 2**62) if i != t] + [C(i) for i in (0, 1, 2, 3)]
            new += [C(t, *f[:i], *f[i + 1:]) for i in range(len(f))] + [C(t, *f, e) for e in (I(0), C(0), C(1), L(), I(DEADLINE), x, *f[:1])] + [C(1 - t if t < 2 else 0, *f, I(0)), C(t, I(0), *f), C(t, *f, C(1), C(0)), C(t, *f[::-1]), L(*f)] + list(f)
        elif x.k == "I": new += [I(x.v + i) for i in (-1, 1, 2, -DEADLINE)] + [I(-x.v), I(2 * x.v), I(-7), I(2), I(4), I(9), I(2**40), I(-2**200)]
        elif x.k == "B": new += [B(x.v[:-1]), B(x.v + b"\0"), h28(3), h28(OTHER), h28(17)]
        new += [C(0, x), C(1, x), L(x), C(0, x, x)]
        r += [put(d, p, n) for n in new]
    SHAPES[d.key] = r = uniq(r); return r
def two_wrong(d, n, seed):
    """n variants with two things wrong"""
    R = random.Random(seed); s = shapes(d); return [put_random(R, R.choice(s)) for _ in range(n)]
def put_random(R, d):
    p = R.choice(list(paths(d))); return put(d, p, R.choice(JUNK() + list(subterms(d))))
def replace(d, m):
    """every part of d found in m (by value) replaced"""
    n = m.get(d.key)
    if n is not None: return n
    if d.k in "IB": return d
    if d.k == "C": return D("C", (d.v[0], [replace(x, m) for x in d.v[1]]))
    if d.k == "L": return D("L", [replace(x, m) for x in d.v])
    return D("M", [(replace(a, m), replace(b, m)) for a, b in d.v])

# ---------- suites ----------
class Suite:
    def __init__(s, name, full, quick, total, make): s.name, s.total, s.make = name, total, make; s.full = min(full, total); s.quick = min(quick, s.full); s.step = next(p for p in (7368787, 15485863, 32452843, 1299709) if math.gcd(p, total) == 1)
    def case(s, i): return s.make(i * s.step % s.total)
def product(name, full, quick, dims, fn):
    dims = [list(d) for d in dims]; n = math.prod(map(len, dims))
    def make(i):
        a = []
        for d in dims: i, j = divmod(i, len(d)); a.append(d[j])
        return fn(*a)
    return Suite(name, full, quick, n, make)
def draws(name, full, quick, fn, seed): return Suite(name, full, quick, 1 << 30, lambda i: fn(random.Random(seed * 1_000_003 + i)))

def priced(cfg, spec, first=True):
    n = spec.get("lock", 100); pays = spec["pays"]; lo, hi = (DEADLINE + spec[k] if k in spec else None for k in ("lo", "hi"))
    act = ("award", addr(spec["win"])) if "win" in spec else ("refund",)
    outs = [out(w, a * ADA) for w, a in pays] + [out("poster", (n + 77 - sum(a for _, a in pays)) * ADA - 200_000)]
    return Tx(cfg, [Lock(5, n * ADA, cfg.datum(h28(1), DEADLINE), act)], [(ref(9 if first else 1), out("poster", 77 * ADA))], outs, lo=lo, hi=hi)
def priced_all(cfg, specs): return [priced(cfg, s, f) for s in specs for f in (True, False)]

def suites(cfg):
    good = cfg.datum(h28(1), DEADLINE); AW = lambda w: ("award", to_addr(w)); RE = ("refund",)
    coin = lambda first, who="poster": [(ref(9 if first else 1), out(who, 77 * ADA))]
    def one(act, outs, signers=(1,), lo=None, hi=None, first=True, datum=good, **k): return Tx(cfg, [Lock(5, k.pop("ada", A), datum, act, k.pop("toks", ()), k.pop("stake", NONE))], k.pop("others", None) if "others" in k else coin(first), outs, signers, lo, hi, **k)
    base = lambda w="builder": (lambda t: t.redeemer(t.locks[0], [(t.locks[0].ref, None), (ref(9), None)]))(one(AW(w), [out(w, A)]))
    r_award, r_refund = base(), (lambda t: t.redeemer(t.locks[0], [(t.locks[0].ref, None), (ref(9), None)]))(one(RE, []))
    slots = [p for p in paths(r_award) if get(r_award, p) == addr("builder")] or [()]     # where the winner sits in the redeemer
    PAY = [[], [out("builder", A)], [out("builder", A - 1)], [out("poster", A)], [out("builder", A - 1), out("builder", A)], [out("contract", A), out("poster", A), out("staked", A)], [out("builder*", A), out("poster*", A)], [out("builder", 3 * ADA), out("poster", A)]]
    LO = [None, DEADLINE - 1, DEADLINE, DEADLINE + 1]
    def misled(by_in, by_out, w=None):
        """an award whose redeemer points at another input or another output than its own"""
        def f(v, t): v.winner = w or v.winner; v.index = (v.index + by_in) % max(1, v.n_inputs); v.paid = (v.paid + by_out) % max(1, v.n_outputs); return cfg.award(v)
        return ("edit", f)
    S = []
    pr = priced_all(cfg, cfg.PRICED) + priced_all(cfg, cfg.REFUNDS); S.append(Suite("priced", len(pr), len(pr), len(pr), lambda i: pr[i]))

    # redeemers with something wrong, against everything else that decides an answer
    def bent(kind, j):
        def f(v, t):
            if kind == "piece": x = list(subterms(good)); w = [good, C(0, good), ref(5), C(1, ref(5)), C(1, ref(5), C(0, good)), t.locks[0].output(), C(0, ref(5), t.locks[0].output()), value(A), value(5 * ADA), *x, *[o for o in t.outs], L(*t.outs), rng(t.lo, t.hi)]; return put(r_award, slots[j % len(slots)], w[j // len(slots) % len(w)])
            if kind == "refund": v.winner = None
            s = shapes(cfg.award(v) if kind == "award" else cfg.refund(v)); return s[j % len(s)]
        return ("edit", f)
    REDS = [bent("award", j) for j in range(len(shapes(r_award)))] + [bent("refund", j) for j in range(len(shapes(r_refund)))] + [bent("piece", j) for j in range(20 * len(slots))]
    d4 = [good, good, C(0, h28(1)), put_tag(good, 1), extra(good, I(1)), cfg.datum(h28(2), DEADLINE)]
    S.append(product("redeemer", 70000, 2600, [REDS, PAY[:5] + [[out("builder", 77 * ADA)]], LO, [(1,), (2, 1), (2,), ()], d4, (True, False)], lambda r, o, lo, sg, d, f: one(r, o, sg, lo, None, f, d)))

    # datums with something wrong, against ordinary and odd redeemers
    DAT = uniq([*shapes(good), *two_wrong(good, 200, 5), *[addr(w) for w in ("builder", "poster", "contract", "staked")], *[cfg.datum(h, DEADLINE) for h in (h28(2), h28(OWN), key(1), C(1, h28(1)), B(b""))], *[cfg.datum(h28(1), t) for t in (0, 1, -1, -5, 2**70, -2**200)]]) + [None]
    few = [AW("builder"), RE, AW("poster"), AW("contract")] + [("edit", lambda v, t, q=q: put_tag(cfg.award(v), q)) for q in (1, 2)] + [("edit", lambda v, t: extra(cfg.award(v), I(0))), ("edit", lambda v, t: extra(cfg.refund(v), addr("builder"))), ("raw", C(0)), ("raw", C(1)), ("raw", C(2)), ("raw", I(1)), ("raw", h28(1)), ("raw", C(0, ref(5)))]
    S.append(product("datum", 40000, 1500, [DAT, few, PAY[:4], [None, 1, DEADLINE, DEADLINE + 1000], [(1,), (3,)], (True, False)], lambda d, r, o, lo, sg, f: one(r, o, sg, lo, None, f, d)))
    def self_named(d, w, slot, tag, o, sg, lo):
        x = d if d is not None else NONE; f = (x.v[1] if x.k == "C" else x.v if x.k == "L" else []) or [x]
        y = [x, f[0], C(0, x), f[-1], C(1, ref(5), C(0, x))][w]; r = put(r_award, slot, y); return one(("raw", put_tag(r, 1) if tag else r), o, sg, lo, None, True, d)
    S.append(product("datum named as winner", 30000, 1200, [DAT, range(5), slots, (0, 1), [[], [out("builder", 5 * ADA)], [out("builder", A - 1), out("poster", A)], [out("contract", 5 * ADA)], [out("builder", A)]], [(1,), (1, 2)], (DEADLINE + 1, None)], self_named))

    # any piece of the transaction in place of any part of the redeemer or the datum
    PC = []
    for o, (lo, hi), f in itertools.product([[], [out("thief", 5 * ADA)], [out("builder", A - 1), out("poster", A)], [out("builder", A)], [out("contract", 5 * ADA, (), C(2, good)), out("thief", A)], [out("other", 5 * ADA)]], [(DEADLINE - HOUR, DEADLINE), (DEADLINE + 1, None), (None, None)], (True, False)):
        t = one(("raw", I(0)), o, (1,), lo, hi, f); ps = uniq(subterms(t.runs()[0])); PC += [(o, lo, hi, f, x) for x in ps]
    where = [("r", p, e) for p in slots for e in (None, I(1), "same")] + [("r", p, None) for p in paths(r_award) if p not in slots] + [("f", p, None) for p in paths(r_refund)] + [("d", p, None) for p in paths(good)]
    def piece(c, w):
        o, lo, hi, f, x = c; k, p, e = w
        if k == "d": return one(AW("builder"), o, (1,), lo, hi, f, put(good, p, x))
        r = put(r_award if k == "r" else r_refund, p, x); return one(("raw", r if e is None else extra(r, x if e == "same" else e)), o, (1,), lo, hi, f)
    S.append(product("piece of the transaction", 30000, 2200, [PC, where], piece))

    # which inputs are spent, in which order, each told something different
    KIND = ["contract", "staked", "poster", "other", "builder*"]
    combos = [k for n in range(1, 5) for k in itertools.product(KIND, repeat=n) if 1 <= sum(x in ("contract", "staked") for x in k) <= 3]
    OUT2 = [[out("builder", A), out("thief", A)], [out("thief", A)], [out("builder", A)], [out("builder", 2 * A)], [out("builder", A), out("builder", A)], [], [out("builder", 2 * ADA)]]
    ACT = [AW("builder"), AW("thief"), RE, misled(1, 0), misled(-1, 0), misled(0, 1), ("raw", C(2)), ("edit", lambda v, t: extra(cfg.award(v), I(0)))]
    def spend(kinds, a, b, c, o, lo, d2, same):
        acts = iter((a, b, c)); ls = []; ot = []
        for i, k in enumerate(kinds):
            r = ref(5, i) if same else ref(i + 1)
            if k in ("contract", "staked"): ls.append(Lock(r, A if len(ls) != 1 or d2 != 2 else 2 * ADA, good if len(ls) != 1 or d2 != 1 else cfg.datum(h28(2), DEADLINE), next(acts), stake=STAKES["key"] if k == "staked" else NONE))
            else: ot.append((r, out(k, 2 * ADA if d2 == 2 else A, (), C(2, good) if k == "other" else UNIT0)))
        return Tx(cfg, ls, ot, o, (1, 2) if d2 == 1 else (1,), lo, None, script_reds=[C(1)] * 4)
    S.append(product("inputs", 50000, 2000, [combos, ACT, ACT, ACT[:3], OUT2, (DEADLINE + 1, None), (0, 1, 2), (0, 0, 1)], spend))

    # who signs, in every order
    sg = [p for n in range(4) for p in itertools.permutations((1, 2, 3), n)] + [(17,), (OTHER,), (1, 1), (0, 1)]
    S.append(product("signers", 6000, 300, [sg, [AW("builder"), AW("poster"), RE], LO, (True, False), [good, cfg.datum(h28(2), DEADLINE)], [coin(True), coin(False), []]], lambda s, a, lo, f, d, ot: one(a, [out("builder", A), out("poster", A)], s, lo, None, f, d, others=ot)))
    # refund bounds
    T = [None, 0, 1, -1, DEADLINE - HOUR, DEADLINE - 1, DEADLINE, DEADLINE + 1, DEADLINE + 1000, DEADLINE + 5 * HOUR, 2**64, 2**70]
    S.append(product("times", 8000, 500, [T, [None, DEADLINE - 1, DEADLINE, DEADLINE + 1, DEADLINE + 9 * HOUR, 2**70], [RE, AW("builder"), AW("thief")], [DEADLINE, DEADLINE, 0, -5, 2**70, -2**200], [[out("poster", A)], [], [out("builder", A)]], [(1,), (3,)], (True, False)],
        lambda lo, hi, a, d, o, s, f: one(a, o, s, lo, hi, f, cfg.datum(h28(1), d))))

    # key and script credentials with the same bytes, and every kind of staking half
    def cred(tag, h, st, paid, amt, s, a2, f):
        c = (key, scr)[tag](h); w = C(0, c, STAKES[st]); to = [w, C(0, c, NONE), C(0, (scr, key)[tag](h), STAKES[st]), C(0, c, STAKES["key"]), None][paid]
        return one(("award", w), ([] if to is None else [out(to, amt)]) + [out("poster", 3 * ADA)] * a2, s, None, None, f)
    S.append(product("credentials", 8000, 900, [(1, 0), (1, 2, 3, OWN, OTHER), STAKES, range(5), (A, A - 1), [(1,), (2,), (), (1, 2)], (0, 1), (True, False)], cred))
    # tokens in the lock and in the payouts
    TK = [(), ((P1, b"t", 5),), ((P1, b"", 1),), ((P1, b"t", 5), (P2, b"u", 2**62)), ((P1, b"t", 6),), ((P1, b"t", 4),), ((bytes([OWN]) * 28, b"", 5),), ((b"\0" * 28, b"", 1), (b"\0" * 28, b"\0", 1))]
    S.append(product("tokens", 20000, 900, [TK, TK, TK[:4], (A, A - 1, A + 1, 1, 2**62), (A - 1, A, None), [AW("builder"), RE, AW("poster")], (True, False), (0, 0, 1)],
        lambda lt, ot, o2, a, b, act, f, two: Tx(cfg, [Lock(5, A, good, act, lt)] + ([Lock(9 if f else 1, A, good, act, ot)] if two else []), [] if two else coin(f), [out("builder", a, ot), out("poster", A, lt)] + ([out("builder", b, o2)] if b else []), (1,), DEADLINE + 1)))
    big = tuple((bytes([p]) * 28, bytes([a, b]), 2**63 - 1) for p in (1, OWN, 255) for a in range(4) for b in range(3))
    S.append(product("amounts", 6000, 300, [(1, ADA, 2**31, 2**53, 45 * 10**15), (-1, 0, 1, "half", "double", "split"), ((), TOK, big), ("same", (), TOK, big), (0, 1, 2), (True, False)], lambda la, d, lt, pt, at, f: one(AW("builder"),
        (lambda o: o[at % len(o):] + o[:at % len(o)])([out("builder", max(x, 1), lt if pt == "same" else pt) for x in ([la // 2, la - la // 2] if d == "split" else [la // 2] if d == "half" else [2 * la] if d == "double" else [la + d])] + [out("builder", max(la - 1, 1), big), out("poster", la)]), (1,), None, None, f, ada=la, toks=lt)))
    # outputs: how many, in which order, carrying datums and scripts
    OUTS = [out("builder", A), out("builder*", A), out("poster", A), out("contract", A, (), C(2, good)), out("thief", 2 * ADA), out("builder", A, (), C(2, good)), out("builder", A, (), HASHED), out("builder", A, (), UNIT0, C(0, h28(7))), out("builder", A - 1)]
    S.append(product("outputs", 14000, 700, [[None] + OUTS, [None] + OUTS, [None] + OUTS, [AW("builder"), AW("builder*"), RE, AW("contract")], (None, DEADLINE + 1), (True, False)], lambda a, b, c, r, lo, f: one(r, [x for x in (a, b, c) if x is not None], (1,), lo, None, f)))

    # the contract used for something other than a spend, alone and next to a spend
    cr = scr(OWN); OTHERUSE = [(C(0, h28(OWN)), C(0, h28(OWN))), (C(2, cr), C(2, cr))] + [(C(3, I(0), c), C(3, I(0), c)) for c in (C(0, cr, NONE), C(1, cr, NONE), C(2, cr, C(0, h28(1))), C(3, cr, C(0, h28(1)), I(2 * ADA)), C(9, cr, C(0, h28(1))))] + [(C(4, C(1, cr)),) * 2, (C(4, C(0, cr)),) * 2, (C(5, I(0), C(0, I(1), cr, C(0, NONE, M(), C(0, h28(OWN))))),) * 2, (C(5, I(0), C(0, I(1), cr, C(6))),) * 2]
    USE = [r_award, r_refund, base("poster"), C(0, ref(5)), good, I(0), I(1), C(0, good), C(0), C(1), C(2)]
    def use(p, r, o, lo, alone, s, a):
        extra_ = dict(mint=((h28(OWN), M((B(b"aa"), I(1)))),) if p[1].v[0] == 0 else (), wd=((cr, I(0)),) if p[1].v[0] == 2 else ())
        if alone: t = Tx(cfg, [], coin(True), o, s, lo, None, tail=((p[0], r),), only=[(p[1], r)], **extra_); t.legal = True; return t
        return one(a, o, s, lo, also=[(p[0], p[1], r)], **extra_)
    S.append(product("not a spend", 5000, 300, [OTHERUSE, USE, PAY[:4], (None, DEADLINE + 1), (1, 0), [(1,), ()], [AW("builder"), RE]], use))

    # random transactions: near misses, wild ones, and ones dressed with everything else a ledger puts in a transaction
    WIN = ["builder", "builder", "builder*", "thief", "contract", "other", "staked"]
    def fields(R, t):
        if R.random() < .4: t.look = [C(0, ref(R.randint(61, 99), R.randint(0, 2)), out(R.choice(["poster", "builder", "contract", "staked", "other"]), R.choice([5, 100, 7000]) * ADA, (), C(2, good))) for _ in range(R.randint(1, 2))]
        if R.random() < .7: t.fee = R.choice([155_381, 1, ADA, A, 7000 * ADA, R.randint(155_000, 900_000)])
        if R.random() < .3: p = R.choice([0x21, 0xab]); t.mint = ((h28(p), M((B(b"tok"), I(R.choice([1, -1, 5]))))),); t.tail = [*t.tail, (C(0, h28(p)), I(0))]
        if R.random() < .2: k = R.randint(0, 1); c = C(R.randint(0, 1), C(k, h28(R.choice([1, 2, OTHER]))), NONE); t.certs = (c,); t.tail = [*t.tail, (C(3, I(0), c), I(0))] if k else t.tail
        if R.random() < .2: k = R.randint(0, 1); c = C(k, h28(R.choice([1, 2, OTHER]))); t.wd = ((c, I(R.choice([0, A]))),); t.tail = [*t.tail, (C(2, c), I(0))] if k else t.tail
        if R.random() < .3: t.txid = B(bytes([R.randrange(256)]) * 32)
        if R.random() < .1: t.treasury = C(0, I(A))
        if R.random() < .1: t.gift = C(0, I(5 * ADA))
        if R.random() < .15: t.outs = [C(0, o.v[1][0], o.v[1][1], R.choice([UNIT0, HASHED, C(2, good)]), R.choice([NONE, C(0, h28(7))])) for o in t.outs]
        return t
    def rshape(R, which):
        def f(v, t):
            if which: v.winner = None
            s = shapes(cfg.refund(v) if which else cfg.award(v)); x = R2.choice(s); return put_random(R2, x) if deep else x
        R2 = random.Random(R.randrange(1 << 30)); st = R2.getstate(); deep = R.random() < .2
        def g(v, t): R2.setstate(st); return f(v, t)      # the same answer every time the transaction is built
        return ("edit", g)
    def near(R):
        """a good award or refund with at most a few things changed"""
        kind = R.random() < .66; win = addr(R.choice(WIN)); toks = TOK if R.random() < .25 else (); ada = R.choice([A, A, A, 7000 * ADA, 2 * ADA]); ids = R.sample(range(1, 60), 10)
        l = Lock(ref(ids.pop(), R.randint(0, 1)), ada, good, ("award", win) if kind else RE, toks); locks = [l]; outs = [out(win, ada, toks)] if kind else [out("poster", ada, toks)]
        others = [(ref(ids.pop(), R.randint(0, 2)), out(R.choice(["poster", "poster", "poster*", "builder", "thief"]), R.choice([77 * ADA, A, 3 * ADA]), R.choice([(), (), TOK]))) for _ in range(R.choice([0, 1, 1, 1, 2, 3]))]
        if R.random() < .7: outs.append(out("poster", 70 * ADA))
        signers = [1] if R.random() < .7 else R.choice([[1, 2], [1, 3], [0, 1], [1, 2, 3]]); lo = R.choice([None, DEADLINE - HOUR]) if kind else R.choice([DEADLINE + 1, DEADLINE + 1000]); hi = R.choice([None, DEADLINE + 5 * HOUR]); t = Tx(cfg, locks, others, outs, signers, lo, hi)
        for _ in range(R.choice([0, 1, 1, 1, 2, 3])):
            m = R.randrange(26); swap = lambda o, f: C(0, *f(*o.v[1]))
            if m == 0: t.signers = R.choice([[2], [], [2, 3], [3], [17]])
            elif m == 1: t.outs[0:1] = [out(win if kind else "poster", l.ada - 1, l.toks)]
            elif m == 2: t.outs = t.outs[1:]
            elif m == 3: t.lo = R.choice([None, DEADLINE, DEADLINE - 1, DEADLINE + 1, 0])
            elif m == 4: w = addr(R.choice(["poster", "poster*"])); l.act = ("award", w); t.outs = [out(w, l.ada, l.toks), *t.outs]
            elif m in (5, 6): t.locks.append(Lock(ref(ids.pop(), R.randint(0, 1)) if ids else ref(60), R.choice([2 * ADA, A, ada]), R.choice([good, good, cfg.datum(h28(2), DEADLINE)]), R.choice([l.act, RE, AW("thief"), rshape(R, 0)]), stake=R.choice([NONE, NONE, *STAKES.values()])))
            elif m in (7, 8): l.act = rshape(R, not kind if R.random() < .7 else kind)
            elif m == 9: s = shapes(good); l.datum = R.choice([*[R.choice(s) for _ in range(3)], None])
            elif m == 10: t.outs = [out(o.v[1][0], A, R.choice([(), TOK, ((P1, b"tok", 4),), ((P1, b"tok", 6),)])) for o in t.outs]
            elif m == 11: t.outs = [C(0, C(0, o.v[1][0].v[1][0], R.choice(list(STAKES.values()))), *o.v[1][1:]) for o in t.outs]
            elif m == 12: l.stake = R.choice(list(STAKES.values()))
            elif m == 13: l.ada = R.choice([A + 1, A - 1, 2 * ADA, 7000 * ADA])
            elif m == 14: o = out(win, l.ada // 2, l.toks); t.outs[0:1] = [o, o]
            elif m == 15: t.others.append((ref(ids.pop() if ids else 61, R.randint(0, 1)), out("other", R.choice([A, 2 * ADA]), (), R.choice([UNIT0, C(2, good), HASHED])))); t.script_reds = [R.choice([I(0), C(0), C(1), AW("builder")[1]])] * 4
            elif m == 16: R.shuffle(t.outs)
            elif m == 17: l.toks = R.choice([(), TOK, ((P1, b"tok", 5), (P2, b"u", 1))])
            elif m == 18: l.carry = "hash"
            elif m == 19: c = R.choice([scr(1), scr(2), key(OWN), key(OTHER)]); w = C(0, c, R.choice([NONE, STAKES["key"]])); l.act = ("award", w); t.outs[0:1] = [out(w, l.ada, l.toks)]
            elif m == 20: t.outs[0:1] = [out(win, l.ada + 1, l.toks)]
            elif m == 21: t.outs.insert(R.randint(0, len(t.outs)), out(R.choice(["thief", "poster", win]), R.choice([3 * ADA, 50 * ADA, A])))
            elif m == 22: l.act = ("award", R.choice([out(win, ada), l.output(), C(0, good), good, l.ref, value(ada), rng(t.lo, t.hi), I(0), h28(1), L(), *t.outs[:1]]))
            elif m == 23: t.others = []
            elif m == 24 and t.others:      # points at another input, and pays what that one holds
                l.act = misled(R.choice([1, -1, 2]), 0, win); o = R.choice(t.others)[1]; t.outs[0:1] = [C(0, win, o.v[1][1], UNIT0, NONE)]
            elif m == 25: l.act = misled(0, R.choice([1, -1]), win); t.outs.insert(0, out(R.choice(["thief", "poster"]), l.ada, l.toks))
        return fields(R, t) if R.random() < .3 else t
    def wild(R):
        """nearly everything drawn at random"""
        who = ["poster", "poster*", "builder", "builder*", "thief", "thief*", "contract", "staked", "other"]; ids = R.sample(range(1, 60), 9); win = addr(R.choice(who)); s = shapes(good)
        dt = lambda: R.choice([good, good, good, good, cfg.datum(h28(2), DEADLINE), None, R.choice(s), R.choice(s)]); amt = lambda: R.choice([A, A, A, A - 1, A + 1, A // 2, 2 * A, 2 * ADA]); tok = lambda: R.choice([(), (), (), ((P1, b"tok", R.randint(1, 9)),)])
        red = lambda: ("award", win) if (x := R.random()) < .55 else RE if x < .85 else rshape(R, R.random() < .3)
        one_ = red(); locks = [Lock(ref(ids.pop(), R.randint(0, 2)), amt(), dt(), one_ if R.random() < .7 else red(), tok(), R.choice([NONE, NONE, NONE, STAKES["key"]]), R.choice(["inline"] * 5 + ["hash"])) for _ in range(R.choices([1, 2, 3], [72, 22, 6])[0])]
        others = [(ref(ids.pop(), R.randint(0, 2)), out(R.choice(["poster", "poster*", "builder", "thief", "other"]), amt(), tok(), C(2, good) if R.random() < .3 else UNIT0)) for _ in range(R.choice([0, 1, 1, 2, 3]))]
        outs = [out(R.choice([win, win, R.choice(who)]), amt(), tok()) for _ in range(R.choice([0, 1, 1, 2, 3, 4]))]
        t = Tx(cfg, locks, others, outs, R.choice([[1], [1], [1], [2], [], [2, 3], [2, 1], [1, 2, 3]]), R.choice([None, DEADLINE, DEADLINE + 1, DEADLINE + 1000, DEADLINE + HOUR, DEADLINE - 1, 0]), R.choice([None, None, DEADLINE + 2 * HOUR]), script_reds=[R.choice([I(0), C(1), C(0, win)])] * 4)
        return fields(R, t) if R.random() < .4 else t
    def crossed(R):
        """credentials swapped for ones of the other kind, throughout the transaction"""
        t = near(R) if R.random() < .8 else wild(R); m = {}
        if R.random() < .7: m[R.choice([key(2), key(2), key(3), scr(OTHER)]).key] = R.choice([scr(1), scr(1), scr(2)])
        if R.random() < .5: m[R.choice([scr(OTHER), scr(OTHER), key(3), key(2)]).key] = R.choice([key(OWN), key(OWN), key(OTHER)])
        if any(o.v[1][0].v[1][0].key in m for _, o in t.others): t.legal = False      # such an input could never be spent
        t.edit = lambda c: replace(c, m); return t
    S += [draws("near misses", 45000, 1800, near, 1), draws("wild", 25000, 700, wild, 2), draws("dressed", 20000, 500, lambda R: fields(R, near(R) if R.random() < .6 else wild(R)), 3), draws("crossed credentials", 15000, 600, crossed, 4)]

    # parts of an output slipped into the redeemer after (or around) the winner, with payments that carry those same parts
    hsh = B(b"\x07" * 32); PD = [UNIT0, C(1, hsh), C(2, hsh), C(2, good), C(2, addr("builder")), C(2, I(0))]; PS = [NONE, C(0, h28(9))]
    PW = [addr("builder"), addr("builder*"), addr("poster"), addr("other"), addr("contract"), C(0, scr(1), NONE), C(0, key(2), STAKES["script"])]
    def slipped(w, d, sc, how, tag, lo, amt, at, twice):
        o = out(w, amt, (), d, sc); inner = d.v[1][0] if d.v[1] else d; v = o.v[1][1]
        xs = [(), (inner,), (d,), (sc,), (d, sc), (v,), (v, d), (v, d, sc), (inner, sc), (h28(1),), (L(d, sc),), (L(),), (NONE,), (UNIT0,), (w,), (o,), (C(0, inner),), (I(0),), (B(b""),)][how]
        r = [C(tag, w, *xs), C(tag, *xs, w), C(tag, C(w.v[0], *w.v[1], *xs)), C(tag, o, *xs)][at]
        return one(("raw", r), [o, out("builder", A)] if twice else [o], (1,), lo)
    S.append(product("output parts in the redeemer", 45000, 1900, [PW, PD, PS, range(19), (0, 0, 1, 2), (None, DEADLINE + 1), (A, A, 5 * ADA), (0, 0, 0, 1, 2, 3), (False, True)], slipped))

    # the lock's own output stores a script (anyone who funds a lock can add one), and the payment does or doesn't repeat it
    LS = [C(0, h28(9)), C(0, h28(OWN)), C(0, h28(1)), C(0, B(b"\x07" * 28))]
    def stored(ls, ps, w, d, carry, act, lo, toks, stake, twice, first):
        w = addr(w); ps = {"none": NONE, "same": ls, "other": C(0, h28(8))}[ps]; dt = {"none": UNIT0, "hash": HASHED, "same": C(2, good)}[d]
        o = out(w, A, toks, dt, ps); a = {"award": ("award", w), "refund": RE, "script inside": ("raw", C(0, w, ls)), "datum and script inside": ("raw", C(0, w, dt, ls))}[act]
        return Tx(cfg, [Lock(5, A, good, a, toks, stake, carry, ls)], coin(first), [o, out(w, A, toks)] if twice else [o], (1,), lo, None)
    S.append(product("a script stored on the lock", 12000, 1200, [LS, ("none", "same", "other"), ("builder", "builder*", "poster", "contract"), ("none", "hash", "same"), ("inline", "inline", "hash"), ("award", "award", "refund", "script inside", "datum and script inside"), (None, DEADLINE + 1), ((), TOK), (NONE, STAKES["key"]), (False, True), (True, False)], stored))

    # transactions the chain can't make. A difference here is reported apart from the rest.
    look = [(ref(1), out(C(0, key(OWN), NONE), A)), (ref(9), out(C(0, key(OWN), STAKES["key"]), A)), (ref(1), out(C(0, scr(1), NONE), A))]
    FAKE = [dict(hide=h) for h in ("inputs", "own", "redeemers", "datum", "order")] + [dict(others=[x], legal=False) for x in look] + [dict(only=[(p, None)]) for p in (C(1, ref(61), C(0, good)), C(0, ref(5)), C(2, ref(5)), C(1, ref(5), good), C(1, ref(5)))] + [dict(lo=Inf(2), legal=False), dict(lo=Inf(2), hi=Inf(0), legal=False), dict(signers=(OWN,), legal=False), dict(signers=(1, OWN), legal=False)]
    def fake(k, a, o, lo, f):
        k = dict(k); t = one(a, o, k.pop("signers", (1,)), k.pop("lo", lo), k.pop("hi", None), f, **({} if "others" not in k else {"others": k.pop("others")}), **{x: y for x, y in k.items() if x != "only"})
        if "only" in k: t.only = [(p, t.redeemer(t.locks[0], [(t.locks[0].ref, None)])) for p, _ in k["only"]]; t.legal = False
        return t
    S.append(product("impossible", 1400, 300, [FAKE, [AW("builder"), RE, AW("contract"), AW("poster"), ("raw", C(2))], PAY[:4], (None, DEADLINE + 1), (True, False)], fake))
    return S
def put_tag(d, t): return C(t, *d.v[1]) if d.k == "C" else C(t, d)
def extra(d, x): return C(d.v[0], *d.v[1], x) if d.k == "C" else L(*d.v, x) if d.k == "L" else C(0, d, x)
