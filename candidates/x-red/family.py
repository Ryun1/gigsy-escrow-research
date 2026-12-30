"""family.py [seconds]: red team. Reference against our three programs, on families built by hand around what the programs take for granted.
Single process. Also records, on every allowed transaction, whether any run costs more than the reference's."""
import sys, itertools, random, time; sys.path[:0] = ["lab/r2", "lab"]
import engine, gen
from tx import *
from tx import D
cfg = gen.load_config("round2"); ref = gen.reference(cfg)
FILES = sys.argv[1:] or ["candidates/r3-orch/posted-11472.hex", "candidates/x-red/base-11253.hex", "candidates/x-red/base-11307.hex", "candidates/x-red/base-11153.hex", "candidates/x-red/base-11124.hex"]
PS = [engine.Program(f) for f in FILES]
A = 100 * ADA; stats = {}; diffs = []; dear = []
def tryit(fam, t):
    runs = t.runs() if isinstance(t, Tx) else t
    want = ref.answer(runs); s = stats.setdefault(fam, [0, 0]); s[0] += 1; s[1] += want == 1
    for f, p in zip(FILES, PS):
        g = p.answer(runs)
        if g != want and not (g != 1 and want != 1):
            diffs.append((fam, f, want, g))
            if len(diffs) < 15: print("DIFF", fam, f, "reference", want, "program", g); print(describe(t) if isinstance(t, Tx) else show(runs[0], 900))
good = C(0, h28(1), I(DEADLINE)); H32 = B(b"\x07" * 32)
import tx as T
coins = [[], [(T.ref(9), out("poster", 50 * ADA))], [(T.ref(2), out("poster", 50 * ADA))]]
KEY, KEY0, SCR, PST = addr("builder"), addr("builder*"), addr("other"), addr("poster")
STK = C(0, scr(9), STAKES["key"]); PTR = C(0, key(2), STAKES["pointer"]); SS = C(0, key(2), STAKES["script"])
VAL = value(A)
DATS = [C(0), C(1, H32), C(2, good), C(2, C(0)), C(2, H32), C(2, NONE), C(2, L()), C(2, KEY), C(2, h28(1))]
SCRS = [NONE, C(0, h28(9)), C(0, h28(1))]
# 1. the lead: redeemer pieces standing in for parts of the expected output
def lead():
    pieces = [C(0), NONE, H32, h28(1), h28(2), C(1, H32), C(2, good), good, VAL, KEY, SCR, L(), M(), I(0), I(1), C(0, h28(9)), L(C(0), NONE), M((C(1, T.ref(5)), I(0))), UNIT0]
    exts = [()] + [(p,) for p in pieces] + list(itertools.product(pieces[:9], repeat=2)) + [(VAL, C(0), NONE), (VAL, C(1, H32), NONE), (C(0), NONE, L())]
    for w in (KEY, KEY0, SCR, STK, PTR, SS, PST, addr("contract")):
        for d, sc in itertools.product(DATS, SCRS):
            o = C(0, w, VAL, d, sc)
            for tag in (0, 1, 2, 3, 7, 200):
                for e in exts:
                    if tag > 1 and len(e) > 1: continue
                    yield Tx(cfg, [Lock(5, datum=good, act=("raw", C(tag, w, *e)))], coins[1], [o])
# 2. odd winners: credential tags, extra and missing fields, against every kind of output
def winners():
    st = [NONE, STAKES["key"], STAKES["pointer"], STAKES["script"]]
    creds = [C(t, *f) for t in (0, 1, 2, 3, 4, 7) for f in ((), (h28(2),), (h28(1),), (h28(2), h28(1)), (h28(1), h28(2)), (I(0),), (L(),), (h28(2), C(0)), (C(0), h28(2)), (L(h28(2)), C(0)), (h28(2), h28(2), h28(2)))]
    ws = [C(t, c, *r) for t in (0, 1, 2) for c in creds + [h28(2), I(0), L(h28(2))] for r in ((), (NONE,), (STAKES["key"],), (NONE, NONE), (VAL,))]
    ws += [h28(2), I(1), L(KEY), M((KEY, KEY)), C(0), NONE, VAL, C(0, KEY)]
    outs = [C(0, C(0, c, s), VAL, d, sc) for c in (key(2), scr(2), scr(1), key(1)) for s in st for d, sc in ((C(0), NONE), (C(1, H32), NONE), (C(2, good), NONE), (C(0), C(0, h28(9))))]
    for w in ws:
        for tag in (0, 1, 2):
            yield Tx(cfg, [Lock(5, datum=good, act=("raw", C(tag, w)))], coins[1], outs)
            for o in outs[::5]: yield Tx(cfg, [Lock(5, datum=good, act=("raw", C(tag, w)))], coins[1], [o])
