"""Exhaustive by exact bits: the whole payout key as ONE term over the output o. It must be the output's address when the ADA suffices, and otherwise
Data that can never be a well-formed address (so it can never equal a winner the real contract accepts). Today's body is 122 bits.
usage: keysearch.py CONTEXT BITS SECONDS"""
import sys, time
from neutral import *
import neutral; argv = neutral.argv
A2 = [CT, C(0, C(0, B_(2)), C(1)), C(0, C(0, B_(2)), C(0, C(0, C(0, B_(18)))))]
KEYS2 = [(a, b, i, j, ad) for a, b in ((100, 100), (99, 100), (101, 100), (7000, 100), (3, 100)) for i, j in ((0, 0), (0, 1), (1, 0), (3, 1)) for ad in (0, 2)]
M_ = len(KEYS2); k_ = lambda x: (x,) * M_
OV = tuple(dt(val(a, *T[i])) for a, b, i, j, d in KEYS2); LVD = tuple(dt(val(b, *T[j])) for a, b, i, j, d in KEYS2)
ADR = tuple(A2[k[4]] for k in KEYS2); OUT = tuple(C(0, ad, v, C(0), C(1)) for ad, v in zip(ADR, OV)); OK_ = tuple(a >= b for a, b, *_ in KEYS2)
RED = tuple(C(0, ad) for ad in ADR); OWN = tuple(C(0, CT, v, C(2, DAT), C(1)) for v in LVD); LV = tuple(map(unV, LVD)); LA = tuple(b for _, b, *_ in KEYS2)
STRIP = tuple(("V", (((b"", b""), b),)) for b in LA)
def isaddr(x): return x[0] == "C" and x[1] == 0 and len(x[2]) == 2 and x[2][0][0] == "C" and x[2][0][1] in (0, 1) and len(x[2][0][2]) == 1 and x[2][0][2][0][0] == "B" and x[2][1][0] == "C"
def good(v): return all(x is not FAIL and (x == ad if ok else x[0] in "CMLBI" and not isaddr(x)) for x, ad, ok in zip(v, ADR, OK_))
ada = lambda V: dict(V[1]).get((b"", b""), 0)
common = [("o", "D", OUT, 12), ("red", "D", RED, 12), ("datum", "D", k_(DAT), 12), ("purpose", "D", k_(PUR), 12), ("zero", "I", k_(0), 12), ("nil", "LD", k_(()), 12), ("0", "I", k_(0), 18), ("1", "I", k_(1), 18), ("-1", "I", k_(-1), 18),
 ("true", "b", k_(True), 11), ("false", "b", k_(False), 11), ("$", "B", k_(b""), 19)]
CX = {"funded+ada": (common, [("ada", 12, "V", "I", ada)], "le"), "int+ada": (common + [("n", "I", LA, 12)], [("ada", 12, "V", "I", ada)], None),
      "strip": (common + [("locked", "V", STRIP, 12)], [], None), "own+ada": (common + [("own", "D", OWN, 12)], [("ada", 12, "V", "I", ada)], None),
      "lov+funded": (common, [("lov", 12, "D", "I", lambda x: ada(unV(x[2][1])) if x[0] == "C" and len(x[2]) > 1 and unV(x[2][1]) else FAIL)], "le"),
      "whole lock value": (common + [("lv", "V", LV, 12)], [("ada", 12, "V", "I", ada)], None)}
UU = [u for u in U if u[0] not in ("ff", "serialiseData", "lengthOfByteString", "appendByteString")]
B2 = W2 + [("lessThanEqualsInteger", 11, "I", "I", "b", lambda a, b: a <= b), ("lessThanInteger", 11, "I", "I", "b", lambda a, b: a < b), ("valueContains", 11, "V", "V", "b", contains), ("equalsData", 11, "D", "D", "b", lambda a, b: a == b),
 ("equalsInteger", 11, "I", "I", "b", lambda a, b: a == b), ("default head", 15, "LD", "D", "D", lambda l, d: l[0] if l else d), ("default tail", 15, "LD", "LD", "LD", lambda l, d: l[1:] if l else d)]
B2 = [w for w in B2 if w[0] not in ("appendByteString", "multiplyInteger")]
def run2(ctx, budget, secs):
    vs, ex, le = CX[ctx]; us = UU + ex; by = {}; seen = set(); t0 = time.time(); hits = []; n = 0; done = 12
    def add(ty, v, c, why):
        nonlocal n
        n += 1
        k = (ty, v)
        if k in seen or all(x is FAIL for x in v): return
        if ty == "I" and max(abs(x) for x in v if x is not FAIL) > 10**6: return
        seen.add(k); by.setdefault((ty, c), []).append((v, why))
        if ty == "D" and good(v): hits.append((c, why))
    for c in range(11, budget + 1):
        for nm, ty, v, b in vs:
            if b == c: add(ty, v, c, nm)
        for nm, b, a, r_, f in us:
            for v, w in by.get((a, c - b - 4), ()): add(r_, tuple(FAIL if x is FAIL else f(x) for x in v), c, f"[{nm} {w}]")
        if le:
            for v, w in by.get(("I", c - 16), ()): add("b", tuple(FAIL if x is FAIL else l <= x for l, x in zip(LA, v)), c, f"[funded {w}]")
        for nm, b, a1, a2, r_, f in B2:
            left = c - b - 8
            for c1 in range(11, left - 10):
                X, Y = by.get((a1, c1)), by.get((a2, left - c1))
                if X and Y:
                    for v, w in X:
                        for u, z in Y: add(r_, tuple(FAIL if p is FAIL or q is FAIL else f(p, q) for p, q in zip(v, u)), c, f"[{nm} {w} {z}]")
        for c0 in range(12, c - 7 - 21):                                   # case BOOL false-branch true-branch, lazy
            for v, w in by.get(("b", c0), ()):
                if len(set(v)) < 2: continue
                for ty in ("D", "V", "I", "LD", "LP", "P"):
                    left = c - 7 - c0
                    for c1 in range(12, left - 11):
                        X, Y = by.get((ty, c1)), by.get((ty, left - c1))
                        if X and Y:
                            for a, p in X:
                                for b, q in Y: add(ty, tuple(FAIL if s is FAIL else (y if s else x) for s, x, y in zip(v, a, b)), c, f"(case {w} {p} {q})")
                if time.time() - t0 > secs: return hits, done, len(seen), n, False
        done = c
    return hits, budget, len(seen), n, True
if __name__ == "__main__":
    for ctx in (CX if argv[1] == "all" else argv[1].split(",")):
        h, c, k, n, full = run2(ctx, int(argv[2]), float(argv[3])); print(f"== {ctx}: {'complete' if full else 'STOPPED, complete'} to {c} bits, {k} classes, {n} terms", flush=True)
        for b, why in h[:4]: print("  ", b, "bits ", why)
