"""Script contexts for the judge's priced transactions (scripts/cheaper/judge.mjs `awards` and `refunds`)."""
I = lambda n: ("I", n)
B = lambda b: ("B", b)
C = lambda i, *f: ("C", (i, list(f)))
L = lambda *x: ("L", list(x))
M = lambda *x: ("M", list(x))
h28 = lambda c: B(bytes([c]) * 28)
ADA = 1_000_000; HOUR = 3_600_000; DEADLINE = 1_800_000_000_000 + 48 * HOUR
KEYS = dict(poster=1, builder=2, thief=3); SCRIPT = 0x5c
def addr(who):
    if who == "contract": return C(0, C(1, h28(SCRIPT)), C(1))
    if who == "staked": return C(0, C(1, h28(SCRIPT)), C(0, C(0, C(0, h28(0x33)))))
    if who == "other": return C(0, C(1, h28(0x5d)), C(1))
    k = KEYS[who.rstrip("*")]
    return C(0, C(0, h28(k)), C(1) if who.endswith("*") else C(0, C(0, C(0, h28(k + 16)))))
def value(ada, extra=None):
    v = [(B(b""), M((B(b""), I(ada))))]
    for p, n, q in extra or []: v.append((B(p), M((B(n), I(q)))))
    return M(*v)
out = lambda who, ada, datum=None, extra=None: C(0, addr(who), value(ada, extra), C(2, datum) if datum else C(0), C(1))
ref = lambda b, ix=0: C(0, B(bytes([b]) * 32), I(ix))
datum = lambda who="poster", d=DEADLINE: C(0, h28(KEYS[who]), I(d))
bound = lambda t, inf: C(0, C(1, I(t)) if t is not None else C(inf), C(1))
def rng(a=None, b=None):
    lo = C(0, C(0) if a is None else C(1, I(a)), C(1)); hi = C(0, C(2) if b is None else C(1, I(b)), C(1 if b is None else 0))
    return C(0, lo, hi)
AWARD = lambda who: C(0, addr(who)); REFUND = C(1)
def context(inputs, outputs, signers, red, own, d, lo=None, hi=None, purpose=None):
    fee = I(200_000)
    tx = C(0, L(*[C(0, r, o) for r, o in inputs]), L(), L(*outputs), fee, M(), L(), M(), rng(lo, hi), L(*[h28(KEYS[s]) for s in signers]),
           M((C(1, own), red)), M(), B(b"\x09" * 32), M(), L(), C(1), C(1))
    return C(0, tx, red, purpose or C(1, own, C(0, d) if d else C(1)))
def spend(pays, red, lock=100, lo=None, hi=None, first=True):
    own, coin = ref(5), ref(9 if first else 1)
    ins = sorted([(own, out("contract", lock * ADA, datum())), (coin, out("poster", 77 * ADA))], key=lambda p: p[0][1][1][0][1])
    outs = [out(w, a * ADA) for w, a in pays] + [out("poster", (lock + 77 - sum(a for _, a in pays)) * ADA - 200_000)]
    return context(ins, outs, ["poster"], red, own, datum(), lo, hi)
P1 = [("builder", 100)]
AWARDS = [spend(*a, first=f, **k) for a, k in [
    ((P1, AWARD("builder")), {}), ((P1, AWARD("builder")), dict(lo=DEADLINE - HOUR, hi=DEADLINE)),
    (([("builder", 7000)], AWARD("builder")), dict(lock=7000)), (([("thief", 100)], AWARD("thief")), {}),
    (([("thief", 3), ("builder", 100)], AWARD("builder")), {}), (([("builder*", 100)], AWARD("builder*")), {}),
] for f in (True, False)]
REFUNDS = [spend(p, REFUND, lock=l, lo=lo, hi=hi, first=f) for p, l, lo, hi in [
    ([("poster", 100)], 100, DEADLINE + 1000, None), ([], 7000, DEADLINE + 5 * HOUR, DEADLINE + 9 * HOUR)] for f in (True, False)]
