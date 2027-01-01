"""attack.py [FILE.src]: the escrow against the organiser's contract, on contexts built directly as Data.
Every context goes to lab/r2/engine.py AND to the judge's own machine (sc.mjs); a rule oracle written from the text of ours.ak checks both.
--only=FAMILY,FAMILY for some of them. mutants.py: which one-node changes of the target the same contexts catch. budget.py: costs. nice -n 10, one process."""
import sys, random, itertools, json, subprocess, time, collections
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine, tohex, uplc
from engine import D, cbor, MEM
TMP = Path("/private/tmp/claude-501/s/478238474800/scratchpad/red-10205"); TMP.mkdir(exist_ok=True)
TARGET = H / "f.src"; REF = R / "candidates/c3/escrow/ours.hex"
C = lambda t, *f: D("C", (t, list(f))); I = lambda n: D("I", n); B = lambda b: D("B", b); L = lambda *x: D("L", list(x)); M = lambda *p: D("M", list(p))
import os; SEED = int(os.environ.get("SEED", "20261231")); rnd = random.Random(SEED)
h = lambda n: bytes([n]) * 28
P, Q, X, S, OWN = h(0x55), h(0x77), h(0x33), h(0x99), h(0xAA)      # poster, winner, another key, another script, this script
NONE = C(1); some = lambda x: C(0, x); T = 1_800_000_000_000
key = lambda k: C(0, B(k)); scr = lambda k: C(1, B(k))
stakes = [NONE, some(C(0, key(h(0x11)))), some(C(0, scr(S))), some(C(1, I(5), I(1), I(0))), some(C(0, key(P))), some(C(0, scr(OWN)))]
addr = lambda cred, st=NONE: C(0, cred, st)
val = lambda ada, *toks: M((B(b""), M((B(b""), I(ada)))), *[(B(p), M(*[(B(n), I(a)) for n, a in ns])) for p, ns in toks])
ref = lambda n, i=0: C(0, B(bytes([n]) * 32), I(i))
out = lambda a, v, d=C(0), s=NONE: C(0, a, v, d, s)
inp = lambda r, o: C(0, r, o)
datum = lambda k=P, t=T: C(0, B(k), I(t))
lo = lambda t: C(0, C(0), C(1)) if t is None else C(0, C(1, I(t)), C(1))
hi = lambda t: C(0, C(2), C(1)) if t is None else C(0, C(1, I(t)), C(0))
rng = lambda a=None, b=None: C(0, lo(a), hi(b))
V0 = val(100_000_000); VT = val(100_000_000, (h(0x21), [(b"tok", 5)]), (h(0x22), [(b"", 1), (b"a", 2)]))
RAW = {}
def ctx(red, ins=None, own=ref(9), dat=datum(), outs=(), signers=(P,), r=rng(T + 1), others=(), value=V0, info=None, refs=(), mint=M(), certs=(), wd=M(), datums=M(), opt=None, plain=1, late=0, votes=M(), props=(), purpose=None, treasury=NONE, donation=NONE):
    """a spend of `own` unless info is given; others: more (purpose, redeemer)"""
    if ins is None: ins = [inp(ref(k + 1), out(addr(key(P), stakes[1]), val(50_000_000))) for k in range(plain)] + [inp(own, out(addr(scr(OWN)), value, C(2, dat)))] + [inp(ref(200 + k), out(addr(key(P)), value)) for k in range(late)]
    info = info or C(1, own, some(dat) if opt is None else opt); purpose = purpose or C(1, own)
    reds = [(purpose, red), *others]
    tx = C(0, L(*ins), L(*refs), L(*outs), I(300_000), mint, L(*certs), wd, r, L(*map(B, sorted(set(signers)))), M(*reds), datums, B(h(0xEE) + b"1234"), votes, L(*props), treasury, donation)
    return C(0, tx, red, info)
