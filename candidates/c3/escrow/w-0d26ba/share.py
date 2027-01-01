"""share.py [LIMIT]: for every program under LIMIT in all.txt (names not marked unsafe/weak), name each repeated part once at the top (closed, or using only the helpers) and price it.
No search: one rewrite a program, one pass."""
import sys
from collections import Counter
from priceall import R, score, engine
import uplc
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 10420
def kids(t):
    k = t[0]
    return [t[1]] if k in ("lam", "force", "delay") else [t[1], t[2]] if k == "app" else [t[1], *t[2]] if k == "case" else list(t[2]) if k == "constr" else []
def make(t, ks):
    k = t[0]
    return (k, ks[0]) if k in ("force", "delay", "lam") else ("app", *ks) if k == "app" else ("case", ks[0], list(ks[1:])) if k == "case" else ("constr", t[1], list(ks)) if k == "constr" else t
def norm(t):
    return ("var", t[1]) if t[0] == "var" else make(t, [norm(x) for x in kids(t)]) if kids(t) else t
def shift(t, n, d=0):
    if t[0] == "var": return ("var", t[1] + n) if t[1] >= d else t
    ks = kids(t); return make(t, [shift(x, n, d + (t[0] == "lam")) for x in ks]) if ks else t
def low(t, d=0):
    """smallest free variable, or None"""
    if t[0] == "var": return t[1] - d if t[1] >= d else None
    return min((x for x in (low(k, d + (t[0] == "lam")) for k in kids(t)) if x is not None), default=None)
def isb(t):
    while t[0] == "force": t = t[1]
    return t[0] == "builtin"
def subs(t, d=0):
    yield t, d
    if t[0] == "force" and isb(t): return
    for x in kids(t): yield from subs(x, d + (t[0] == "lam"))
def ok(s, d): l = low(s); return l is None or l >= d
def replace(t, key, d=0):
    if t[0] not in ("var", "con", "error") and ok(t, d) and repr(shift(t, -d)) == key: return ("var", d)
    if t[0] == "var": return ("var", t[1] + 1) if t[1] >= d else t
    ks = kids(t); return make(t, [replace(x, key, d + (t[0] == "lam")) for x in ks]) if ks else t
def lets(t):
    wrap = lambda b: b
    while True:
        yield wrap, t
        if t[0] == "app" and t[1][0] == "lam": wrap = (lambda w, a: lambda b: w(("app", ("lam", b), a)))(wrap, t[2]); t = t[1][1]
        else: return
def shares(t):
    for w, b in lets(t):
        c = Counter(); keep = {}
        for s, d in subs(b):
            if s[0] in ("var", "con", "error") or not ok(s, d): continue
            u = shift(s, -d); k = repr(u); c[k] += 1; keep[k] = u
        for k, n in c.items():
            if n > 1: yield w(("app", ("lam", replace(b, k)), keep[k])), n, k
class Q: pass
def price(t):
    p = Q(); p.term = t; p.bits = uplc.bits(t); p.size = uplc.size(t); p.spare = 0; p.f = engine.comp(t); s = engine.score(p, score)
    return (s["award"], p.size, p.bits, s["steps"]) if s else None
if __name__ == "__main__":
    fs = []
    for l in open("all.txt"):
        f = l.split()
        if l[0] != ";" and 9500 < int(f[0]) < LIM and f[7].endswith(".src") and not any(x in l.lower() for x in ("weak", "unsafe")): fs.append((int(f[0]), f[7]))
    out = []; seen = set()
    for pr, f in fs:
        for u, n, k in shares(norm(engine.Program(R / "candidates" / f).term)):
            r = repr(u)
            if r in seen: continue
            seen.add(r)
            if uplc.bits(u) <= 1487:
                x = price(u)
                if x: out.append((x, pr, f, n, k[:110]))
    out.sort(key=lambda x: x[0]); print(len(fs), "programs,", len(seen), "rewrites,", len(out), "priced")
    for x in out[:25]: print(*x[0], "from", *x[1:5])
