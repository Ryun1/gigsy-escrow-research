"""dump.py OUT MULT TRAPS: Round 2 kit transactions with the reference's answers for the Rust refiller. Takes MULT x the quick part of each suite,
plus TRAPS draws of the blind-spot family: parts of an output in extra redeemer fields, odd tags, script winners, payments with datum hashes, inline datums, scripts."""
import sys, pickle, random
from pathlib import Path
R0 = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R0 / "lab/r2"), str(R0 / "lab")]
import engine, gen, check
from tx import *
cfg = gen.load_config("round2"); f = check.cache_file(cfg); known = pickle.loads(f.read_bytes()) if f.exists() else {}
print("cache", f.name, f.exists()); REF = gen.reference(cfg); O = []; T = {}
def it(d):
    k, v = d.k, d.v
    if k == "I": key = ("I", v)
    elif k == "B": key = ("B", v)
    elif k == "C": key = ("C", v[0], *[it(x) for x in v[1]])
    elif k == "L": key = ("L", *[it(x) for x in v])
    else: key = ("M", *[y for a, b in v for y in (it(a), it(b))])
    i = T.get(key)
    if i is None: i = T[key] = len(O); O.append(key)
    return i
G = []; miss = 0; mult = float(sys.argv[2]); good = cfg.datum(h28(1), DEADLINE)
for s in gen.suites(cfg):
    if s.name == "impossible": continue
    if s.name != "a script stored on the lock" and G and len(G) >= 16: continue
    n = min(s.full, 5000) if "script stored" in s.name else min(s.full, int(s.quick * mult)); w = known.get(s.name, b"")
    for i in range(n):
        runs = s.case(i).runs()
        if i < len(w) and w[i] < 2: a = w[i]
        else: a = int(REF.answer(runs) == 1); miss += 1
        G.append((a, [it(c) for c in runs]))
hsh = B(b"\x07" * 32); DS = [UNIT0, UNIT0, C(1, hsh), C(1, hsh), C(1, h28(1)), C(2, hsh), C(2, good), C(2, addr("builder")), C(2, addr("other")), C(2, I(0)), C(2, C(1))]
WS = [addr("builder"), addr("builder*"), addr("poster"), addr("other"), addr("other"), addr("contract"), C(0, scr(1), NONE), C(0, scr(2), STAKES["key"]), C(0, key(OTHER), NONE), C(0, key(1), STAKES["script"])]
sys.path.insert(0, str(R0 / "candidates/x10")); import witness
for t in [*witness.W.values(), *witness.T.values()]:
    runs = t.runs(); G.append((int(REF.answer(runs) == 1), [it(c) for c in runs]))
R = random.Random(88)
for _ in range(int(sys.argv[3])):
    w = R.choice(WS); d = R.choice(DS); sc = R.choice([NONE, NONE, C(0, h28(9))]); o = out(w, A_ := R.choice([100, 100, 100, 5]) * ADA, (), d, sc); inner = d.v[1][0] if d.v[1] else d; v = o.v[1][1]
    pool = [inner, d, sc, v, w, o, w.v[1][0], w.v[1][1], w.v[1][0].v[1][0], good, h28(1), I(0), I(1), NONE, UNIT0, L(), L(d, sc), L(v, d, sc), C(1, inner), C(0, inner), C(2, inner), ref(5), B(b"")]
    xs = [R.choice(pool) for _ in range(R.choice([0, 1, 1, 1, 2, 2, 3]))]; tag = R.choice([0, 0, 0, 0, 1, 1, 2, 3])
    r = R.choice([C(tag, w, *xs)] * 5 + [C(tag, *xs, w), C(tag, *xs), C(d.v[0], w, *d.v[1]), C(d.v[0], w, *d.v[1]), C(tag, C(w.v[0], *w.v[1], *xs)), C(tag, C(R.choice([1, 2]), *w.v[1])), C(tag, C(0, C(R.choice([0, 1, 2]), *w.v[1][0].v[1], *xs), w.v[1][1])), C(tag, o, *xs)])
    dt = R.choice([good] * 6 + [C(0, h28(1), I(DEADLINE), *xs), C(1, h28(1), I(DEADLINE)), C(tag, h28(1), I(R.choice([0, 1, -5, DEADLINE]))), C(0, h28(1), I(-5)), C(0, h28(1), I(DEADLINE), C(1))])
    if R.random() < .25: r = R.choice([C(R.choice([1, 1, 2, 3, 0]), *R.choice([(), (), xs])), C(1)])
    outs = [o] + ([out("builder", 100 * ADA)] if R.random() < .3 else []) + ([out("poster", 70 * ADA)] if R.random() < .5 else [])
    if R.random() < .3: outs.reverse()
    t = Tx(cfg, [Lock(5, datum=dt, act=("raw", r), carry=R.choice(["inline"] * 3 + ["hash"]), script=R.choice([NONE, NONE, NONE, sc, C(0, B(b"\x07" * 28))]))], [(ref(R.choice([1, 9])), out("poster", 77 * ADA))] if R.random() < .8 else [], outs, (1,), R.choice([None, DEADLINE + 1]))
    if R.random() < .12: t.tail = [R.choice([(C(2, scr(OTHER)), I(0)), (C(0, h28(0xff)), I(0)), (C(5, I(0), I(0)), C(0))])]
    runs = t.runs(); G.append((int(REF.answer(runs) == 1), [it(c) for c in runs])); miss += 1
sys.path.insert(0, str(R0 / "candidates/x-red")); import hashpay      # payments that store only a datum's hash, coins and locks that carry one, tags 0 to 3, stored scripts
R = random.Random(2912)
for _ in range(6000): runs = hashpay.tx(R).runs(); G.append((int(REF.answer(runs) == 1), [it(c) for c in runs])); miss += 1
big = sorted({k[1] for k in O if k[0] == "I" and abs(k[1]) > 2**62}); m = {}
neg = [b for b in big if b < 0]; pos = [b for b in big if b > 0]
for i, b in enumerate(pos): m[b] = 2**62 + (i + 1) * 2**40
for i, b in enumerate(reversed(neg)): m[b] = -2**62 - (i + 1) * 2**40
with open(sys.argv[1], "w") as o:
    o.write(f"{len(O)} {len(G)}\n")
    for k in O: o.write(k[0] + " " + (k[1].hex() if k[0] == "B" else str(m.get(k[1], k[1])) if k[0] == "I" else " ".join(map(str, k[1:]))) + "\n")
    for a, g in G: o.write(f"{a} " + " ".join(map(str, g)) + "\n")
print(len(O), "nodes", len(G), "groups", sum(a for a, _ in G), "allowed", miss, "not in cache")
