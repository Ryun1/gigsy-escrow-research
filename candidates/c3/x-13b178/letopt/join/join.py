"""join.py IN.tok|IN.src OUT.tok [--split]: programs in which two uses of the same list (headList, tailList, dropList n, or a case on it) become one (case L (\\ a r ..)).
Each program as it is and with every name written out; the case at each place between the uses and where L's names are bound. The sharing tool decides what's right.
--split: the reverse, for a control: every (case L (\\ a r X)) on its own turned into [#headList L] and [#tailList L]."""
import sys, itertools; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R / "lab"), str(R / "lab/c3")]; sys.setrecursionlimit(20000)
import uplc; uplc.ARITY["sha2_256"] = 1; from cases import tok
C = itertools.count(1)
def named(t, env=()):
    k = t[0]
    if k == "var": return ("v", env[-1 - t[1]])
    if k == "lam": n = next(C); return ("l", n, named(t[1], (*env, n)))
    if k == "app": return ("a", named(t[1], env), named(t[2], env))
    if k == "case": return ("c", named(t[1], env), *[named(b, env) for b in t[2]])
    if k == "constr": return ("s", t[1], *[named(b, env) for b in t[2]])
    if k in ("force", "delay"):
        u = t
        while u[0] == "force": u = u[1]
        return ("o", t) if u[0] == "builtin" else (k, named(t[1], env))
    return ("o", t)
def back(t, env=()):
    k = t[0]
    if k == "v": return ("var", env[::-1].index(t[1]), "x")
    if k == "l": return ("lam", back(t[2], (*env, t[1])), "x")
    if k == "a": return ("app", back(t[1], env), back(t[2], env))
    if k == "c": return ("case", back(t[1], env), [back(b, env) for b in t[2:]])
    if k == "s": return ("constr", t[1], [back(b, env) for b in t[2:]])
    if k in ("force", "delay"): return (k, back(t[1], env))
    return t[1]
def first(t): return {"v": 9, "o": 9, "l": 2, "a": 1, "c": 1, "s": 2, "force": 1, "delay": 1}[t[0]]
def kids(t): return list(enumerate(t))[first(t):]
def mapk(t, f): return t[:first(t)] + tuple(f(k) for k in t[first(t):])
def occ(x, t): return (t[1] == x) if t[0] == "v" else sum(occ(x, k) for _, k in kids(t))
def fresh(t, m=None):
    m = m or {}
    if t[0] == "v": return ("v", m.get(t[1], t[1]))
    if t[0] == "l": n = next(C); return ("l", n, fresh(t[2], {**m, t[1]: n}))
    return mapk(t, lambda k: fresh(k, m))
def sub(t, x, e):
    if t[0] == "v": return fresh(e) if t[1] == x else t
    return mapk(t, lambda k: sub(k, x, e))
def free(t, b=()):
    if t[0] == "v": return set() if t[1] in b else {t[1]}
    if t[0] == "l": return free(t[2], (*b, t[1]))
    return set().union(*[free(k, b) for _, k in kids(t)]) if kids(t) else set()
def key(t, m=()):   # equal up to bound names
    if t[0] == "v": return ("b", m[::-1].index(t[1])) if t[1] in m else t
    if t[0] == "l": return ("l", key(t[2], (*m, t[1])))
    return (t[0], *([t[1]] if t[0] == "s" else []), *([repr(t[1])] if t[0] == "o" else []), *[key(k, m) for _, k in kids(t)])
def argpos(x, t): return (t[0] == "a" and t[2] == ("v", x)) or any(argpos(x, k) for _, k in kids(t))
def red(t):         # every name written out, knots kept
    t = mapk(t, red) if t[0] not in "vo" else t
    if t[0] == "a" and t[1][0] == "l":
        x, b, a = t[1][1], t[1][2], t[2]; n = occ(x, b)
        val = a[0] in ("v", "l", "o", "delay")
        if not (n == 0 and not val) and not (a[0] == "l" and n >= 2 and argpos(x, b)): return red(sub(b, x, a))
    return t
