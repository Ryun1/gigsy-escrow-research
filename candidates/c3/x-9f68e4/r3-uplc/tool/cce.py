"""cce.py FILE.src [TOP] [MINBITS]: common context extraction (Scalus, Plutonomy, Pluthon: one function for every place with the same shape).
Every set of places in a program with one shape and up to 3 different holes becomes a helper; prints the bits each would save (minus = costs).
A hole under a binder of the shape gets that binder as an argument. Bits only: each use costs steps too (at least 2 a hole and 1 for the name)."""
import sys, itertools
sys.path.insert(0, "/Users/xxxx/auto-research/gigsy-escrow-research/lab")
import uplc; uplc.ARITY["sha2_256"] = 1; sys.setrecursionlimit(9999)
n = [0]
def name(t, env=()):
    k = t[0]
    if k == "var": return ("var", env[t[1]])
    if k == "lam": n[0] += 1; x = n[0]; return ("lam", x, name(t[1], (x, *env)))
    if k == "app": return ("app", name(t[1], env), name(t[2], env))
    if k in ("force", "delay"): return (k, name(t[1], env)) if t[1][0] not in ("builtin", "force") or k == "delay" else ("bi", str(t))
    if k == "case": return ("case", name(t[1], env), *(name(b, env) for b in t[2]))
    if k == "constr": return ("constr" + str(t[1]), *(name(b, env) for b in t[2]))
    return ("bi", str(t))
raw = {}
def cost(t):
    k = t[0]
    if k == "var": return 12
    if k == "lam": return 4 + cost(t[2])
    if k == "app": return 4 + cost(t[1]) + cost(t[2])
    if k in ("force", "delay"): return 4 + cost(t[1])
    if k == "case": return 5 + sum(1 + cost(x) for x in t[2:]) + cost(t[1])
    if k.startswith("constr"): return 13 + sum(1 + cost(x) for x in t[1:])
    if k == "bi": return uplc.bits(eval(t[1]), 0)
    if k == "hole": return 12 + sum(4 + 12 for _ in t[2])
    raise Exception(k)
def subs(t, out):
    out.append(t)
    for x in t[1:]:
        if isinstance(x, tuple): subs(x, out)
    return out
def free(t, b=frozenset()):
    if t[0] == "var": return set() if t[1] in b else {t[1]}
    if t[0] == "lam": return free(t[2], b | {t[1]})
    if t[0] == "bi": return set()
    return set().union(*[free(x, b) for x in t[1:] if isinstance(x, tuple)] or [set()])
def au(ts, envs, holes):
    """one shape for all of ts; envs: per place, binder -> template binder"""
    a = ts[0]; key = tuple(show(t, e) for t, e in zip(ts, envs))
    if len(set(key)) == 1 : return canon(a, envs[0])
    if all(t[0] == a[0] and len(t) == len(a) for t in ts) and a[0] not in ("var", "bi"):
        if a[0] == "lam":
            n[0] += 1; x = -n[0]
            return ("lam", x, au([t[2] for t in ts], [{**e, t[1]: x} for t, e in zip(ts, envs)], holes))
        return (a[0], *(au([t[i] for t in ts], envs, holes) for i in range(1, len(a))))
    if key not in holes:
        used = sorted(set().union(*[{e[v] for v in free(t) if v in e} for t, e in zip(ts, envs)]))
        holes[key] = (len(holes), used, [cost(t) for t in ts])
    return ("hole", holes[key][0], holes[key][1])
def canon(t, e):
    if t[0] == "var": return ("var", e.get(t[1], t[1]))
    if t[0] == "lam": return ("lam", t[1], canon(t[2], e))
    if t[0] == "bi": return t
    return (t[0], *(canon(x, e) if isinstance(x, tuple) else x for x in t[1:]))
def show(t, e):
    m = {}
    def go(t, d, m):
        if t[0] == "var": return "v" + str(m.get(t[1], e.get(t[1], t[1]))) if t[1] not in m else f"b{d - m[t[1]]}"
        if t[0] == "lam": return f"(L {go(t[2], d + 1, {**m, t[1]: d})})"
        if t[0] == "bi": return t[1]
        return "(" + t[0] + " " + " ".join(go(x, d, m) for x in t[1:]) + ")"
    return go(t, 0, {})
def text(t):
    k = t[0]
    if k == "var": return f"x{t[1]}"
    if k == "hole": return "?" + str(t[1]) + ("" if not t[2] else "[" + ",".join(f"x{v}" for v in t[2]) + "]")
    if k == "lam": return f"(\\ x{t[1]} {text(t[2])})"
    if k == "app": return f"[{text(t[1])} {text(t[2])}]"
    if k == "case": return "(case " + " ".join(map(text, t[1:])) + ")"
    if k == "bi":
        u = eval(t[1])
        while u[0] == "force": u = u[1]
        return "#" + u[1] if u[0] == "builtin" else "error" if u[0] == "error" else str(u[2])[:12]
    return "(" + k + " " + " ".join(map(text, t[1:])) + ")"
def inside(a, b): return any(x is a for x in subs(b, []))
def run(src, top=6, mn=-60, quiet=False):
    t = name(uplc.parse(src)); S = [s for s in subs(t, []) if cost(s) >= 20 and s[0] != "bi"]
    seen = {}
    def judge(g):
        if any(inside(a, b) or inside(b, a) for a, b in itertools.combinations(g, 2)): return None
        holes = {}; T = au(g, [{} for _ in g], holes)
        if T[0] == "hole" or len(holes) > 3: return None
        h = len(holes); tb = cost(T); use = [12 + sum(4 + hs[2][i] + 4 * len(hs[1]) for hs in holes.values()) for i in range(len(g))]
        return sum(map(cost, g)) - sum(use) - (8 + 4 * h + tb), h, T
    res = []
    for a, b in itertools.combinations(S, 2):
        if a[0] != b[0]: continue
        r = judge([a, b])
        if not r or r[0] < mn - 40: continue
        g = [a, b]                                  # greedily add more places
        while True:
            best = None
            for c in S:
                if any(c is x for x in g) or c[0] != a[0]: continue
                q = judge(g + [c])
                if q and q[0] > r[0] and (not best or q[0] > best[0][0]): best = (q, c)
            if not best: break
            r = best[0]; g.append(best[1])
        res.append((r[0], len(g), r[1], text(r[2])))
    out = []
    for r in sorted(res, key=lambda r: -r[0]):
        k = r[0:3]
        if k + (len(r[3]),) in seen: continue
        seen[k + (len(r[3]),)] = 1; out.append(r)
    return out[:top]
if __name__ == "__main__":
    for r in run(open(sys.argv[1]).read(), int(sys.argv[2]) if len(sys.argv) > 2 else 6): print(f"{r[0]:5d} bits, {r[1]} places, {r[2]} holes: {r[3][:230]}")
