"""Beam search over which functions to share, from a contract with its small lets written out in full. learn.py FILE [width] [depth]
A state is [main, definitions..]; one move turns the anti-unifier of two subterms into a definition used wherever it fits.
Scope is ignored, so the sizes are lower bounds; compare with the size of the hand-made file, printed first."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pairs import *
def subst(t, n, e):
    k = t[0]
    if k == "var": return e if t[1] == n else t
    if k == "lam": return t if t[2] == n else ("lam", subst(t[1], n, e), t[2])
    if k in ("force", "delay"): return (k, subst(t[1], n, e))
    if k == "app":
        f, a = subst(t[1], n, e), subst(t[2], n, e)
        return subst(f[1], f[2], a) if f[0] == "lam" and t[1] == ("var", n) else ("app", f, a)
    if k == "case": return (k, subst(t[1], n, e), tuple(subst(b, n, e) for b in t[2]))
    return t
def inline(t, names):
    k = t[0]
    if k == "app" and t[1][0] == "lam" and t[1][2] in names: return inline(subst(t[1][1], t[1][2], inline(t[2], names)), names)
    if k == "lam": return ("lam", inline(t[1], names), t[2])
    if k in ("force", "delay"): return (k, inline(t[1], names))
    if k == "app":
        return ("app", inline(t[1], names), inline(t[2], names))
    if k == "case": return (k, inline(t[1], names), tuple(inline(b, names) for b in t[2]))
    return t
def replace(t, p, fn, top=False):
    m = {}
    if not top and match(p, t, m) and size(t) > 12 + sum(4 + size(x) for x in m.values()):
        r = ("var", fn)
        for i in sorted(m): r = ("app", r, replace(m[i], p, fn))
        return r
    k = t[0]
    if k == "lam":
        b = replace(t[1], p, fn)  # \\x [F x] is F
        if b == ("app", ("var", fn), ("var", t[2])): return ("var", fn)
        return ("lam", b, t[2])
    if k in ("force", "delay"): return (k, replace(t[1], p, fn))
    if k == "app": return ("app", replace(t[1], p, fn), replace(t[2], p, fn))
    if k == "case": return (k, replace(t[1], p, fn), tuple(replace(b, p, fn) for b in t[2]))
    return t
def total(st): return size(st[0]) + sum(8 + size(d) for d in st[1:])
def bind(p):  # holes become parameters
    if p[0] == "hole": return ("var", f"a{p[1]}")
    k = p[0]
    if k == "lam": return ("lam", bind(p[1]), p[2])
    if k in ("force", "delay"): return (k, bind(p[1]))
    if k == "app": return ("app", bind(p[1]), bind(p[2]))
    if k == "case": return (k, bind(p[1]), tuple(map(bind, p[2])))
    return p
def moves(st):
    S = [s for t in st for _, s in subs(t) if size(s) > 20]; seen = set(); U = list(dict.fromkeys(S))
    for i, a in enumerate(U):
        for b in U[i:]:
            if a[0] != b[0]: continue
            if a == b and S.count(a) < 2: continue
            h = []; p = au(a, b, h)
            if p[0] == "hole" or p in seen or len(h) > 3: continue
            seen.add(p); fn = f"F{len(st)}"; d = bind(p)
            for i2 in reversed(range(len(h))): d = ("lam", d, f"a{i2}")
            yield tuple(replace(t, p, fn) for t in st) + (d,)
def main(path, width=6, depth=9):
    t = name(uplc.parse(Path(path).read_text())); print("hand-made size", size(t))
    st = (inline(t, {"f0", "f1", "ada", "datum", "g", "lov", "wrap", "same", "key", "cred", "ada2"}),); print("written out in full", total(st))
    beam = [st]; best = beam[0]; t0 = time.time()
    for step in range(depth):
        nxt = {}
        for s in beam:
            for m in moves(s): nxt[m] = total(m)
        beam = sorted(nxt, key=nxt.get)[:width]
        if not beam: break
        
        if nxt[beam[0]] < total(best): best = beam[0]
        if time.time() - t0 > 270: break
    print("best", total(best)); [print("  F%d =" % i, text(d)) for i, d in enumerate(best[1:], 1)]; print("  main", text(best[0]))
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); main(a)
