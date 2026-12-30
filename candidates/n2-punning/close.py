"""Close a hole by one replacement that mentions NAME: every small term over the values in scope, at every place where NAME is in scope.
close.py FILE NAME MAXDELTA LIMITBITS SECONDS"""
import sys, time
sys.argv, A = [sys.argv[0], "x", "0"], sys.argv[1:]
import importlib.util
from pathlib import Path
src = Path(__file__).with_name("swap.py").read_text().rsplit("a = [x for x", 1)[0]; exec(src)
def terms(names, tag, lim):
    V = [("v", n) for n in names]; T = ("v", tag)
    B = [("b", b) for b in ("constrData", "mkCons", "dropList", "headList", "tailList", "listData", "equalsData", "lessThanEqualsInteger", "iData", "unConstrData")]
    K_ = [("k", "bool", False), ("k", "bool", True), ("k", "unit", ())]; X = V + B + K_; E = ("e",)
    one = [T]
    two = [("a", x, T) for x in V + B] + [("c", T, (x,)) for x in X] + [("c", x, (T,)) for x in V] + [("c", T, (E, x)) for x in X] + [("c", T, (x, E)) for x in X] + [("c", x, (E, T)) for x in V] + [("c", x, (T, E)) for x in V] + [("l", "u", T)]
    yield from one; yield from two
    for t in two:
        for x in X:
            yield ("a", t, x); yield ("c", t, (x,)); yield ("c", x, (t,))
            if x[0] != "k": yield ("a", x, t)
            yield ("c", t, (E, x)); yield ("c", t, (x, E))
        yield ("l", "u", t)
    for x in X:
        for y in X: yield ("c", T, (x, y)); yield ("c", x, (T, y)); yield ("c", x, (y, T))
def go(path, nm, maxd, lim, secs):
    t = core.named(cost.load(path)); suite = script_pay() + list(core.suite(2500, 11)); f0 = core.comp(t); t0 = time.time()
    hole = [r for r in suite if core.allowed(f0, r[0]) != r[1]]; good = [r for r in suite if r[1]]; order = good[:1] + hole + good[1:6] + suite
    P = list(places(t)); names = [e for e in P if any(n.rstrip("0123456789") == nm for n in e[1])]; print("holes", len(hole), "places", len(names)); tried = 0; found = []
    for old, env, put in reversed(names):
        tag = [n for n in env if n.rstrip("0123456789") == nm][-1]; room = min(size(old) + maxd, lim)
        if time.time() - t0 > secs: print("time limit"); break
        for c in terms(list(dict.fromkeys(env)), tag, lim):
            if size(c) > room or c == old: continue
            tried += 1; f = core.comp(put(c)); n = 0
            for runs, want in order:
                try: got = core.allowed(f, runs)
                except RecursionError: got = False
                if got != want: break
                n += 1
            else: found.append((size(c) - size(old), core.show(old)[:80], core.show(c)))
    print(tried, "tried", f"{time.time() - t0:.0f}s"); [print(*x) for x in sorted(found)[:20]]
go(A[0], A[1], int(A[2]), int(A[3]), int(A[4]))
