"""Cheapest test that refuses an award to the poster's own KEY credential and nothing else (a script address with the same hash is fine), given
a = winner's address (in a refund: the purpose), p = the poster found among the signers, zero, nil (list of data), one = tag of the purpose is not free (18 bits)."""
from lovenum import *
C = lambda i, *f: ("C", i, tuple(f)); B_ = lambda c: ("B", bytes([c]) * 28)
cases = []
for p, q in ((1, 2), (2, 1), (7, 3)):
    for stake in (C(1), C(0, C(0, C(0, B_(9))))):
        for cr, ok in ((C(0, B_(p)), False), (C(0, B_(q)), True), (C(1, B_(p)), True), (C(1, B_(q)), True)): cases.append((C(0, cr, stake), B_(p), ok))
    cases.append((C(1, C(0, ("B", bytes([5]) * 32), ("I", 1)), C(0, C(0, B_(p), ("I", 5)))), B_(p), True))
A_ = tuple(c[0] for c in cases); PP = tuple(c[1] for c in cases); OKS = [c[2] for c in cases]; M = len(cases)
f0 = lambda x: x[2][0] if x[0] == "C" and x[2] else FAIL
f1 = lambda x: x[2][1] if x[0] == "C" and len(x[2]) > 1 else FAIL
isC = lambda f: lambda x: f(x) if x[0] == "C" else FAIL
U2 = [u for u in U if u[4]] + [("f0", 12, "D", "D", f0), ("f1", 12, "D", "D", f1), ("tag of", 34, "D", "I", isC(lambda x: x[1])), ("fields (snd)", 34, "D", "LD", isC(lambda x: x[2])),
      ("fields dropped by tag", 32, "D", "LD", isC(lambda x: x[2][x[1]:])), ("pair of", 11, "D", "PI", isC(lambda x: (x[1], x[2])))]
W.append(("constrData", 11, "I", "LD", "D", lambda n, l: ("C", n, tuple(l)) if 0 <= n < 7 else FAIL)); W.append(("dropList", 15, "I", "LD", "LD", lambda n, l: l[max(n, 0):]))
W.append(("indexArray.listToArray", 34, "LD", "I", "D", lambda l, n: l[n] if 0 <= n < len(l) else FAIL)); W.append(("default head (case l (\\ h _ h) d)", 19, "LD", "D", "D", lambda l, d: l[0] if l else d))
def hit(ty, val, why):
    cls = lambda v: ("F" if v is FAIL else v if ty == "b" or (ty == "I" and -1 < v < 3) else bool(v) if ty in ("LD", "LP") else "?")
    g = {cls(v) for v, k in zip(val, OKS) if k}; b = {cls(v) for v, k in zip(val, OKS) if not k}
    return len(g) == 1 and not g & b and "F" not in g and "?" not in g
base = [("a", "D", A_, 12), ("p", "D", PP, 12), ("zero", "I", (0,) * M, 12), ("nil", "LD", ((),) * M, 12)]
cr = tuple(map(f0, A_)); op = [("t", "I", tuple(x[1] for x in cr), 12), ("fs", "LD", tuple(x[2] for x in cr), 12)]
b = int(sys.argv[1])
import lovenum
for name, vs, pay in (("plain", base, 0), ("credential opened by a case", base + op, 6 + 15 + 16 + 12 + 8), ("credential bound by a let", base + [("c", "D", cr, 12)], 8 + 28)):
    f, c, n, full = search(vs, b - pay, secs=60, U=U2, N=M, WANT=None, hit=hit); print(name, "all" if full else "PARTLY", "up to", c + pay, "bits,", n, "classes:", {k + pay: v for k, v in sorted(f.items())[:3]} or "none")
D_ = tuple(C(0, p, ("I", 5)) for p in PP); T_ = tuple(1 if a[1] == 1 else 0 for a in A_)
vs = base + [("datum", "D", D_, 12), ("tag", "I", T_, 12), ("fields", "LD", tuple(() if t else (a,) for a, t in zip(A_, T_)), 12)]
f, c, n, full = search(vs, b, secs=100, U=U2, N=M, WANT=None, hit=hit); print("with datum, tag, fields", "all" if full else "PARTLY", "up to", c, "bits,", n, "classes:", f)
