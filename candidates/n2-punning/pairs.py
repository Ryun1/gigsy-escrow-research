"""Every pair of subterms of a contract, merged into one function (anti-unification): bits saved, an optimistic bound.
Scope is ignored (a definition may see every variable), so a positive number is a lead and a negative one is final for that pair.
Then the same function applied to every other place it fits."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "lab"))
import uplc
def size(t):
    k = t[0]
    if k == "hole": return 12
    if k == "var": return 12
    if k == "lam": return 4 + size(t[1])
    if k in ("force", "delay"): return 4 + size(t[1])
    if k == "app": return 4 + size(t[1]) + size(t[2])
    if k == "builtin": return 11
    if k == "error": return 4
    if k == "case": return 5 + size(t[1]) + sum(1 + size(b) for b in t[2])
    if k == "constr": return 13 + sum(1 + size(b) for b in t[2])
    return {"int": 18, "unit": 10, "bool": 11, "bytes": 27}[t[1]]
def name(t, env=()):  # variables by name, so equal names mean equal variables
    k = t[0]
    if k == "var": return ("var", t[2])
    if k == "lam": return ("lam", name(t[1]), t[2])
    if k in ("force", "delay"): return (k, name(t[1]))
    if k == "app": return ("app", name(t[1]), name(t[2]))
    if k in ("case",): return (k, name(t[1]), tuple(map(name, t[2])))
    if k == "constr": return (k, t[1], tuple(map(name, t[2])))
    return t
def kids(t):
    k = t[0]
    if k in ("lam", "force", "delay"): return [t[1]]
    if k == "app": return [t[1], t[2]]
    if k == "case": return [t[1], *t[2]]
    if k == "constr": return list(t[2])
    return []
def subs(t, path=()):
    yield path, t
    for i, c in enumerate(kids(t)): yield from subs(c, path + (i,))
def au(a, b, holes):
    if a == b: return a
    k = a[0]
    if k == b[0]:
        if k == "lam": return ("lam", au(a[1], b[1], holes), a[2])
        if k in ("force", "delay"): return (k, au(a[1], b[1], holes))
        if k == "app": return ("app", au(a[1], b[1], holes), au(a[2], b[2], holes))
        if k == "case" and len(a[2]) == len(b[2]): return ("case", au(a[1], b[1], holes), tuple(au(x, y, holes) for x, y in zip(a[2], b[2])))
    for i, p in enumerate(holes):
        if p == (a, b): return ("hole", i)
    holes.append((a, b)); return ("hole", len(holes) - 1)
def variants(a, b):
    """The full anti-unifier; plus its operand-only form."""
    h = []; s = au(a, b, h); yield s, h
def text(t):
    k = t[0]
    if k == "var": return t[1]
    if k == "hole": return "?%d" % t[1]
    if k == "lam": return f"(\\ {t[2]} {text(t[1])})"
    if k in ("force", "delay"): return ("" if k == "force" else "~") + text(t[1])
    if k == "app": return f"[{text(t[1])} {text(t[2])}]"
    if k == "builtin": return "#" + t[1]
    if k == "case": return "(case " + " ".join(map(text, (t[1], *t[2]))) + ")"
    return str(t[-1])
def match(p, t, m):
    if p[0] == "hole":
        if p[1] in m: return m[p[1]] == t
        m[p[1]] = t; return True
    if p[0] != t[0]: return False
    if p[0] == "lam": return match(p[1], t[1], m)
    if p[0] in ("force", "delay"): return match(p[1], t[1], m)
    if p[0] == "app": return match(p[1], t[1], m) and match(p[2], t[2], m)
    if p[0] == "case": return len(p[2]) == len(t[2]) and match(p[1], t[1], m) and all(match(x, y, m) for x, y in zip(p[2], t[2]))
    return p == t
def main(path):
    t = name(uplc.parse(Path(path).read_text())); S = [(p, s) for p, s in subs(t) if size(s) > 24]
    best = {}; pairs = 0
    for i, (p, a) in enumerate(S):
        for q, b in S[i + 1:]:
            if q[:len(p)] == p or p[:len(q)] == q or a[0] != b[0]: continue
            pairs += 1
            for s, h in variants(a, b):
                if s[0] == "hole" or s in best: continue
                d = 8 + 4 * len(h) + size(s); gain = -d; n = 0; used = []
                hits = []
                for r, c in S:
                    m = {}
                    if match(s, c, m): hits.append((size(c) - 12 - sum(4 + size(x) for x in m.values()), r))
                for g, r in sorted(hits, reverse=True):
                    if g > 0 and not any(r[:len(u)] == u or u[:len(r)] == r for u in used): gain += g; n += 1; used.append(r)
                best[s] = (gain, n, len(h))
    top = sorted(best.items(), key=lambda x: -x[1][0])
    print(f"{path}: {len(S)} subterms, {pairs} pairs, {len(best)} shared functions, positive: {sum(v[0] > 0 for v in best.values())}")
    for s, (g, n, h) in top[:14]: print(f"  {g:+4d} bits  uses {n} holes {h}  {text(s)[:170]}")
if __name__ == "__main__":
    for p in sys.argv[1:]: main(p)
