"""The cheapest straight-line `secret` program, exactly, by dynamic programming. No helpers or loops: for run cost they never pay, because
writing a helper out, or unrolling a loop, only removes steps.
A goal is: under the names we hold, with these values waiting as arguments, evaluate to V. Values are followed on the path where the word is right.
Usage: floor.py WEIGHT_PER_BIT   0: run cost only (bits break ties); 5.5: the ordinary price. """
import sys
from functools import lru_cache
sys.setrecursionlimit(5000)
WB = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
STEP = 100*.0577 + 16000*.0000721
r = lambda cpu, mem: cpu*.0000721 + mem*.0577
# values: the way in (c .. L), the word (red rb H), the datum (r .. hb), the answer (b), and small things
SHARED = ["c", "P0", "fs", "L"]; WORD = ["", "red", "rb", "H"]; DATUM = ["", "r", "info", "P1", "f2", "lo", "opt", "P2", "lh", "hD", "hb"]
PARTS = {"P0": ("0", "fs"), "fs": ("tx", "L"), "L": ("red", "r"), "r": ("info", "nil"), "P1": ("1", "f2"), "f2": ("ref", "lo"), "lo": ("opt", "nil"), "P2": ("0", "lh"), "lh": ("hD", "nil")}
PAIRS = {"P0", "P1", "P2"}; LISTS = [k for k in PARTS if k not in PAIRS]
def drop(n, l):
    while n and l != "nil": l = PARTS[l][1]; n -= 1
    return l
B = []   # name, forces, run, arguments, result
for a, b in (("c", "P0"), ("info", "P1"), ("opt", "P2")): B.append(("unConstrData", 0, r(24588, 32), (a,), b))
for l in LISTS: B += [("headList", 1, r(83150, 32), (l,), PARTS[l][0]), ("tailList", 1, r(81663, 32), (l,), PARTS[l][1])]
for l in LISTS:
    for n in range(4): B.append(("dropList", 1, r(116711 + 1957*n, 4), (str(n), l), drop(n, l)))
for p in PAIRS: B += [("fstPair", 2, r(141895, 32), (p,), PARTS[p][0]), ("sndPair", 2, r(141992, 32), (p,), PARTS[p][1])]
for a, b in (("red", "rb"), ("hD", "hb")): B.append(("unBData", 0, r(20142, 32), (a,), b))
B.append(("sha2_256", 0, r(270652 + 22588*2, 4), ("rb",), "H"))
for a in (("H", "hb"), ("hb", "H")): B.append(("equalsByteString", 0, r(28755 + 75*4, 1), a, "b"))
CONST = {"0": 18, "1": 18, "2": 18, "3": 18, "nil": 21}
def cost(steps, bits, run=0.0): return steps*STEP + run + bits*WB
# names held: (shared level, word level, datum level, answer, small constants). Only the furthest along each way matters.
def name(G, v):
    s, w, d, b, k = G
    if v in SHARED: return (max(s, SHARED.index(v)), w, d, b, k)
    if v in WORD: return (s, max(w, WORD.index(v)), d, b, k)
    if v in DATUM: return (s, w, max(d, DATUM.index(v)), b, k)
    if v == "b": return (s, w, d, 1, k)
    if v in CONST and WB: return (s, w, d, b, k | {v})
    return G
def held(G, v):
    s, w, d, b, k = G
    return v == SHARED[s] or v and v in (WORD[w], DATUM[d]) or v == "b" and b or v in k
# What each value is made from: only those are worth opening or naming on the way to it. That makes the recursion end, with no limit needed.
UP = {}
for i, v in enumerate(SHARED): UP[v] = SHARED[:i]
for l in (WORD, DATUM):
    for i, v in enumerate(l[1:], 1): UP[v] = SHARED + l[1:i]
