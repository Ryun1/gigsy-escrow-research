#!/usr/bin/env python3
"""strip.py LEVEL [OUT.src]: the organiser's compiled contract, rewritten without Aiken's wrapping, so moves.sh, climb.py and go.sh can start from it. Needs lab/c3/work/LEVEL.json (any.sh or refill.sh makes it).
Names for builtins go back to the builtins, (case (constr 0 a b) f) becomes [f a b], delayed ifThenElse and chooseList become case, and names used once, or for something tiny, are put back in place.
It changes when things are worked out, so the result is only a start: it's checked on LEVEL's transactions, and any.sh still has to pass."""
import json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab"), str(R / "lab/c3")]; sys.setrecursionlimit(100000)
import engine, c3
def kids(t):
    k = t[0]
    return [t[1]] if k in ("lam", "force", "delay") else [t[1], t[2]] if k == "app" else list(t[2]) if k == "constr" else [t[1], *t[2]] if k == "case" else []
def made(t, ks):
    k = t[0]
    return ("lam", ks[0], *t[2:]) if k == "lam" else (k, ks[0]) if k in ("force", "delay") else (k, ks[0], ks[1]) if k == "app" else (k, t[1], ks) if k == "constr" else (k, ks[0], ks[1:]) if k == "case" else t
def shift(t, d, c):
    if t[0] == "var": return ("var", t[1] + d, *t[2:]) if t[1] >= c else t
    return made(t, [shift(x, d, c + (t[0] == "lam")) for x in kids(t)])
def uses(t, i): return int(t[1] == i) if t[0] == "var" else sum(uses(x, i + (t[0] == "lam")) for x in kids(t))
def put(t, i, v):
    """t with its variable i replaced by v, and the binder gone"""
    if t[0] == "var": return shift(v, i - BASE, BASE) if t[1] == i else ("var", t[1] - 1, *t[2:]) if t[1] > i else t
    return made(t, [put(x, i + (t[0] == "lam"), v) for x in kids(t)])
BASE = None
def bare(t):
    while t[0] == "force": t = t[1]
    return t[1] if t[0] == "builtin" else None
def spine(t):
    a = []
    while t[0] == "app": a.append(t[2]); t = t[1]
    return t, a[::-1]
def under(t, i, deep=False):
    """is variable i used inside a function or a delay?"""
    if t[0] == "var": return deep and t[1] == i
    return any(under(x, i + (t[0] == "lam"), deep or t[0] in ("lam", "delay")) for x in kids(t))
def strip(t):
    t = made(t, [strip(x) for x in kids(t)]); k = t[0]
    if k == "case" and t[1][0] == "constr" and t[1][1] < len(t[2]):
        f = t[2][t[1][1]]
        for x in t[1][2]: f = ("app", f, x)
        return strip(f)
    if k == "case" and len(t[2]) == 2:  # Aiken's lookup in a sorted map: "p <= q, then p == q" gives the same as "p == q" alone
        (h, a), i = spine(t[1]), t[2][1]
        if bare(h) == "lessThanEqualsByteString" and i[0] == "case" and len(i[2]) == 2:
            g, b = spine(i[1])
            if bare(g) == "equalsByteString" and a == b: return ("case", i[1], [t[2][0], i[2][1]])
    if k == "force" and t[1][0] == "delay": return t[1][1]
    if k == "force":
        h, a = spine(t[1]); b = bare(h); un = lambda x: x[1] if x[0] == "delay" else ("force", x)
        if b == "ifThenElse" and len(a) == 3: return ("case", a[0], [un(a[2]), un(a[1])])
        if b == "chooseList" and len(a) == 3: return ("case", a[0], [("lam", ("lam", shift(un(a[2]), 2, BASE), "_"), "_"), un(a[1])])
    if k == "app":
        if t[1] == ("error",) or t[1][0] == "error": return t[1]
        if t[1][0] == "lam":
            b, x = t[1][1], t[2]; n = uses(b, BASE)
            if bare(x) or x[0] in ("var", "con") or n == 1 and (x[0] == "lam" or not under(b, BASE)): return strip(put(b, BASE, x))
    return t
def main(a):
    global BASE
    if not a: sys.exit(__doc__)
    lev = a[0]; d = json.loads((R / f"lab/c3/work/{lev}.json").read_text()); out = Path(a[1]) if len(a) > 1 else R / f"candidates/c3/{lev}/theirs.src"; out.parent.mkdir(parents=True, exist_ok=True)
    import tempfile; h = Path(tempfile.mkdtemp(prefix="c3strip.", dir="/tmp")) / "ours.hex"; h.write_text(d["ours"]); t = engine.Program(h).term
    x = t
    while x[0] != "lam": x = kids(x)[0]
    def first(t, n=0):  # does this engine count variables from 0 or 1?
        if t[0] == "var": yield t[1] - n
        for y in kids(t): yield from first(y, n + (t[0] == "lam"))
    BASE = 0 if max(first(t)) < 0 else 1
    for _ in range(30):
        n = strip(t)
        if n == t: break
        t = n
    out.write_text(c3.show(t) + "\n"); print(f"{lev}: {out}"); return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
