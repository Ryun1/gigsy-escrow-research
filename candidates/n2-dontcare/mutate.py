"""mutate.py BASE.src [slack] [seconds]: replace every subterm by every variable in scope, constant, builtin and other subterm of the program;
keep what answers like the real contract on every ledger-VALID context, then say whether the shared suite (which holds impossible contexts) disagrees."""
import sys, time, random, pickle
from valid import *
import cost, uplc
from collections import Counter
base = core.named(cost.load(sys.argv[1])); slack = int(sys.argv[2]) if len(sys.argv) > 2 else 0; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 280
S, _ = suite(2500, 5); fast = S[:]; kills = [0] * len(S)
def fv(t):
    k = t[0]
    if k == "v": return {t[1]}
    if k == "l": return fv(t[2]) - {t[1]}
    if k == "a": return fv(t[1]) | fv(t[2])
    if k == "c": return fv(t[1]).union(*[fv(b) for b in t[2]])
    if k == "s": return set().union(*[fv(b) for b in t[2]])
    return set()
def walk(t, env, rebuild):
    yield t, env, rebuild
    k = t[0]
    if k == "l": yield from walk(t[2], env + (t[1],), lambda x: rebuild(("l", t[1], x)))
    elif k == "a":
        yield from walk(t[1], env, lambda x: rebuild(("a", x, t[2]))); yield from walk(t[2], env, lambda x: rebuild(("a", t[1], x)))
    elif k == "c":
        yield from walk(t[1], env, lambda x: rebuild(("c", x, t[2])))
        for i, b in enumerate(t[2]): yield from walk(b, env, lambda x, i=i: rebuild(("c", t[1], t[2][:i] + (x,) + t[2][i+1:])))
        for i in range(len(t[2])):
            if len(t[2]) > 1: yield ("e",), None, (lambda x, i=i: rebuild(("c", t[1], t[2][:i] + t[2][i+1:])))
B0 = core.bitsof(base); nodes = list(walk(base, (), lambda x: x))
pool = {}
for t, e, _ in nodes:
    if e is not None: pool[t] = fv(t)
for c in [("k", "unit", ()), ("k", "bool", True), ("k", "bool", False), ("k", "int", 0), ("k", "int", 1), ("k", "int", 2), ("k", "int", 8), ("e",), ("l", "q", ("v", "q")), ("k", "bytes", b"")] + [("b", n) for n in core.BI]: pool[c] = set()
def score(m, stop=1):
    """number of wrong answers, tests that kill often first"""
    global fast
    f = core.comp(m); n = 0
    for j, (r, w) in enumerate(fast):
        try: g = core.allowed(f, r)
        except RecursionError: g = False
        if g != w:
            n += 1
            if n >= stop:
                if j > 3: fast.insert(j // 2, fast.pop(j))
                return n
    return n
if __name__ == "__main__":
    assert score(base) == 0; t0 = time.time(); n = 0; seen = set(); keep = []
    print("base bits", B0, "positions", len(nodes), "pool", len(pool))
    for t, env, rb in nodes:
        for r, need in ([(None, set())] if env is None else pool.items()):
            if env is not None and (r == t or not need <= set(env)): continue
            m = rb(r)
            try: b = core.bitsof(m)
            except Exception: continue
            if b > B0 + slack or core.key(m) in seen: continue
            seen.add(core.key(m)); n += 1
            if score(m) == 0: keep.append((b, m, core.show(t), "drop branch" if env is None else core.show(r)))
            if time.time() - t0 > tmax: print("time out"); break
        else: continue
        break
    print("mutants", n, "agree on the valid suite", len(keep), f"{time.time()-t0:.0f}s"); U = core.suite(2500, 11)
    for b, m, a, r in sorted(keep, key=lambda x: x[0]):
        d = sum(core.allowed(core.comp(m), rr) != w for rr, w in U)
        try: rt = core.runtime(core.comp(m)); aw = core.award(b, rt)
        except Exception: aw = -1
        print(b - B0, f"{aw:.0f}", "shared-suite diffs", d, "|", a[:110], "=>", r[:110])
