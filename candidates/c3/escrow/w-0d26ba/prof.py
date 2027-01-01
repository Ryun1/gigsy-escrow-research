"""prof.py FILE.src [DEPTH]: every term with its own bits, and how often it's evaluated on the award and on the refund; then builtin run costs."""
import json, sys
from collections import Counter
from priceall import R, score, engine
import uplc, c3
p = engine.Program(sys.argv[1]); depth = int(sys.argv[2]) if len(sys.argv) > 2 else 99
engine.spine = lambda t: None; old = engine.comp; cnt = Counter(); which = [0]; bi = Counter()
def comp(t):
    g = old(t); k = id(t)
    def f(e): cnt[k, which[0]] += 1; return g(e)
    return f
engine.comp = comp
for n, f in list(engine.BI.items()):
    def w(*a, f=f, n=n):
        c = engine.C_[0]
        try: return f(*a)
        finally: bi[n, which[0]] += engine.C_[0] - c
    engine.BI[n] = w
f = comp(p.term)
for i, g in enumerate(score):
    which[0] = i
    for c in g: engine.run(f, c)
def kids(t): return [t[1]] if t[0] in ("lam", "force", "delay") else [t[1], t[2]] if t[0] == "app" else [t[1], *t[2]] if t[0] == "case" else list(t[2]) if t[0] == "constr" else []
def total(t, i): return cnt[id(t), i] + sum(total(x, i) for x in kids(t))
def own(t): return uplc.bits(t, 0)
seen = []
def show(t, env):
    k = t[0]
    if k == "var": return f"v{env[-1-t[1]]}"
    if k == "lam": return "\\"
    if k == "con": return str(t[2])[:12]
    return t[1] if k == "builtin" else k
n = [0]
def walk(t, env, d):
    if t[0] == "force" : 
        u = t
        while u[0] == "force": u = u[1]
        s = "#" + str(u[1]) if u[0] == "builtin" else "force"
        if u[0] == "builtin": print(f"{own(t):5d} {total(t,0):4d} {total(t,1):4d}  {'. '*d}{s}"); return
    s = show(t, env); env2 = env
    if t[0] == "lam": n[0] += 1; env2 = env + [n[0]]; s = f"\\v{n[0]}"
    print(f"{own(t):5d} {total(t,0):4d} {total(t,1):4d}  {'. '*d}{s}")
    if d < depth:
        for x in kids(t): walk(x, env2, d + 1)
print(" bits award refund"); walk(p.term, [], 0)
price = lambda c: (c >> 60) * .0577 + (c & (1 << 60) - 1) * .0000721
print("builtin runs, lovelace (award, refund):", {b: (round(price(bi[b, 0]), 1), round(price(bi[b, 1]), 1)) for b in sorted({x for x, _ in bi})})
