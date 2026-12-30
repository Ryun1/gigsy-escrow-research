"""ledger.py: shapes taken from cardano-ledger's Conway TxInfo.hs. Every purpose, certificate and governance action, plus crowds."""
import sys, itertools; sys.path[:0] = ["lab/r2", "lab"]
import engine, gen, tx as T
from tx import *
from tx import D
cfg = gen.load_config("round2"); ref = gen.reference(cfg); our = engine.Program("candidates/r3-orch/snap5.hex")
A = 100 * ADA; good = C(0, h28(1), I(DEADLINE)); KEY = addr("builder"); some = lambda x: C(0, x); LO = DEADLINE + 1; H32 = B(b"\7" * 32)
n = yes = bad = 0
def ask(name, runs):
    global n, yes, bad
    a, b = ref.answer(runs), our.answer(runs); n += 1; yes += a == 1
    if (a == 1) != (b == 1): bad += 1; print("DIFF", name, a, b); print(show(runs[0], 2500))
me = scr(OWN); drep = [C(0, key(1)), C(0, me), C(1), C(2)]; dele = [C(0, h28(4)), *[C(1, d) for d in drep], *[C(2, h28(4), d) for d in drep]]
creds = [me, scr(1), key(1)]                 # scr(1): a script whose hash is a signer's key
certs = [C(0, c, x) for c in creds for x in (NONE, some(I(2 * ADA)))] + [C(1, c, x) for c in creds for x in (NONE, some(I(2 * ADA)))] + [C(2, c, d) for c in creds for d in dele] + [C(3, c, d, I(2 * ADA)) for c in creds for d in dele] \
  + [C(4, c, I(500 * ADA)) for c in creds] + [C(5, c) for c in creds] + [C(6, c, I(500 * ADA)) for c in creds] + [C(7, h28(1), H32), C(8, h28(1), I(600))] + [C(9, c, d) for c in creds for d in creds] + [C(10, c) for c in creds]
gid = C(0, B(b"\7" * 32), I(0)); prev = [NONE, some(gid)]; pol = [NONE, some(h28(OWN)), some(h28(1))]
acts = [C(0, g, M((I(0), I(44)), (I(18), M((I(0), L(I(1)))))), p) for g in prev for p in pol] + [C(1, g, C(0, I(12), I(0))) for g in prev] + [C(2, M((c, I(5))), p) for c in creds for p in pol] + [C(3, g) for g in prev] \
  + [C(4, g, L(me), M((key(1), I(700))), C(0, I(2), I(3))) for g in prev] + [C(5, g, C(0, p)) for g in prev for p in pol] + [C(6)]
props = [C(0, I(100_000 * ADA), c, a) for c in creds for a in acts]
voters = [C(0, c) for c in creds] + [C(1, c) for c in creds] + [C(2, h28(1))]
pur = [(C(0, h28(OWN)),) * 2, (C(0, h28(1)),) * 2] + [(C(2, c),) * 2 for c in creds] + [(C(3, I(i), c),) * 2 for c in certs for i in (0, 1, DEADLINE)] + [(C(4, v),) * 2 for v in voters] + [(C(5, I(i), p),) * 2 for p in props for i in (0, 1)]
reds = [C(0, KEY), C(1), C(0, addr("poster")), C(0), C(1, I(0)), C(2), C(2**64 - 1), I(0), good]
SG = [(1,), (1, OWN), ()]; outs = [out(KEY, A), out("poster", 9 * ADA)]; coin = [(T.ref(9), out("poster", 90 * ADA))]
for (p, info), r, sg in itertools.product(pur, reds, SG):
    ask("purpose", Tx(cfg, [], coin, outs, sg, LO, also=[(p, info, r)], certs=[p.v[1][1]] if p.v[0] == 3 else ()).runs())
print("purposes alone:", n, "asked,", yes, "allowed,", bad, "different", flush=True); n0 = n
# the same beside a real lock; only the lock's run is asked, then both
for (p, info), act, r in itertools.product(pur, [("award", KEY), ("refund",)], reds[:2]):
    rs = Tx(cfg, [Lock(5, datum=good, act=act)], coin, outs, (1,), LO, also=[(p, info, r)]).runs(); ask("beside, lock's run", rs[:1]); ask("beside, both", rs)
print("beside a lock:", n - n0, flush=True); n0 = n
# value, time, datum and stake shapes
P = lambda i: bytes([i]) * 28; big = tuple((P(i), b"n%02d" % j, q) for i in range(1, 9) for j, q in zip(range(6), (1, 2**63 - 1, 5, 7, 9, 11)))
vals = [(), ((P(0), b"", 1),), ((P(1), b"", 1), (P(1), b"a", 2)), big]
ptr = [T.STAKES[k] for k in ("none", "key", "script", "pointer")] + [C(0, C(1, I(2**64 - 1), I(2**64 - 1), I(2**64 - 1)))]
dls = [I(x) for x in (DEADLINE, 0, -1, LO, LO - 1, LO + 1, 2**63, 2**64, 2**512, -2**512)]
dats = [C(t, h28(1), d, *x) for t in (0, 1, 130, 2**64 - 1) for d in dls for x in ((), (I(0),))] + [C(0, h28(1)), C(0), C(0, h28(1), h28(1)), C(0, h28(1), C(0)), C(0, C(0, h28(1)), I(0)), C(0, I(1), I(0)), L(h28(1), I(0)), M((h28(1), I(0))), I(0), h28(1), None]
for v, s, d, carry in itertools.product(vals, ptr, dats, ("inline", "hash")):
    for act, lo, hi in ((("award", C(0, key(2), s)), None, LO), (("refund",), LO, None), (("refund",), LO, LO + 9), (("refund",), None, LO + 9), (("refund",), 0, None)):
        ask("shape", Tx(cfg, [Lock(5, datum=d, act=act, toks=v, stake=s, carry=carry)], coin, [out("poster", A), out(C(0, key(2), s), A, v)], (1, 9), lo, hi).runs())
print("values, stakes, datums, times:", n - n0, flush=True); n0 = n
# payments: every datum and script an output can carry, next to near misses
os_ = [out(KEY, a, v, d, s) for a in (A, A - 1, A + 1) for v in vals[:3] for d in (C(0), C(1, H32), C(2, C(0)), C(2, good), C(2, NONE)) for s in (NONE, some(h28(9)))]
for v, o1, o2, x in itertools.product(vals[:3], os_, os_[::7], ([], [I(0)], [C(0)], [L()])):
    ask("payment", Tx(cfg, [Lock(5, datum=good, act=("raw", C(0, KEY, *x)), toks=v)], coin, [o1, o2], (1,)).runs())
print("payments:", n - n0, flush=True); n0 = n
# several locks, mixed actions, posters and deadlines
for k in (2, 3):
    for acts_ in itertools.product([("refund",), ("award", KEY), ("raw", C(0, KEY, I(0))), ("raw", C(1, KEY))], repeat=k):
        for sg, dl in itertools.product(((1,), (1, 2), (2,)), itertools.product((DEADLINE, LO), repeat=k)):
            for pays in ([out(KEY, A)], [out(KEY, A)] * k):
                ask("locks", Tx(cfg, [Lock(3 + i, datum=C(0, h28(1 + (i == 2)), I(dl[i])), act=acts_[i]) for i in range(k)], coin, pays, sg, LO).runs())
print("several locks:", n - n0)
print("ALL", n, "asked,", yes, "allowed,", bad, "different")
