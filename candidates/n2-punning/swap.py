"""Exhaustive operand punning: put every in-scope value v, [v w] and unbound builtin in the place of every subterm, keep what still answers like
the real contract. swap.py FILE MAXDELTA [seconds] : replacement may be at most MAXDELTA bits larger than what it replaces."""
import sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[2]
for d in ("candidates/auto", "lab", "candidates/n1-tools"): sys.path.insert(0, str(R / d))
import core, cost, uplc
SMALL = {"unit": 10, "bool": 11, "int": 18, "bytes": 27}
def size(t):
    k = t[0]
    if k == "v": return 12
    if k == "l": return 4 + size(t[2])
    if k == "a": return 4 + size(t[1]) + size(t[2])
    if k == "b": return 11 + 4 * uplc.FORCES.get(t[1], 0)
    if k == "e": return 4
    if k == "c": return 6 + size(t[1]) + sum(1 + size(b) for b in t[2]) - 1 + 0
    return SMALL.get(t[1], 20)
def places(t, env=(), put=lambda x: x):
    yield t, env, put
    k = t[0]
    if k == "l": yield from places(t[2], (*env, t[1]), lambda x: put(("l", t[1], x)))
    if k == "a":
        yield from places(t[1], env, lambda x: put(("a", x, t[2]))); yield from places(t[2], env, lambda x: put(("a", t[1], x)))
    if k == "c":
        yield from places(t[1], env, lambda x: put(("c", x, t[2])))
        for i, b in enumerate(t[2]): yield from places(b, env, lambda x, i=i: put(("c", t[1], (*t[2][:i], x, *t[2][i + 1:]))))
def free(t, b=()):
    k = t[0]
    if k == "v": return set() if t[1] in b else {t[1]}
    if k == "l": return free(t[2], (*b, t[1]))
    if k == "a": return free(t[1], b) | free(t[2], b)
    if k == "c": return free(t[1], b).union(*(free(x, b) for x in t[2]))
    return set()
def script_pay():  # award to a script whose hash bytes are the poster's key, and its unpaid twin
    from ctx import C, ref, datum, out, context, h28, ADA
    own, d = ref(5), datum(); r = []
    for st in (C(1), C(0, C(0, C(0, h28(0x12))))):
        w = C(0, C(1, h28(1)), st)
        for n in (100, 99): r.append([core.mk(context([(own, out("contract", 100 * ADA, d))], [C(0, w, ctx.value(n * ADA), C(0), C(1))], ["poster"], C(0, w), own, d))])
    return [(x, core.allowed(core.REAL, x)) for x in r]
import ctx
def main(path, maxd, secs=280):
    t = core.named(cost.load(path)); suite = script_pay() + list(core.suite(2500, 11)); t0 = time.time(); tried = 0; found = []
    order = list(range(len(suite)))
    P = [p for p in places(t)]; done = 0; own = [(size(x), x, free(x)) for x in dict.fromkeys(p[0] for p in P)]; whole = '--own' in sys.argv
    for old, env, put in P:
        if time.time() - t0 > secs: print("time limit"); break
        done += 1; room = size(old) + maxd; names = list(dict.fromkeys(env)); cand = []
        if room >= 12: cand += [("v", n) for n in names]
        if room >= 28: cand += [("a", ("v", a), ("v", b)) for a in names for b in names]
        for b in ("equalsData", "unConstrData", "unIData", "unListData", "unBData", "listData", "mkCons", "tailList", "headList", "dropList"):
            if room >= size(("b", b)): cand.append(("b", b))
        for c in (("k", "unit", ()), ("k", "bool", True), ("k", "bool", False), ("e",)):
            if room >= size(c): cand.append(c)
        if whole: cand += [x for z, x, fv in own if z <= room and x[0] != 'v' and fv <= set(names)]
        for c in cand:
            if c == old: continue
            tried += 1; f = core.comp(put(c)); ok = True
            for n, i in enumerate(order):
                runs, want = suite[i]
                try: got = core.allowed(f, runs)
                except RecursionError: got = False
                if got != want:
                    ok = False
                    if n > 3: order.insert(0, order.pop(n))
                    break
            if ok: found.append((size(c) - size(old), core.show(old)[:90], core.show(c)))
    print(f"{path}: {done} of {len(P)} places, {tried} swaps, {len(found)} keep every answer, {time.time() - t0:.0f}s")
    for d, a, b in sorted(found)[:40]: print(f"  {d:+4d}  {a}  ->  {b}")
a = [x for x in sys.argv[1:] if x != '--own']; main(a[0], int(a[1]), *map(int, a[2:]))