# ---------- the rules, from the text at the top of ours.ak and nothing else
def rule(c):
    tx, red, info = c.v[1]; t = tx.v[1]
    if info.v[0] != 1 or info.v[1][1].v[0] != 0: return False
    own, (cre, dl) = info.v[1][0], info.v[1][1].v[1][0].v[1]
    if cre not in t[8].v: return False
    if red == C(1):
        k = t[7].v[1][0].v[1][0]; return k.v[0] == 1 and k.v[1][0].v > dl.v
    if red.k != "C" or red.v[0] != 0 or len(red.v[1]) != 1 or len(t[9].v) != 1: return False
    w = red.v[1][0]; v = next(i.v[1][1].v[1][1] for i in t[0].v if i.v[1][0] == own)
    return any(o.v[1][0] == w and o.v[1][1] == v and o.v[1][2] == C(0) and o.v[1][3] == NONE and w.v[1][0].v[0] == 0 and w.v[1][0].v[1][0] != cre for o in t[2].v)

def cases():
    """(family, context, possible on the ledger)"""
    Wq = addr(key(Q), stakes[1]); other = (C(1, ref(200)), C(1)); minto = (C(0, B(S)), I(0)); wdo = (C(2, scr(S)), I(0))
    winners = [addr(cr, st) for cr in (key(Q), key(P), scr(S), scr(Q), scr(P), scr(OWN), key(OWN), key(S)) for st in stakes]
    # --- A: awards. every winner x every kind of payment x signers x other redeemers x place of our input x value
    def pays(w, v):
        less = val(99_999_999); more = val(100_000_001); good = out(w, v); chg = out(addr(key(P), stakes[1]), val(7_000_000))
        k = w.v[1][0]; sib = addr(C(1 - k.v[0], k.v[1][0]), w.v[1][1]); st2 = addr(k, some(C(0, key(h(0x12)))))
        bad = [out(w, less), out(w, more), out(w, val(100_000_000, (h(0x21), [(b"tok", 5)]))), out(w, val(100_000_000, (h(0x21), [(b"tok", 4)]), (h(0x22), [(b"", 1), (b"a", 2)]))), out(w, val(100_000_000, (h(0x21), [(b"tok", 5)]), (h(0x22), [(b"", 1), (b"a", 2), (b"b", 1)]))),
               out(w, v, C(1, B(h(1) + b"1234"))), out(w, v, C(2, datum())), out(w, v, C(2, C(0))), out(w, v, C(2, NONE)), out(w, v, C(0), some(B(S))), out(w, v, C(2, I(0)), some(B(OWN))), out(sib, v), out(st2, v), out(addr(key(P)), v)]
        bad = [b for b in bad if b != good]
        return [[good], [chg, good], [good, chg], [good, good], []] + [[b] for b in bad] + [[b, good] for b in bad] + [bad, bad + [good]]
    for w in winners:
        for v in (V0, VT):
            for o in pays(w, v):
                yield "award", ctx(C(0, w), outs=o, value=v), 1
        o = [out(w, V0)]
        for sg in [(), (P,), (Q,), (Q, P), (h(1), h(2), P), (h(1), P, h(0xFE)), (h(1), h(2)), (OWN, S)]:
            for ot in [(), (other,), (minto,), (wdo,), (other, wdo)]:
                for pl, late in ((0, 0), (0, 3), (3, 0), (2, 2)):
                    for r in (rng(), rng(T + 1), rng(T - 5, T)): yield "award", ctx(C(0, w), outs=o, signers=sg, others=ot, plain=pl, late=late, r=r), 1
    # the value must be our input's: a decoy with another value before or after, a decoy reference in the reference inputs, an input with a script or a hashed datum
    for w in (winners[0], winners[6], winners[12]):
        for vo in (V0, VT, val(5_000_000)):
            for a, b in ((ref(9, 0), ref(9, 1)), (ref(9, 1), ref(9, 0)), (ref(9, 7), ref(10, 7)), (ref(3, 300), ref(4, 300))):
                for own in (a, b):
                    ins = [inp(a, out(addr(scr(OWN)), V0, C(2, datum()))), inp(b, out(addr(scr(OWN)), VT, C(2, datum())))]
                    for ot in ((), ((C(1, b if own == a else a), C(1)),), ((C(1, b if own == a else a), C(0, w)),)): yield "own input", ctx(C(0, w), ins=ins, own=own, outs=[out(w, vo)], others=ot, refs=[inp(ref(8), out(w, vo))]), 1
            for d, sc in ((C(1, B(h(1) + b"1234")), NONE), (C(2, datum()), some(B(OWN))), (C(2, datum()), some(B(S)))):
                yield "own input", ctx(C(0, w), ins=[inp(ref(9), out(addr(scr(OWN), stakes[1]), V0, d, sc))], outs=[out(w, vo)], datums=M((B(h(1) + b"1234"), datum()))), 1
    # --- B: hostile redeemers, in transactions where an award to Q, to the script and to the poster, and a refund, are all otherwise fine
    outs = [out(w, V0) for w in (Wq, addr(scr(S)), addr(key(P)), addr(key(P), stakes[1]), addr(scr(P)))] + [out(addr(key(X)), V0, C(2, datum()))]
    base = ctx(I(0), outs=outs); tx = base.v[1][0].v[1]
    pool = [Wq, addr(key(Q)), addr(scr(S)), addr(key(P)), addr(key(P), stakes[1]), addr(scr(P)), key(Q), key(P), scr(S), scr(P), B(P), B(Q), B(b""), I(0), I(1), I(T + 1), I(-1), I(2**70), C(0), C(1), C(2), C(2, I(1)), L(), M(), L(C(0), C(1)), M((I(0), I(0))),
            datum(), some(datum()), V0, outs[0], outs[2], outs[5], *tx, tx[7].v[1][0], tx[7].v[1][0].v[1][0], tx[7].v[1][1], ref(9), C(1, ref(9), some(datum())), tx[0].v[1], NONE, stakes[1], L(B(P)), C(0, C(1, I(T + 1)), C(1)), C(1, C(1, I(T + 1)), C(1)), C(1, I(T + 1)),
            C(0, C(0, B(Q), B(P)), NONE), C(0, C(0), NONE), C(0, key(Q)), C(0, key(Q), NONE, NONE), C(1, key(Q), NONE), C(2, key(Q), NONE), C(0, C(2, B(Q)), NONE), C(0, C(7, B(Q)), NONE), C(0, C(128, B(Q)), NONE), C(0, I(5), NONE), C(0, L(B(Q)), NONE), C(0, B(Q), NONE), C(0, C(0, I(0)), NONE), C(0, C(0, key(Q)), NONE), C(0), C(0, C(0, L()), NONE), L(key(Q), NONE), M((key(Q), NONE))]
    tags = [0, 1, 2, 3, 6, 7, 8, 127, 128, 129, 1000, 2**31, 2**32, 2**63 - 1, 2**63, 2**64 - 1]
    settings = [dict(), dict(r=rng()), dict(r=rng(T)), dict(r=rng(T + 1), others=(other,)), dict(r=rng(None, T + 9)), dict(outs=[]), dict(signers=(Q,)), dict(r=rng(-1), dat=datum(P, -5))]
    def red(k):
        n = rnd.choice((0, 1, 1, 1, 2, 2, 2, 3, 4)); return C(rnd.choice(tags[:3] * 6 + tags), *[rnd.choice(pool[:8] * 3 + pool) for _ in range(n)])
    def r2(rd, st, poss=1): return "redeemer", ctx(rd, **{"outs": outs, **st}), poss
    for st in settings:
        for x in pool:
            yield r2(x, st)
            for t in tags: yield r2(C(t, x), st)
        for t in tags: yield r2(C(t), st)
        for a, b in itertools.product(pool[:8] + [C(0), C(1), L(), I(0)], pool):
            for t in (0, 1, 2): yield r2(C(t, a, b), st)
    for t in tags[:3]:
        for a in (Wq, addr(key(P)), addr(scr(S)), C(0)):      # leftover fields standing in for the datum, the script, the value
            for k in itertools.product([C(0), C(1), V0, L(), Wq, I(0)], repeat=2): yield r2(C(t, a, *k), {}); yield r2(C(t, a, *k, C(0)), {}); yield r2(C(t, a, k[0], C(0), k[1]), {})
    for _ in range(12000): yield r2(red(0), rnd.choice(settings))
    # --- B2: the end of the refund. leftover fields against the closure flag, the redeemers' tail and the #chooseList; own redeemer first, in the middle and last
    def place(n, i, rd): return [(C(1, ref(9 if k == i else 20 + k if k > i else 1 + k, k % 3 if k != i else 0)), rd if k == i else rnd.choice((C(1), C(0, Wq), I(0), L()))) for k in range(n)]
    spots = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2), (25, 0), (25, 12), (25, 24)]
    flags = [(C(0, C(1, I(T + 1)), C(1)), 1), (C(0, C(1, I(T + 1)), C(0)), 0), (C(0, C(0), C(1)), 1), (C(0, C(0), C(0)), 0), (C(0, C(2), C(1)), 0), (C(0, C(2), C(0)), 0)]      # possible: only a closed lower bound that is finite or minus infinity
    def end(rd, spot, fl, up=None):
        c = ctx(rd, outs=outs, r=C(0, fl[0], hi(up))); m = M(*place(*spot, rd)); t = list(c.v[1][0].v[1]); t[9] = m
        t[0] = L(*[inp(k.v[1][0], out(addr(scr(OWN)), V0, C(2, datum()))) for k, _ in m.v]); return "refund's end", C(0, C(0, *t), *c.v[1][1:]), fl[1]
    more = pool + [C(k) for k in (0, 1, 2, 7, 128)] + [L(*[I(0)] * k) for k in (1, 2, 24)] + [M(*[(I(j), I(0)) for j in range(k)]) for k in (1, 2, 24)] + [M(*place(3, 1, C(1))), L(C(1)), L(C(0)), some(C(1)), C(1, C(1)), C(1, C(0)), C(0, C(0)), hi(None), hi(T + 9), L(L()), L(M()), M((C(1), C(1))), B(b"\0"), B(b"x" * 200)]
    for t in (1, 0):
        for sp in spots:
            for fl in flags:
                yield end(C(t), sp, fl)
                for x in more: yield end(C(t, x), sp, fl)
        for a, b in itertools.product(more, more): yield end(C(t, a, b), rnd.choice(spots), rnd.choice(flags[:1] * 3 + flags))
    for _ in range(8000): yield end(C(rnd.choice((1, 1, 1, 0, 2)), *[rnd.choice(more) for _ in range(rnd.choice((3, 3, 4, 5, 24, 25)))]), rnd.choice(spots), rnd.choice(flags[:1] * 3 + flags), rnd.choice((None, T + 9)))
    # --- B3: leftover fields standing in for the payment's datum or script: every output the ledger allows that is built from the redeemer's own tag and fields
    H32 = B(h(1) + b"1234"); legal = [(C(0), NONE), (C(1, H32), NONE), (C(0), some(B(S))), (C(1, H32), some(B(S)))] + [(C(2, x), sc) for x in more for sc in (NONE, some(B(S)))]
    for w in (Wq, addr(key(P)), addr(scr(S)), addr(scr(P))):
        for d, sc in legal:
            o = [out(w, V0, d, sc)]
            for t in (0, 1, 2):
                for ex in ([], d.v[1], sc.v[1], [d], [d, sc], [*d.v[1], sc], [*d.v[1], *sc.v[1]], [V0, d, sc]):
                    for st in (dict(), dict(r=rng()), dict(others=(other,)))[:3 if w is Wq else 1]: yield "leftover payment", ctx(C(t, w, *ex), **{"outs": o, **st}), 1
    # odd winners whose exact payment is put in the outputs although the ledger can't make it (possible=0), so a tag that lands in the payment is felt
    for w in pool:
        if w.k != "C": continue
        for t in range(3): yield "impossible outputs", ctx(C(0, w), outs=[C(t, w, V0, C(0), NONE)]), 0
        if w.v[1] and w.v[1][0].k == "C": yield "impossible outputs", ctx(C(0, w), outs=[C(w.v[1][0].v[0], w, V0, C(0), NONE), C(0, w, V0, C(0), NONE)]), 0
    # --- C: refunds. time, deadline, redeemers, batches
    dls = [T, 0, 1, -1, -2**63, -2**64 - 1, -2**70, 2**63 - 1, 2**63, 2**64, 2**70, 2**200, -2**200, 23, 24, 255, 256]
    for d in dls:
        for a in sorted({x for x in (d - 1, d, d + 1, 0, 1, T, 2**63 - 1, 2**64) if x >= 0}) + [None, d - 1, d + 1]:
            for b in (None, T + 10**9, 2**70):
                for ot in ((), (other,), (other, minto, wdo)):
                    for o in ((), [out(Wq, V0)]):
                        poss = a is None or a >= 0
                        yield "refund", ctx(C(1), dat=datum(P, d), r=rng(a, b), others=ot, outs=o), int(poss)
                yield "refund", ctx(C(0, Wq), dat=datum(P, d), r=rng(a, b), outs=[out(Wq, V0)]), int(a is None or a >= 0)
    for r, poss in ((C(0, C(0, C(2), C(1)), hi(None)), 0), (C(0, C(0, C(2), C(0)), hi(None)), 0), (C(0, C(0, C(1, I(T + 1)), C(0)), hi(None)), 0), (C(0, C(0, C(0), C(0)), hi(None)), 0)):
        for rd in (C(1), C(0, Wq)): yield "odd bounds", ctx(rd, r=r, outs=[out(Wq, V0)]), poss
    for sg in [(), (P,), (Q,), (Q, P), (h(1), h(2), P), (h(1), P, h(0xFE)), (OWN,), (P[:27] + b"\0",)] + [tuple(bytes([k]) * 28 for k in range(1, n)) for n in (20, 60, 0x55, 0x56, 0x57)]:
        for rd in (C(1), C(0, Wq)): yield "signers", ctx(rd, signers=sg, outs=[out(Wq, V0)]), 1
    for n in (2, 3, 5):      # several locks in one transaction; each run is its own context
        for kinds in itertools.product((C(1), C(0, Wq)), repeat=n):
            for posters in ((P,) * n, (P, Q) * n, (X, Q, P) * n):
                for sg in ((P,), (P, Q), (P, Q, X)):
                    refs = [ref(10 + k, k) for k in range(n)]; ins = [inp(x, out(addr(scr(OWN)), V0 if k % 2 else VT, C(2, datum(posters[k], T + k)))) for k, x in enumerate(refs)]
                    for k in range(n):
                        for a in (T + 1, T + n): 
                            c = ctx(kinds[k], ins=ins, own=refs[k], dat=datum(posters[k], T + k), signers=sg, outs=[out(Wq, V0), out(Wq, VT)], r=rng(a), others=()); c.v[1][0].v[1][9] = M(*[(C(1, x), kinds[j]) for j, x in enumerate(refs)])
                            yield "several locks", C(0, C(0, *c.v[1][0].v[1]), *c.v[1][1:]), 1
    # --- D: no datum, and every other purpose, with contents made to look like the datum
    rds = [C(1), C(0, Wq), C(0, addr(key(P))), C(0), I(0), C(0, C(0, scr(OWN), I(0)))]
    for rd in rds:
        for o in (NONE,): yield "no datum", ctx(rd, opt=o, outs=outs), 1
    creds = [(scr(OWN), 1), (key(P), 0), (scr(P), 0), (key(OWN), 0)]
    for cr, poss in creds:
        certs = [C(0, cr, NONE), C(0, cr, some(I(2_000_000))), C(1, cr, NONE), C(1, cr, some(I(1))), C(2, cr, C(0, B(h(4)))), C(2, cr, C(1, C(1))), C(3, cr, C(2, B(h(4)), C(0, key(P))), I(5)), C(4, cr, I(500)), C(5, cr), C(6, cr, I(500)), C(9, cr, key(P)), C(9, cr, scr(OWN)), C(10, cr),
                 C(7, B(P), B(h(3) + b"1234")), C(8, B(P), I(500)), C(0, datum(), NONE), C(0, datum()), C(1, datum())]
        for i, ce in enumerate(certs):
            p2 = poss and i < 13
            for ix in (0, 1): 
                for rd in rds:
                    for sg in ((P,), (P, Q, X)): yield "certificate", ctx(rd, info=C(3, I(ix), ce), purpose=C(3, I(ix), ce), certs=[ce], outs=outs, signers=sg), int(p2)
                    yield "certificate", ctx(rd, info=C(3, I(ix), ce), purpose=C(3, I(ix), ce), certs=[ce], outs=outs, signers=(P, OWN)), 0
        for rd in rds:
            yield "withdrawal", ctx(rd, info=C(2, cr), purpose=C(2, cr), wd=M((cr, I(0))), outs=outs, signers=(P, OWN)), 0
            yield "withdrawal", ctx(rd, info=C(2, cr), purpose=C(2, cr), wd=M((cr, I(0))), outs=outs), poss
            for v in (C(0, cr), C(1, cr), C(2, B(P)), C(1, datum())): yield "vote", ctx(rd, info=C(4, v), purpose=C(4, v), votes=M((v, M((C(0, B(h(1) + b"1234"), I(0)), C(1))))), outs=outs), int(poss and v.v[0] < 2)
            for act in (C(0, NONE, M(), some(B(OWN))), C(1, NONE, C(0, I(12), I(0))), C(2, M((cr, I(5))), some(B(OWN))), C(3, NONE), C(4, NONE, L(), M(), C(0, I(1), I(2))), C(5, NONE, C(0, some(B(OWN)))), C(6)):
                for dep in (I(100_000), datum(), some(datum())): 
                    for pr in (C(0, dep, cr, act), C(0, cr, dep, act)): yield "proposal", ctx(rd, info=C(5, I(0), pr), purpose=C(5, I(0), pr), props=[pr], outs=outs), int(dep.k == "I" and pr.v[1][0] is dep and act.v[0] in (0, 2))
    for rd in rds:
        for pol in (OWN, P, b""): yield "mint", ctx(rd, info=C(0, B(pol)), purpose=C(0, B(pol)), mint=M((B(pol), M((B(b"t"), I(1))))), outs=outs), int(pol == OWN)
        for k in range(8): yield "other purpose", ctx(rd, info=C(k, ref(9), some(datum())), outs=outs), int(k == 1)
    # --- E: random transactions, everything at once
    for _ in range(40000):
        n = rnd.randrange(1, 5); own = rnd.randrange(n); v = [rnd.choice((V0, VT, val(5_000_000), val(100_000_000, (h(0x21), [(b"tok", 5)])))) for _ in range(n)]
        d = datum(rnd.choice((P, P, P, Q, h(2), h(0xFE))), rnd.choice((T, T, 0, -1, 2**64, T + 1))); dk = d.v[1][0].v; dt = d.v[1][1].v
        refs = sorted([(rnd.randrange(1, 250), rnd.randrange(3)) for _ in range(n)]); 
        if len(set(refs)) < n: continue
        w = rnd.choice(winners); w = rnd.choice([w, addr(key(Q), rnd.choice(stakes))]); rd = rnd.choice([C(0, w)] * 6 + [C(1)] * 6 + [red(0)])
        ins = [inp(ref(*r), out(addr(scr(OWN)), v[k], C(2, d)) if k == own else out(rnd.choice(winners), v[k], rnd.choice((C(0), C(2, datum()))))) for k, r in enumerate(refs)]
        os_ = [out(rnd.choice((w, w, rnd.choice(winners))), rnd.choice((v[own], v[own], rnd.choice(v), VT)), rnd.choice((C(0), C(0), C(0), C(1, B(h(3) + b"1234")), C(2, NONE))), rnd.choice((NONE, NONE, NONE, some(B(S))))) for _ in range(rnd.randrange(5))]
        a = rnd.choice((None, dt + 1, dt, dt - 1, T + 5)); 
        yield "random", ctx(rd, ins=ins, own=ref(*refs[own]), dat=d, outs=os_, signers=[k for k in (P, Q, X, h(2), h(0xFE)) if rnd.random() < .6], r=rng(a, rnd.choice((None, (a or 0) + 100))), others=rnd.choice(((), (), (), (other,), (minto, wdo))), mint=rnd.choice((M(), M((B(S), M((B(b"x"), I(-1))))))), certs=rnd.choice(((), (C(0, key(P), NONE),))), wd=rnd.choice((M(), M((key(P), I(5))))), donation=rnd.choice((NONE, some(I(1)))), treasury=rnd.choice((NONE, some(I(0))))), int(a is None or a >= 0)
