"""Exhaustive by exact bits: every term over the LOCK alone (its resolved output w, its value v, and what is already in scope) whose result
ignores the tokens and depends on the ADA. Not tied to any one comparison. Also: Values with no ADA and at least the lock's tokens.
usage: neutral.py CONTEXT BITS SECONDS"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "n1-exotic"))
argv, sys.argv = list(sys.argv), ["x"]
from lovenum import unV, Vd, union, contains, cbor, val, dt, T, nz, FAIL
ADAS = (100, 7000, 101); KEYS = [(a, i) for a in ADAS for i in range(len(T))]; N = len(KEYS)
VD = tuple(dt(val(a, *T[i])) for a, i in KEYS); B_ = lambda c: ("B", bytes([c]) * 28); C = lambda i, *f: ("C", i, tuple(f))
CT = C(0, C(1, B_(92)), C(1)); DAT = C(0, B_(1), ("I", 1800))
W_ = tuple(C(0, CT, v, C(2, DAT), C(1)) for v in VD); REF = C(0, ("B", b"\x05" * 32), ("I", 0)); PUR = C(1, REF, C(0, DAT))
def cst(x): return (x,) * N
F0 = lambda x: x[2][0] if x[0] == "C" and x[2] else FAIL
F1 = lambda x: x[2][1] if x[0] == "C" and len(x[2]) > 1 else FAIL
U = [("unValueData", 11, "D", "V", unV), ("valueData", 11, "V", "D", Vd), ("unMapData", 11, "D", "LP", lambda x: x[1] if x[0] == "M" else FAIL), ("mapData", 11, "LP", "D", lambda x: ("M", x)),
 ("unListData", 11, "D", "LD", lambda x: x[1] if x[0] == "L" else FAIL), ("listData", 11, "LD", "D", lambda x: ("L", x)), ("unIData", 11, "D", "I", lambda x: x[1] if x[0] == "I" else FAIL),
 ("unBData", 11, "D", "B", lambda x: x[1] if x[0] == "B" else FAIL), ("iData", 11, "I", "D", lambda x: ("I", x)), ("bData", 11, "B", "D", lambda x: ("B", x)), ("serialiseData", 11, "D", "B", cbor),
 ("headList", 15, "LP", "P", lambda x: x[0] if x else FAIL), ("headList", 15, "LD", "D", lambda x: x[0] if x else FAIL), ("tailList", 15, "LP", "LP", lambda x: x[1:] if x else FAIL),
 ("tailList", 15, "LD", "LD", lambda x: x[1:] if x else FAIL), ("fstPair", 19, "P", "D", lambda x: x[0]), ("sndPair", 19, "P", "D", lambda x: x[1]), ("f0", 12, "D", "D", F0), ("f1", 12, "D", "D", F1),
 ("ff", 28, "D", "D", lambda x: FAIL if F0(x) is FAIL else F0(F0(x))), ("fields", 34, "D", "LD", lambda x: x[2] if x[0] == "C" else FAIL), ("lengthOfByteString", 11, "B", "I", len),
 ("case P (\\ _ v v) as", 27 - 4, "P", "D", lambda x: x[1]), ("case P (\\ k _ k) as", 27 - 4, "P", "D", lambda x: x[0]), ("case L (\\ h _ h) as", 27 - 4, "LP", "P", lambda x: x[0] if x else FAIL)]
def ins(a, b, n, v): 
    d = dict(v[1]); d[a, b] = n; return nz(d)
W2 = [("unionValue", 11, "V", "V", "V", union), ("scaleValue", 11, "I", "V", "V", lambda n, v: nz({k: q * n for k, q in v[1]})), ("mkPairData", 11, "D", "D", "P", lambda a, b: (a, b)),
 ("mkCons", 15, "P", "LP", "LP", lambda h, t: (h, *t)), ("mkCons", 15, "D", "LD", "LD", lambda h, t: (h, *t)), ("dropList", 15, "I", "LP", "LP", lambda n, l: l[max(n, 0):]), ("dropList", 15, "I", "LD", "LD", lambda n, l: l[max(n, 0):]),
 ("constrData", 11, "I", "LD", "D", lambda n, l: ("C", n, tuple(l)) if 0 <= n < 99 else FAIL), ("subtractInteger", 11, "I", "I", "I", lambda a, b: a - b), ("addInteger", 11, "I", "I", "I", lambda a, b: a + b), ("multiplyInteger", 11, "I", "I", "I", lambda a, b: a * b),
 ("appendByteString", 11, "B", "B", "B", lambda a, b: a + b if len(a + b) < 4000 else FAIL)]
opened = lambda name, L: [("h" + name, "P", tuple(x[1][0] for x in L), 12), ("t" + name, "LP", tuple(x[1][1:] for x in L), 12)]
base = [("w", "D", W_, 12), ("purpose", "D", cst(PUR), 12), ("datum", "D", cst(DAT), 12), ("zero", "I", cst(0), 12), ("nil", "LD", cst(()), 12), ("0", "I", cst(0), 18), ("1", "I", cst(1), 18), ("-1", "I", cst(-1), 18), ("2", "I", cst(2), 18),
 ("$", "B", cst(b""), 19), ("[mkNilPairData unit]", "LP", cst(()), 25), ("[mkNilData unit]", "LD", cst(()), 25)]
MAPS = tuple(x[1][0][1] for x in VD)
CTX = {"plain": (base, 0), "value-bound": (base + [("v", "D", VD, 12)], 0), "map-opened": (base + [("v", "D", VD, 12)] + opened("", VD), 41 - 12),
 "pair-opened": (base + [("v", "D", VD, 12)] + opened("", VD) + [("k", "D", tuple(x[1][0][0] for x in VD), 12), ("m", "D", MAPS, 12)], 41 - 12 + 26),
 "Value-bound": (base + [("v", "D", VD, 12), ("V", "V", tuple(map(unV, VD)), 12)], 0), "empty-bound": (base + [("e", "B", cst(b""), 12), ("v", "D", VD, 12)], 0)}
def neutral(vals):
    if FAIL in vals: return False
    g = {}
    for (a, i), x in zip(KEYS, vals):
        if g.setdefault(a, x) != x: return False
    return len(set(g.values())) == len(ADAS)
def tokens_only(vals):
    return all(x is not FAIL and dict(x[1]).get((b"", b""), 0) == 0 and all(dict(x[1]).get(k, 0) >= q for k, q in V[1] if k != (b"", b"")) for x, V in zip(vals, VV))
VV = tuple(map(unV, VD))
def run(ctx, budget, secs):
    vs, pay = CTX[ctx]; by = {}; seen = set(); t0 = time.time(); hits = []; n = 0
    def add(ty, v, c, why):
        nonlocal n
        n += 1
        if all(x is FAIL for x in v) or (ty == "B" and max(len(x) for x in v if x is not FAIL) > 5000) or (ty == "I" and max(abs(x) for x in v if x is not FAIL) > 10**15): return
        k = (ty, v)
        if k in seen: return
        seen.add(k); by.setdefault((ty, c), []).append((v, why))
        if neutral(v): hits.append((c + pay, ty, why))
        elif ty == "V" and tokens_only(v): hits.append((c + pay, "V tokens only", why))
    app = lambda f, xs: FAIL if any(x is FAIL for x in xs) else f(*xs)
    for c in range(12, budget - pay + 1):
        for nm, ty, v, b in vs:
            if b == c: add(ty, v, c, nm)
        for nm, b, a, r, f in U:
            for v, w in by.get((a, c - b - 4), ()): add(r, tuple(FAIL if x is FAIL else f(x) for x in v), c, f"[{nm} {w}]")
        for nm, b, a1, a2, r, f in W2:
            left = c - b - 8
            for c1 in range(12, left - 11):
                for v, w in by.get((a1, c1), ()):
                    for u, z in by.get((a2, left - c1), ()): add(r, tuple(app(f, p) for p in zip(v, u)), c, f"[{nm} {w} {z}]")
            if time.time() - t0 > secs: return hits, c - 1 + pay, len(seen), n, False
        for ins_ in (0, 1):
            left = c - 11 - (16 if ins_ else 12)
            for c1 in range(12, left):
                for v, w in by.get(("B", c1), ()):
                    for c2 in range(12, left - c1):
                        for u, z in by.get(("B", c2), ()):
                            r_ = left - c1 - c2
                            if not ins_:
                                for x, y in by.get(("V", r_), ()): add("I", tuple(app(lambda p, q, V: dict(V[1]).get((p, q), 0), t) for t in zip(v, u, x)), c, f"[lookupCoin {w} {z} {y}]")
                            else:
                                for c3 in range(12, r_ - 11):
                                    for i, j in by.get(("I", c3), ()):
                                        for x, y in by.get(("V", r_ - c3), ()): add("V", tuple(app(ins, t) for t in zip(v, u, i, x)), c, f"[insertCoin {w} {z} {j} {y}]")
            if time.time() - t0 > secs: return hits, c - 1 + pay, len(seen), n, False
    return hits, budget, len(seen), n, True
if __name__ == "__main__":
    for ctx in (CTX if argv[1] == "all" else argv[1].split(",")):
        h, c, k, n, full = run(ctx, int(argv[2]), float(argv[3])); print(f"== {ctx}: {'complete' if full else 'STOPPED, complete'} to {c} bits (context paid in), {k} classes, {n} terms", flush=True)
        best = {}
        for b, ty, why in h: best.setdefault(ty, []).append((b, why))
        for ty, xs in best.items():
            for b, why in xs[:3]: print(f"   {ty:14} {b} bits  {why}")
