"""Exhaustive bottom-up search, up to a bit budget, for an exact test ADA(o) >= ADA(l) from the two value Data d (output) and l (lock).
Terms with the same results on every test pair are merged (cheapest kept). Costs are exact flat bits, `$` at its cheapest (19, a lower bound).
Variables cost 12. `opened` contexts pay for a case that destructures a map or its head pair and then use the parts as variables."""
import sys, time, itertools
FAIL = None
def dt(v): return ("M", tuple((("B", p), ("M", tuple((("B", n), ("I", q)) for n, q in ts))) for p, ts in v))
P, Q = b"\xab" * 28, b"\xcd" * 28
def val(a, *t): return [(b"", [(b"", a)]), *t]
T = [(), ((P, [(b"t", 5)]),), ((P, [(b"t", 7)]),), ((P, [(b"t", 5)]), (Q, [(b"", 9)])), ((Q, [(b"", 3), (b"z", 1)]),)]
A = 100
PAIRS = [(a, i, b, j) for a, b in ((100, 100), (99, 100), (101, 100), (2, 7), (7000, 100), (100, 7000)) for i, j in ((0, 0), (0, 1), (1, 0), (2, 1), (1, 3), (4, 3), (3, 4))]
O = tuple(dt(val(a, *T[i])) for a, i, b, j in PAIRS); L = tuple(dt(val(b, *T[j])) for a, i, b, j in PAIRS); WANT = tuple(a >= b for a, _, b, _ in PAIRS)
N = len(PAIRS)
# runtime types: Data tuple tagged; Value = ('V', frozenset items); lists ('l', kind, items); pair ('p', a, b); int; bytes; bool; unit ()
def unV(x):
    if x[0] != "M": return FAIL
    r = {}; prev = None
    for k, m in x[1]:
        if k[0] != "B" or m[0] != "M" or len(k[1]) > 32 or not m[1] or (prev is not None and k[1] <= prev): return FAIL
        prev = k[1]; p2 = None
        for t, q in m[1]:
            if t[0] != "B" or q[0] != "I" or q[1] == 0 or len(t[1]) > 32 or (p2 is not None and t[1] <= p2): return FAIL
            p2 = t[1]; r[k[1], t[1]] = q[1]
    return ("V", tuple(sorted(r.items())))
def Vd(x):
    o = {}
    for (p, n), q in x[1]: o.setdefault(p, []).append((("B", n), ("I", q)))
    return ("M", tuple((("B", p), ("M", tuple(ts))) for p, ts in o.items()))
def nz(d): return ("V", tuple(sorted((k, q) for k, q in d.items() if q)))
def union(a, b):
    d = dict(a[1])
    for k, q in b[1]: d[k] = d.get(k, 0) + q
    return nz(d)
def contains(a, b):
    if any(q < 0 for _, q in a[1] + b[1]): return FAIL
    d = dict(a[1]); return all(d.get(k, 0) >= q for k, q in b[1])
def cbor(d):
    def h(n, m): 
        if n < 24: return bytes([m << 5 | n])
        for i, s in enumerate((1, 2, 4, 8)):
            if n < 1 << 8 * s: return bytes([m << 5 | 24 + i]) + n.to_bytes(s, "big")
    if d[0] == "I": return h(d[1], 0) if 0 <= d[1] < 2**64 else h(-1 - d[1], 1) if -2**64 <= d[1] < 0 else b"big"
    if d[0] == "B": return h(len(d[1]), 2) + d[1]
    if d[0] == "M": return h(len(d[1]), 5) + b"".join(cbor(a) + cbor(b) for a, b in d[1])
    if d[0] == "L": return b"\x9f" + b"".join(map(cbor, d[1])) + b"\xff"
    return b"\xd8" + bytes([121 + d[1]]) + b"\x9f" + b"".join(map(cbor, d[2])) + b"\xff"