UP["b"] = UP["ok"] = SHARED + WORD[1:] + DATUM[1:]; UP["ok"] = UP["ok"] + ["b"]
def past(G, z, v):
    """z tells us nothing new: something further along is held already"""
    s, w, d, b, k = G
    if z in SHARED and (v in WORD and w or v in DATUM and d): return True
    return z in SHARED and (SHARED.index(z) < s or w and d) or z in WORD and WORD.index(z) < w or z in DATUM and DATUM.index(z) < d
DEEP = 3                                                 # how many values may already be waiting when something is opened
def plain(G, S, v):
    """the same goal without what can't matter to it, so that fewer are worked out"""
    s, w, d, b, k = G
    if v in SHARED or v in ("unit",) or v in CONST: w = d = 0
    if v in WORD: d = 0; s = 0 if w else s
    if v in DATUM: w = 0; s = 0 if d else s
    if v == "unit" or v in CONST: s = 0
    if w and d: s = 0
    return (s, w, d, b if v in ("b", "ok") else 0, k), tuple("_" if x in ("tx", "ref") else x for x in S)
memo = {}; NO = (float("inf"), 0, 0, None, 0.0)
def best(G, S, v):
    """(cost, steps, bits, term, builtins' cost) of the cheapest evaluation to v. v = "ok" is: unit, but only after the comparison"""
    G, S = plain(G, S, v); key = (G, S, v)
    if key in memo:
        if memo[key] is None: raise SystemExit(f'going round in circles at {key}')
        return memo[key]
    memo[key] = None
    top = NO
    def offer(steps, bits, run, term):
        nonlocal top
        c = cost(steps, bits, run)
        if c < top[0] - 1e-9 or c < top[0] + 1e-9 and bits < top[2]: top = (c, steps, bits, term, run)
    if not S:
        if held(G, v): offer(1, 12, 0, v)
        if v in CONST: offer(1, CONST[v], 0, v)
        if v == "unit": offer(1, 10, 0, "unit")
    for n, f, run, args, res in B:                       # a builtin: its last arguments may be the ones waiting
        k = len(args) - len(S)
        if res != v or k < 0 or args[k:] != S or any(a not in UP.get(v, ()) and a not in CONST for a in args) or v in CONST: continue
        xs = [best(G, (), a) for a in args[:k]]
        if all(x[3] for x in xs):
            offer(1 + f + k + sum(x[1] for x in xs), 11 + 4*f + 4*k + sum(x[2] for x in xs), run + sum(x[4] for x in xs), "[" + " ".join(["#" + n] + [x[3] for x in xs]) + "]" if k else "#" + n)
    if S:                                                # name the next one waiting
        x = best(name(G, S[0]), S[1:], v)
        if x[3]: offer(1 + x[1], 4 + x[2], x[4], f"(\\ {S[0]} {x[3]})")
    for p in UP.get(v, ()):
        if past(G, p, v): continue
        x = best(G, (), p)
        if x[3] is None: continue
        if p in PARTS and len(S) < DEEP:                 # open a pair or a list with case
            y = best(G, PARTS[p] + S, v)
            if y[3]: offer(1 + x[1] + y[1], 6 + x[2] + y[2], x[4] + y[4], f"(case {x[3]} {y[3]})")
        if p == "b":                                     # the comparison itself, on a bool
            y = best(G, S, "unit")
            if y[3]: offer(1 + x[1] + y[1], 11 + x[2] + y[2], x[4] + y[4], f"(case {x[3]} error {y[3]})")
        if not S and not held(G, p):                               # give it a name: an application and a lambda
            y = best(name(G, p), S, v)
            if y[3]: offer(2 + x[1] + y[1], 8 + x[2] + y[2], x[4] + y[4], f"[(\\ {p} {y[3]}) {x[3]}]")
    memo[key] = top; return top
if __name__ == "__main__":
    t = best((0, 0, 0, 0, frozenset()), (), "ok"); fix = 3*STEP + r(100, 100)     # the start, \\ c, and handing over the context
    print(f"run {t[1]*STEP + t[4] + fix:.2f}  steps {t[1] + 3}  bits {t[2] + 28}  states {len(memo)}\n(\\ c {t[3]})")
