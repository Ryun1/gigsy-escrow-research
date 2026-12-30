"""bend.py SEED SECONDS: bends whole script contexts at random (including ones no ledger makes) and sorts every difference by cause.
Expected causes: 'tag' = an output that isn't Constr 0; 'reds' = a refund whose redeemers field isn't a non-empty map. Anything else is a find."""
import sys, random, time, collections; sys.path[:0] = ["lab/r2", "lab"]
import engine, gen
from tx import *
from tx import D
seed, secs = int(sys.argv[1]), float(sys.argv[2]); R = random.Random(seed)
cfg = gen.load_config("round2"); ref = gen.reference(cfg); our = engine.Program("candidates/r3-orch/snap5.hex")
A = 100 * ADA; good = C(0, h28(1), I(DEADLINE)); KEY = addr("builder")
def kids(d): return d.v[1] if d.k == "C" else d.v if d.k == "L" else [y for p in d.v for y in p] if d.k == "M" else []
def rebuild(d, ks):
    if d.k == "C": return D("C", (d.v[0], ks))
    if d.k == "L": return D("L", ks)
    return D("M", list(zip(ks[0::2], ks[1::2])))
def paths(d, at=()):
    yield at
    for i, x in enumerate(kids(d)): yield from paths(x, (*at, i))
def get(d, p):
    for i in p: d = kids(d)[i]
    return d
def put(d, p, x):
    if not p: return x
    k = list(kids(d)); k[p[0]] = put(k[p[0]], p[1:], x); return rebuild(d, k)
J = gen.JUNK() + [C(0, KEY), C(2**63, KEY), C(2**64 - 1), C(1, KEY), good, C(0, good), C(1, h28(1), I(0)), NONE, C(0, I(DEADLINE + 5), C(1)), M((I(0), C(1)), (I(0), C(1))), M((C(0), C(1)))]
def bend(c):
    p = R.choice(list(paths(c))); x = get(c, p); r = R.random(); k = list(kids(x))
    if x.k == "C" and r < .22: n = D("C", (R.choice((0, 0, 1, 1, 2, 3, 7, 127, 128, 2**63, 2**64 - 1)), k))
    elif k and x.k != "M" and r < .32: k.pop(R.randrange(len(k))); n = rebuild(x, k)
    elif x.k in "CL" and r < .46: k.insert(R.randrange(len(k) + 1), R.choice(k) if k and R.random() < .5 else R.choice(J)); n = rebuild(x, k)
    elif x.k == "L" and len(k) > 1 and r < .55: R.shuffle(k); n = rebuild(x, k)
    elif x.k == "M" and r < .7: v = list(x.v); (v.append(R.choice(v)) if v and R.random() < .4 else v.pop() if v and R.random() < .6 else v.append((R.choice(J), R.choice(J)))); n = D("M", v)
    elif x.k == "I" and r < .7: n = I(x.v + R.choice((-1, 1, 2**64, -2**64, 2**70, -x.v)))
    elif r < .85: n = get(c, R.choice(list(paths(c))))
    else: n = R.choice(J)
    return put(c, p, n)
def base():
    aw = R.random() < .55; T = [(), ((b"\xab" * 28, b"tok", 5),)][R.random() < .3]
    act = ("award", KEY) if aw else ("refund",); coins = R.choice(([], [(ref_(9), out("poster", 50 * ADA))], [(ref_(2), out("poster", 50 * ADA))]))
    outs = R.sample([out("poster", 50 * ADA), out("builder", 3 * ADA), out(KEY, A, T), out("contract", 7 * ADA)], R.randrange(1, 5))
    if aw and R.random() < .8: outs.append(out(KEY, A, T))
    return aw, Tx(cfg, [Lock(5, datum=good, act=act, toks=T)], coins, outs, R.choice(((1,), (0, 1), (1, 2), (0, 1, 2))), DEADLINE + R.choice((1, 1, 1, 0, 5000)) if not aw or R.random() < .3 else None, None if R.random() < .6 else DEADLINE + 10**7).runs()[0]
import tx as T_; ref_ = T_.ref
st = collections.Counter(); finds = 0; t0 = time.time()
while time.time() - t0 < secs:
    aw, c = base()
    for _ in range(R.choice((1, 1, 1, 2, 2, 3))): c = bend(c)
    a, b = ref.answer([c]) == 1, our.answer([c]) == 1; st["runs"] += 1; st["both open"] += a and b
    if a != b:
        why = "OTHER"
        try:
            f = c.v[1][0].v[1]
            if any(o.k == "C" and o.v[0] != 0 for o in f[2].v): why = "tag"
            if c.v[1][1] == C(1) and not (f[9].k == "M" and f[9].v): why = "reds"
        except Exception: pass
        st[f"{why}: reference {'opens' if a else 'refuses'}, ours {'opens' if b else 'refuses'}"] += 1
        if why == "OTHER":
            finds += 1
            if finds < 6: print("FIND reference", a, "ours", b, show(c, 3000), flush=True)
print(seed, dict(st), f"{time.time() - t0:.0f}s")