# (name, bits incl. forces, arg types, result type, fn). types: D V LD LP P I B b u S(serialised bytes = B)
def isM(x): return x[0] == "M"
U = [("unValueData", 11, "D", "V", unV), ("valueData", 11, "V", "D", Vd), ("unMapData", 11, "D", "LP", lambda x: x[1] if x[0] == "M" else FAIL),
     ("mapData", 11, "LP", "D", lambda x: ("M", x)), ("unListData", 11, "D", "LD", lambda x: x[1] if x[0] == "L" else FAIL), ("listData", 11, "LD", "D", lambda x: ("L", x)),
     ("unIData", 11, "D", "I", lambda x: x[1] if x[0] == "I" else FAIL), ("unBData", 11, "D", "B", lambda x: x[1] if x[0] == "B" else FAIL), ("iData", 11, "I", "D", lambda x: ("I", x)), ("bData", 11, "B", "D", lambda x: ("B", x)),
     ("serialiseData", 11, "D", "B", cbor), ("headList", 15, "LP", "P", lambda x: x[0] if x else FAIL), ("headList", 15, "LD", "D", lambda x: x[0] if x else FAIL),
     ("tailList", 15, "LP", "LP", lambda x: x[1:] if x else FAIL), ("tailList", 15, "LD", "LD", lambda x: x[1:] if x else FAIL), ("nullList", 15, "LP", "b", lambda x: not x),
     ("fstPair", 19, "P", "D", lambda x: x[0]), ("sndPair", 19, "P", "D", lambda x: x[1]), ("lengthOfArray.listToArray", 34, "LP", "I", len), ("lengthOfByteString", 11, "B", "I", len),
     ("byteStringToInteger t", 26, "B", "I", lambda x: int.from_bytes(x, "big")), ("findFirstSetBit", 11, "B", "I", lambda x: -1 if not any(x) else next(i for i in range(8 * len(x)) if x[-1 - i // 8] >> i % 8 & 1)),
     ("countSetBits", 11, "B", "I", lambda x: sum(c.bit_count() for c in x)), ("unConstrData", 11, "D", "?", None)]
lte = lambda a, b: a <= b
def idiv(a, b): return a // b if b else FAIL
W = [("unionValue", 11, "V", "V", "V", union), ("valueContains", 11, "V", "V", "b", contains), ("scaleValue", 11, "I", "V", "V", lambda n, v: nz({k: n * q for k, q in v[1]})),
     ("mkCons", 15, "P", "LP", "LP", lambda a, l: (a, *l)), ("mkCons", 15, "D", "LD", "LD", lambda a, l: (a, *l)), ("dropList", 15, "I", "LP", "LP", lambda n, l: l[max(n, 0):]),
     ("mkPairData", 11, "D", "D", "P", lambda a, b: (a, b)), ("equalsData", 11, "D", "D", "b", lambda a, b: a == b), ("lessThanEqualsInteger", 11, "I", "I", "b", lte), ("equalsInteger", 11, "I", "I", "b", lambda a, b: a == b),
     ("subtractInteger", 11, "I", "I", "I", lambda a, b: a - b), ("addInteger", 11, "I", "I", "I", lambda a, b: a + b), ("divideInteger", 11, "I", "I", "I", idiv), ("quotientInteger", 11, "I", "I", "I", lambda a, b: (abs(a) // abs(b)) * (1 if (a < 0) == (b < 0) else -1) if b else FAIL),
     ("lessThanEqualsByteString", 11, "B", "B", "b", lte), ("equalsByteString", 11, "B", "B", "b", lambda a, b: a == b), ("dropBytes(slice n huge)", 29, "I", "B", "B", lambda n, b: b[max(n, 0):]), ("appendByteString", 11, "B", "B", "B", lambda a, b: a + b)]
def search(vars_, budget, cap=400000, secs=60, U=U, N=N, WANT=WANT, ret=None, hit=None):
    """vars_: [(name, type, tuple of values, bits)]"""
    t0 = time.time(); by = {}; seen = {}; found = {}; exact = True
    def add(ty, val, c, why):
        nonlocal exact
        if all(x is FAIL for x in val): return
        k = (ty, val)
        if k in seen: return
        seen[k] = c; by.setdefault((ty, c), []).append((val, why))
        if hit:
            if hit(ty, val, why): found.setdefault(c, why)
            return
        if ty == "b" and (val == WANT or tuple(None if x is None else not x for x in val) == WANT): found.setdefault(c, why)
        if ty == "I" and set(val) <= {0, 1} and (tuple(map(bool, val)) == WANT or tuple(not x for x in val) == WANT): found.setdefault(c, why)
        if ty in ("LP", "LD") and None not in val and tuple(not x for x in val) in (WANT, tuple(not w for w in WANT)): found.setdefault(c + 8, "nil/cons " + why)
    if ret is not None: ret.append(by)
    init = [*vars_, ("0", "I", (0,) * N, 18), ("1", "I", (1,) * N, 18), ("-1", "I", (-1,) * N, 18), ("2", "I", (2,) * N, 18), ("$", "B", (b"",) * N, 19), ("mkNilPairData unit", "LP", ((),) * N, 25), ("mkNilData unit", "LD", ((),) * N, 25)]
    types = {}
    for c in range(12, budget + 1):
        for n, ty, v, b in init:
            if b == c: add(ty, v, c, n)
        for n, b, a, r, f in U:
            if f is None: continue
            for v, w in by.get((a, c - b - 4), ()): add(r, tuple(FAIL if x is FAIL else f(x) for x in v), c, f"[{n} {w}]")
        for n, b, a1, a2, r, f in W:
            left = c - b - 8
            for c1 in range(12, left - 11):
                X = by.get((a1, c1))
                if not X: continue
                Y = by.get((a2, left - c1))
                if not Y: continue
                for v, w in X:
                    for u, z in Y: add(r, tuple(FAIL if x is FAIL or y is FAIL else f(x, y) for x, y in zip(v, u)), c, f"[{n} {w} {z}]")
        # lookupCoin / insertCoin with bytes keys
        left = c - 11 - 12
        for c1 in range(12, left):
            for v, w in by.get(("B", c1), ()):
                for c2 in range(12, left - c1 - 11):
                    for u, z in by.get(("B", c2), ()):
                        for x, y in by.get(("V", left - c1 - c2), ()):
                            add("I", tuple(FAIL if None in (p, q, r) else dict(r[1]).get((p, q), 0) for p, q, r in zip(v, u, x)), c, f"[lookupCoin {w} {z} {y}]")
        if len(seen) > cap or time.time() - t0 > secs: return found, c, len(seen), False
    return found, budget, len(seen), True
def parts(X, name):
    """after (case [unMapData X] (\\ h t BODY)): h, t; 14 + 4 + 11 more bits plus the variable X"""
    return [("h" + name, "P", tuple(x[1][0] for x in X), 12), ("t" + name, "LP", tuple(x[1][1:] for x in X), 12)]
def inner(X, name):
    return [("m" + name, "D", tuple(x[1][0][1] for x in X), 12), ("k" + name, "D", tuple(x[1][0][0] for x in X), 12)]
if __name__ == "__main__":
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 130; S = float(sys.argv[2]) if len(sys.argv) > 2 else 40
    base = [("o", "D", O, 12), ("l", "D", L, 12), ("zero", "I", (0,) * N, 12), ("nil", "LD", ((),) * N, 12)]; op = 14 + 15 + 12; pr = 14 + 12
    for name, vs, pay in [("plain", base, 0), ("lock map opened", base + parts(L, "l"), op), ("out map opened", base + parts(O, "o"), op), ("both opened", base + parts(L, "l") + parts(O, "o"), 2 * op),
                          ("lock map and its first pair opened", base + parts(L, "l") + inner(L, "l"), op + pr), ("out map and its first pair opened", base + parts(O, "o") + inner(O, "o"), op + pr),
                          ("lock value once unValued, let", base + [("vl", "V", tuple(map(unV, L)), 12)], 8 + 27), ("empty string let", base + [("e", "B", (b"",) * N, 12)], 27)]:
        f, c, n, full = search(vs, B - pay, secs=S)
        print(f"{name}: searched {'all' if full else 'PARTLY'} up to {c + pay} bits, {n} classes; exact tests:", {k + pay: v for k, v in sorted(f.items())[:3]} or "none", flush=True)