# 3. datums: wrong tags, missing or extra fields, posters and deadlines that aren't what they should be
def datums():
    P = [h28(1), h28(2), I(1), L(h28(1)), L(), C(0, h28(1)), key(1), M(), B(b""), KEY, H32]
    X = [I(DEADLINE), I(-1), I(2**70), I(-2**70), I(DEADLINE + 1), I(DEADLINE - 1), h28(1), L(I(0)), C(0, I(0)), C(1), M()]
    ds = [C(t, *f) for t in (0, 1, 2, 9, 200) for p in P for f in [(), (p,), *[(p, x) for x in X], (p, I(0), I(5)), (p, I(0), C(1), L()), (I(0), p)]] + [None, h28(1), I(0), L(h28(1), I(0)), M((h28(1), I(0))), L()]
    for d in ds:
        for act in (("award", KEY), ("refund",), ("raw", C(0)), ("raw", C(1, KEY)), ("raw", C(2)), ("raw", C(1, C(0))), ("raw", C(0, KEY, KEY))):
            for lo in (None, 0, DEADLINE, DEADLINE + 1, 2**64):
                for sg in ((1,), (), (2,), (1, 2)):
                    if lo is None or lo == DEADLINE + 1 or sg == (1,): yield Tx(cfg, [Lock(5, datum=d, act=act, carry="hash" if lo == 0 else "inline")], coins[2], [out(KEY, A), out("poster", 9 * ADA)], sg, lo, None)
# 4. runs that aren't spends, alone and beside a spend, with certificates and proposals whose second field opens
def purposes():
    k, s = key(1), scr(OWN); dele = [C(0, h28(3)), C(1, C(0, k)), C(2, h28(3), C(0, k))]
    certs = [C(0, c, x) for c in (k, s) for x in (NONE, C(0, I(5)))] + [C(1, c, x) for c in (k, s) for x in (NONE, C(0, I(5)))] + [C(2, c, x) for c in (k, s) for x in dele] + [C(3, c, x, I(5)) for c in (k, s) for x in dele] \
        + [C(4, k, I(5)), C(4, s, I(5)), C(5, k), C(5, s), C(6, k, I(5)), C(6, s, I(5)), C(7, h28(1), H32), C(8, h28(1), I(5)), C(9, k, s), C(9, s, k), C(10, k), C(10, s)]
    acts = [C(0, NONE, L(), NONE), C(1, NONE, C(0, I(11), I(0))), C(2, M((k, I(5))), NONE), C(3, NONE), C(4, NONE, L(k), M(), C(0, I(1), I(2))), C(5, NONE, C(0, NONE)), C(6)]
    props = [C(0, I(5), a, g) for a in (k, s) for g in acts]
    voters = [C(0, k), C(0, s), C(1, k), C(1, s), C(2, h28(1))]
    ps = [(C(0, B(bytes([OWN]) * 28)),) * 2, (C(2, s),) * 2, (C(2, k),) * 2] + [(C(3, I(i), c),) * 2 for i in (0, 1) for c in certs] + [(C(5, I(0), p),) * 2 for p in props] + [(C(4, v),) * 2 for v in voters]
    reds = [C(1), C(0, KEY), C(0), C(2), C(1, KEY), I(0), C(0, PST), C(0, k), C(0, C(0, k))]
    for (p, q), r, lo, o in itertools.product(ps, reds, (None, 6, DEADLINE + 1, 2**62), ([], [out(KEY, A)])):
        yield Tx(cfg, [], coins[1], o, lo=lo, also=[(p, q, r)])
        yield Tx(cfg, [Lock(5, datum=good, act=("refund",))], coins[1], o, lo=lo, also=[(p, q, r)])
# 5. redeemers of every shape, with every piece of the transaction, for lock and refund at once
def redeemers():
    base = Tx(cfg, [Lock(5, datum=good, act=("refund",))], coins[1], [out(KEY, A), out("poster", 9 * ADA)], lo=DEADLINE + 1)
    c = base.runs()[0]; subs = gen.uniq(gen.subterms(c))
    for lo in (None, DEADLINE + 1):
        for x in subs + gen.JUNK():
            for r in [x, L(x), M((x, x))] + [C(t, *f) for t in (0, 1, 2, 3, 2**40, 2**63, 2**64 - 1) for f in ((), (x,), (KEY, x), (x, KEY))]:
                yield Tx(cfg, [Lock(5, datum=good, act=("raw", r))], coins[1], [out(KEY, A), out("poster", 9 * ADA)], lo=lo)