def prim(t):
    if t[0] == "o":
        u, n = t[1], 0
        while u[0] == "force": u = u[1]
        return u[1] if u[0] == "builtin" else None
B = lambda n: ("o", uplc.conv("#" + n, [])); I = lambda n: ("o", ("con", "int", n))
def use(t):         # (list, kind)
    if t[0] == "a":
        p = prim(t[1])
        if p in ("headList", "tailList"): return t[2], p
        if t[1][0] == "a" and prim(t[1][1]) == "dropList" and t[1][2][0] == "o" and t[1][2][1][:2] == ("con", "int") and t[1][2][1][2] >= 1: return t[2], t[1][2][1][2]
    if t[0] == "c" and len(t) == 3: return t[1], "case"
def paths(t, p=()):
    yield p, t
    for i, k in kids(t): yield from paths(k, (*p, i))
def at(t, p):
    for i in p: t = t[i]
    return t
def put(t, p, e): return e if not p else (*t[:p[0]], put(t[p[0]], p[1:], e), *t[p[0] + 1:])
def rep(t, k0, a, r):   # every use of the list inside t
    u = use(t)
    if u and key(u[0]) == k0:
        k = u[1]
        if k == "headList": return ("v", a)
        if k == "tailList" or k == 1: return ("v", r)
        if k == "case":
            b = rep(t[2], k0, a, r)
            if b[0] == "l" and b[2][0] == "l": return sub(sub(b[2][2], b[1], ("v", a)), b[2][1], ("v", r))
            if b[0] == "l": return ("a", sub(b[2], b[1], ("v", a)), ("v", r))
            return ("a", ("a", b, ("v", a)), ("v", r))
        return ("a", ("a", B("dropList"), I(k - 1)), ("v", r))
    return mapk(t, lambda k: rep(k, k0, a, r)) if t[0] not in "vo" else t
def joins(t):
    g = {}
    for p, s in paths(t):
        u = use(s)
        if u and u[0][0] != "o": g.setdefault(key(u[0]), []).append((p, u))
    for k0, us in g.items():
        if len(us) < 2 or all(u[1] == "headList" for _, u in us) or all(u[1] == "tailList" for _, u in us): continue
        ps = [p for p, _ in us]; L = us[0][1][0]; fv = free(L); l = 0
        while all(len(p) > l and p[l] == ps[0][l] for p in ps): l += 1
        for n in range(l, -1, -1):
            s = at(t, ps[0][:n])
            if not fv <= free(s): break
            a, r = next(C), next(C); yield put(t, ps[0][:n], ("c", fresh(L), ("l", a, ("l", r, rep(s, k0, a, r)))))
def splits(t):
    for p, s in paths(t):
        if s[0] == "c" and len(s) == 3 and s[2][0] == "l" and s[2][2][0] == "l":
            x, r, b = s[2][1], s[2][2][1], s[2][2][2]
            if occ(x, b) and occ(r, b): yield put(t, p, sub(sub(b, x, ("a", B("headList"), s[1])), r, ("a", B("tailList"), s[1])))
def untok(l): raise SystemExit
if __name__ == "__main__":
    src, out = sys.argv[1:3]; progs = []
    for l in open(src):
        l = l.rstrip("\n")
        if l and not l.startswith("#"): progs.append(l.split("\t")[-1])
    seen, o, st = set(), [], [0, 0, 0]
    for i, s in enumerate(progs):
        t = named(uplc.parse(s)); n0 = len(o)
        for z in [t, red(t)]:
            for v in (splits if "--split" in sys.argv else joins)(z):
                w = tok(back(v))
                if w not in seen: seen.add(w); o.append(w)
        st[0] += 1; st[1] += len(o) > n0
    Path(out).write_text("".join(w + "\n" for w in o)); print(st[0], "programs,", st[1], "with a new form,", len(o), "forms")