def program(src): p = engine.Program.__new__(engine.Program); p.term = uplc.parse(src) if isinstance(src, str) else src; p.f = engine.comp(p.term); return p
def ans(p, c):
    try: r = engine.run(p.f, c)
    except engine.Over: return -1
    return r
ONLY = [a[7:].split(",") for a in sys.argv if a.startswith("--only=")]
def corpus():
    seen = set(); r = []
    for f, c, poss in cases():
        if ONLY and f not in ONLY[0]: continue
        k = cbor(c)
        if k in seen: continue
        seen.add(k); r.append((f, c, poss, k.hex()))
    return r
KNOWN = [R / "candidates/x18/UNSAFE-d1.src", R / "candidates/x18/UNSAFE-c2.src", R / "candidates/r2-steps/UNSAFE-o1-trap.src"]
def main(files):
    t0 = time.time(); K = corpus(); print(len(K), "different contexts,", sum(k[2] for k in K), "possible on the ledger", f"{time.time() - t0:.0f}s", flush=True)
    names = ["theirs", "target"] + [f.name for f in KNOWN]; hexes = [REF.read_text().strip()] + [tohex.tohex(Path(f).read_text()) for f in (files or [TARGET]) + KNOWN]
    f = TMP / "ctx.txt"; f.write_text("\n".join([json.dumps(hexes)] + [k[3] for k in K]))
    r = subprocess.run(["node", str(H / "sc.mjs"), str(f)], capture_output=True, text=True); rows = r.stdout.split("\n")[:-1]; assert len(rows) == len(K), (len(rows), r.stderr[-800:])
    ps = [engine.Program(REF)] + [program(Path(x).read_text()) for x in (files or [TARGET]) + KNOWN]
    fam = collections.defaultdict(lambda: [0, 0, 0]); diff = collections.defaultdict(list); eng = []; orc = []; dearer = []; ratio = [0, 0]
    for (fa, c, poss, _), row in zip(K, rows):
        g = [x.split(",") for x in row.split(" ")]; y = [x[0] == "1" for x in g]; fam[fa][0] += 1; fam[fa][1] += poss; fam[fa][2] += y[0]
        for i in range(1, len(y)):
            if y[i] != y[0]: diff[names[i]].append((fa, poss, y[0], c))
        if poss and rule(c) != y[0]: orc.append((fa, y[0], c))
        for i in range(2):
            e = ans(ps[i], c)
            if (e is not None) != y[i] or (y[i] and engine.units(e) != (int(g[i][1]), int(g[i][2]))): eng.append((fa, names[i], g[i], c))
        if y[0] and y[1]:
            q = [int(g[1][k]) / int(g[0][k]) for k in (1, 2)]; ratio = [max(a, b) for a, b in zip(ratio, q)]
            if max(q) > 1: dearer.append((fa, q, c))
    print("family: contexts, possible, accepted by theirs"); [print("  ", k, *v) for k, v in fam.items()]
    for n in names[1:]:
        d = diff[n]; p = [x for x in d if x[1]]; print(f"{n}: {len(d)} differences, {len(p)} possible on the ledger", dict(collections.Counter((x[0], "theirs accepts" if x[2] else "theirs refuses") for x in p)))
        for x in (p or d)[:2]: print("     ", x[0], "theirs", x[2], repr(x[3])[:900])
    print("rule oracle against theirs, possible contexts:", len(orc), "differences", *[repr(x)[:500] for x in orc[:2]]); print("engine against scalus (answer and budget):", len(eng), "differences", *[repr(x)[:500] for x in eng[:2]])
    print("contexts where the target needs more mem or cpu than theirs:", len(dearer), "| highest ratio (mem, cpu)", ratio, f"{time.time() - t0:.0f}s")
if __name__ == "__main__": main([Path(x) for x in sys.argv[1:] if not x.startswith("--")])