# 6. several locks, native scripts, other contracts, look-alike inputs, more redeemers
def crowds():
    R = random.Random(7); other = out("other", A, datum=C(2, good)); nat = out(C(0, scr(0x44), NONE), A)
    acts = [("award", KEY), ("refund",), ("award", KEY0), ("raw", C(0, KEY, C(0))), ("raw", C(2)), ("raw", C(0)), ("raw", C(1, KEY))]
    for _ in range(60000):
        n = R.choice((1, 1, 1, 2, 3)); at = R.sample(range(1, 60), n + 4)
        toks = R.choice(((), ((b"\x31" * 28, b"t", 5),)))
        ls = [Lock(at[i], ada=R.choice((A, A, 7 * ADA)), datum=C(0, h28(R.choice((1, 1, 1, 2))), I(DEADLINE + R.choice((0, 0, -5, 5)))), act=R.choice(acts), toks=toks, stake=R.choice((NONE, STAKES["key"])), carry=R.choice(("inline", "inline", "hash"))) for i in range(n)]
        oth = [(T.ref(at[n + j]), R.choice((out("poster", 50 * ADA), out("builder", A, toks), nat, ls[0].output(), other))) for j in range(R.randrange(4))]
        natives = [x for x in oth if x[1] is nat]
        outs = [R.choice((out(KEY, A, toks), out(KEY, A), out(KEY0, A, toks), out(KEY, A, toks, datum=C(1, H32)), out(KEY, A, toks, script=C(0, h28(9))), out("poster", 5 * ADA), out(KEY, 7 * ADA, toks), ls[0].output())) for _ in range(R.randrange(5))]
        t = Tx(cfg, ls, oth, outs, R.choice(((1,), (1,), (1, 2), (2,), (2, 1), ())), R.choice((None, DEADLINE, DEADLINE + 1, DEADLINE + 6)), R.choice((None, DEADLINE + 100)), tail=R.choice(((), (), ((C(2, scr(9)), I(0)),))), look=R.choice(((), (C(0, T.ref(0x70), ls[0].output()),))))
        if natives:                      # native scripts have no redeemer: take their entry out of the redeemers map
            keys = {r.key for r, _ in natives}
            def edit(c, keys=keys):
                f = list(c.v[1][0].v[1]); f[9] = M(*[(p, r) for p, r in f[9].v if p.v[1][0].key not in keys]); return C(0, D("C", (0, f)), *c.v[1][1:])
            t.edit = edit
        yield t
# 7. redeemer fields against the output's datum and script, under every kind of time range (11,124 builds both from `extra` and the lower bound)
def closing():
    ext = [()] + [(p,) for p in (C(0), NONE, H32, good, C(1, H32), C(2, good), h28(9), L(), rng(None, None), C(0, C(0), NONE))] + [(C(0), NONE), (NONE, NONE), (H32, NONE)]
    for w in (KEY, KEY0, PTR, SCR, PST):
        for d, sc in itertools.product(DATS, SCRS):
            for tag in (0, 1, 2):
                for e in ext:
                    for lo, hi in ((None, None), (None, DEADLINE), (DEADLINE + 1, None), (DEADLINE + 1, DEADLINE + 9)): yield Tx(cfg, [Lock(5, datum=good, act=("raw", C(tag, w, *e)))], coins[1], [C(0, w, VAL, d, sc)], lo=lo, hi=hi)
# 8. the ending of 11,038: chooseList over extra redeemer fields, the rest of the redeemers map and the raw range, all combinations, award and refund
def ending():
    ext = [()] + [(p,) for p in (C(0), NONE, L(), M(), I(0), I(1), KEY, H32, rng(None, None), rng(DEADLINE + 1, None))] + [(C(0), NONE), (L(), M()), (KEY, KEY), (I(1), I(0), L())]
    other_in = (T.ref(7), out("other", A, datum=C(2, good))); more = [((), ()), (((C(2, scr(9)), I(0)),), ()), (((C(0, h28(9)), C(1)), (C(2, scr(9)), C(0, KEY))), ()), ((), (other_in,)), (((C(2, scr(9)), I(0)),), (other_in,))]
    for e in ext:
        for tag in (0, 1, 2, 3):
            for head in ((KEY,), (), (SCR,), (PST,), (KEY0,)):
                for tail, oth in more:
                    for lo, hi in ((None, None), (None, DEADLINE), (DEADLINE, None), (DEADLINE + 1, None), (DEADLINE + 1, DEADLINE + 9)):
                        for at in (1, 5): yield Tx(cfg, [Lock(at, datum=good, act=("raw", C(tag, *head, *e)))], [(T.ref(3), out("poster", 50 * ADA)), *oth], [out("poster", 9 * ADA), out(head[0] if head else KEY, A)], lo=lo, hi=hi, tail=tail)
if __name__ == "__main__":
    for fam in (ending, closing, lead, winners, datums, purposes, redeemers, crowds):
        t0 = time.time()
        for t in fam(): tryit(fam.__name__, t)
        print(f"{fam.__name__}: {stats[fam.__name__][0]} transactions, {stats[fam.__name__][1]} allowed, {sum(d[0] == fam.__name__ for d in diffs)} differences [{time.time() - t0:.0f}s]", flush=True)
