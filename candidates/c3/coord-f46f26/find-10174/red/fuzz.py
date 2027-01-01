"""fuzz.py [N]: takes valid awards and refunds (several shapes), makes 1 to 3 random edits anywhere in the context's Data (also places the ledger fixes), and compares f with the
organiser's contract on lab/r2/engine.py. Every difference is reported by the path of its edits, so each can be tied to a ledger rule. SEED in the environment."""
import sys, os, copy
N = int(sys.argv[1]) if len(sys.argv) > 1 else 150000; sys.argv = sys.argv[:1]
from attack import *
rnd.seed(SEED + 77); ps = [engine.Program(REF), program(TARGET.read_text())]
Wq = addr(key(Q), stakes[1]); W2 = addr(key(Q)); other = (C(1, ref(200)), C(1)); H32 = B(h(1) + b"1234")
base = []
for w in (Wq, W2):
    for v in (V0, VT):
        for pl, la in ((0, 0), (1, 0), (0, 2), (2, 2)):
            for sg in ((P,), (h(1), P, h(0xFE)), (P, Q), (h(1), h(2), P)):
                base.append(ctx(C(0, w), outs=[out(addr(key(P)), V0), out(w, v), out(W2, V0, C(2, datum()))], value=v, plain=pl, late=la, signers=sg, r=rnd.choice((rng(), rng(T + 1), rng(T - 5, T)))))
                base.append(ctx(C(1), outs=[out(w, v)], value=v, plain=pl, late=la, signers=sg, r=rng(T + 1, rnd.choice((None, T + 50))), others=rnd.choice(((), (other,)))))
base.append(ctx(C(0, addr(scr(S))), outs=[out(addr(scr(S)), V0)])); base.append(ctx(C(0, addr(key(P))), outs=[out(addr(key(P)), V0)]))
def paths(d, at=()):
    yield at, d
    if d.k == "C":
        for i, x in enumerate(d.v[1]): yield from paths(x, at + (i,))
    elif d.k == "L":
        for i, x in enumerate(d.v): yield from paths(x, at + (i,))
    elif d.k == "M":
        for i, (a, b) in enumerate(d.v): yield from paths(a, at + (i, "k")); yield from paths(b, at + (i, "v"))
def put(d, at, new):
    if not at: return new
    i = at[0]
    if d.k == "C": f = list(d.v[1]); f[i] = put(f[i], at[1:], new); return D("C", (d.v[0], f))
    if d.k == "L": f = list(d.v); f[i] = put(f[i], at[1:], new); return D("L", f)
    f = list(d.v); a, b = f[i]; f[i] = (put(a, at[2:], new), b) if at[1] == "k" else (a, put(b, at[2:], new)); return D("M", f)
def edit(d, pool):
    r = rnd.random(); k = d.k
    if r < .25: return rnd.choice(pool)
    if k == "C":
        t, f = d.v; f = list(f); q = rnd.randrange(5)
        if q == 0: t = rnd.choice((0, 1, 2, 3, 7, 128))
        elif q == 1 and f: f.pop(rnd.randrange(len(f)))
        elif q == 2: f.insert(rnd.randrange(len(f) + 1), rnd.choice(pool))
        elif q == 3 and len(f) > 1: i, j = rnd.sample(range(len(f)), 2); f[i], f[j] = f[j], f[i]
        else: f = f + [rnd.choice((C(1), C(0), I(0)))]
        return D("C", (t, f))
    if k in "LM":
        f = list(d.v); q = rnd.randrange(4)
        if q == 0 and f: f.pop(rnd.randrange(len(f)))
        elif q == 1 and f: f.insert(rnd.randrange(len(f) + 1), rnd.choice(f))
        elif q == 2 and len(f) > 1: rnd.shuffle(f)
        else: f.append(rnd.choice(pool) if k == "L" else (rnd.choice(pool), rnd.choice(pool)))
        return D(k, f)
    if k == "I": return I(rnd.choice((d.v - 1, d.v + 1, -d.v, 0, 2**64, -2**70, T, T + 1)))
    return B(rnd.choice((P, Q, OWN, S, b"", d.v[:-1], d.v + b"\0")))
n = acc = real = 0; diffs = collections.Counter(); ex = {}; seen = set()
while n < N:
    c = rnd.choice(base); ed = []
    for _ in range(rnd.choice((1, 1, 1, 2, 2, 3))):
        ps_ = list(paths(c)); pool = [x for _, x in rnd.sample(ps_, min(len(ps_), 12))] + [C(0), C(1), I(0), L(), M()]
        at, d = rnd.choice(ps_); new = edit(d, pool); ed.append((at, repr(d)[:90], repr(new)[:90])); c = put(c, at, new)
    k = hash(cbor(c))
    if k in seen: continue
    seen.add(k); n += 1; a = [ans(p, c) not in (None, -1) for p in ps]; acc += a[0]
    if a[0] != a[1]:
        try: legal = c.v[1][0].v[1][7].v[1][0].v[1][1:] == [C(1)]
        except Exception: legal = False
        real += legal
        w = ("theirs accepts" if a[0] else "theirs refuses", tuple(sorted({".".join(map(str, e[0][:6])) for e in ed}))); diffs[w] += 1; ex.setdefault(w, ed)
print(f"seed {SEED}: {n} edited contexts, {acc} accepted by theirs, {sum(diffs.values())} differences, {real} of them where the lower bound is closed as the ledger always makes it")
one = [(w, m) for w, m in diffs.items() if len(w[1]) == 1]
for w, m in sorted(one, key=lambda x: -x[1]): print("  ", m, w, ex[w])
print("with two or three edits:", sum(m for w, m in diffs.items() if len(w[1]) > 1))
for w, m in sorted(diffs.items(), key=lambda x: -x[1]):
    if len(w[1]) > 1: print("  ", m, w)
